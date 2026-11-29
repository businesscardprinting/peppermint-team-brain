#!/usr/bin/env python3
"""PP-2026-0782 Argus Digital (Rigney Design) -- proof + press plates, v01 and v02 (parameterised: PP_V env, default v02).
Lane 1 (hands off): her vectors are copied 1:1 out of her .ai (PDF-compatible) with pikepdf; nothing redrawn.
Her file: 2 artboards, trim 252 x 144 pt (3.5 x 2 in), 3 mm bleed, 3 layers (OCGs):
  FRONT-CMYK                 p1  rich-black flood C60 M40 Y40 K100 (ICC CMYK)
  FRONT-Silver Raised Foil   p1  everything in Separation /FOIL-SILVER (alt K100)  -> RF-SCX-SILVER mask
  BACK-Black                 p2  K-only art: K100 flood, K20 type/icons, K-only gradients + 60%-opacity K texture
v01: back flood as designed (K100 only).
v02 (customer change 7 Oct 21:44 UTC, "adjust to rich black on back so it matches the front"): ONLY the back's solid
  flood fill becomes C60 M40 Y40 K100 (same as the front). Everything painted on top of it is opaque and non-overprinting
  (OP false), so it knocks the flood out exactly as designed; nothing else on the back is touched.
Plates: page = trim + 1/16 in bleed (261 x 153 pt), TrimBox 4.5 pt in, DeviceCMYK only, no fonts, no OCGs,
no Illustrator private data, PDF Title = file name.
Run:  PP_V=v02 python3 -I build0782.py <her.ai>   (outputs in ./out; PP_V=v01 rebuilds the first set)
"""
import os, re, sys, json, hashlib
import pikepdf
from pikepdf import Name, Array, Dictionary

D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
P = 'PP-2026-0782_'; V = os.environ.get('PP_V', 'v02')
BACK_RICH = V != 'v01'                    # v02+: back flood = rich black like the front
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'in', 'Argus-Digital-BC_PP-2026-0782_k60y.ai')
TW, TH = 252.0, 144.0; BL = 4.5          # trim (pt), house bleed 1/16 in
SRC_TRIM = (8.50394, 8.504)               # her TrimBox origin (3 mm bleed)
FILES = {'front_cmyk': f'{P}FRONT_1-CMYK_{V}.pdf', 'front_foil': f'{P}FRONT_2-RF-SCX-SILVER_{V}.pdf',
         'back_cmyk': f'{P}BACK_1-CMYK_{V}.pdf'}
RICH = b'0.6 0.4 0.4 1  scn'              # C60 M40 Y40 K100, same operands as her front flood


def split_oc(data):
    """Top-level '/OC /MCn BDC ... EMC' segments of an Illustrator page content stream -> {MCn: bytes}.
    Line-wise; asserts no nested marked content and nothing outside the layer segments."""
    segs, cur, buf = {}, None, []
    for ln in data.split(b'\n'):
        t = ln.strip()
        m = re.fullmatch(rb'/OC (/MC\d+) BDC', t)
        if m:
            assert cur is None, 'nested BDC'; cur, buf = m.group(1).decode(), []; continue
        if t == b'EMC':
            assert cur is not None; segs[cur] = b'\n'.join(buf); cur = None; continue
        if cur is None: assert t in (b'', b'Q'), f'content outside a layer: {t[:40]}'  # trailing Q closes a clip q opened inside a layer
        else: buf.append(ln)
    for k, b in segs.items():   # balance q/Q per segment (Illustrator leaves the artboard clip open across EMC)
        n = len(re.findall(rb'(?<![^\s])q(?![^\s])', b)) - len(re.findall(rb'(?<![^\s])Q(?![^\s])', b))
        assert n >= 0; segs[k] = b + b'\nQ' * n
    return segs


def to_device_cmyk(pdf, res, seen):
    """Rewrite a resource dict (recursively through forms): ICCBased(N=4) -> DeviceCMYK; DeviceN[/Black]
    shadings -> DeviceCMYK with function array [0,0,0,f]; transparency group CS -> DeviceCMYK."""
    if res is None or res.objgen in seen and res.objgen != (0, 0): return
    if res.objgen != (0, 0): seen.add(res.objgen)
    if '/ColorSpace' in res:
        for k in list(res.ColorSpace.keys()):
            cs = res.ColorSpace[k]
            if isinstance(cs, Array) and cs[0] == '/ICCBased' and int(cs[1].N) == 4:
                res.ColorSpace[k] = Name.DeviceCMYK
            elif isinstance(cs, Array) and cs[0] in ('/DeviceN', '/Separation'):
                del res.ColorSpace[k]            # unused on the plates (foil handled in content)
    if '/Shading' in res:
        for k in list(res.Shading.keys()):
            sh = res.Shading[k]; cs = sh.ColorSpace
            if isinstance(cs, Array) and cs[0] == '/DeviceN' and list(cs[1]) == [Name.Black]:
                z = pdf.make_indirect(Dictionary(FunctionType=2, Domain=[0, 1], C0=[0], C1=[0], N=1))
                sh.ColorSpace = Name.DeviceCMYK; sh.Function = Array([z, z, z, sh.Function])
            else:
                raise ValueError(f'unexpected shading colour space {cs}')
    if '/XObject' in res:
        for k, xo in res.XObject.items():
            if xo.get('/Subtype') == '/Image': raise ValueError('image found (not expected in this file)')
            g = xo.get('/Group')
            if g is not None and '/CS' in g: g.CS = Name.DeviceCMYK
            to_device_cmyk(pdf, xo.get('/Resources'), seen)


def gray_to_k(res, seen):
    """DeviceGray 0 g (K100, set before shading/form paints) -> 0 0 0 1 k so the plate is DeviceCMYK only. Identical colour."""
    n = 0
    for k, xo in (res.get('/XObject') or {}).items():
        if xo.objgen in seen: continue
        seen.add(xo.objgen)
        b = xo.read_bytes(); nb, c = re.subn(rb'(?m)^0 g\s*$', b'0 0 0 1 k', b)
        if c: xo.write(nb); n += c
        n += gray_to_k(xo.get('/Resources') or Dictionary(), seen)
    return n


def make_plate(page_no, seg, out_name, foil_to_k=False, rich_flood=False):
    src = pikepdf.open(SRC)
    pdf = pikepdf.new(); pdf.pages.append(src.pages[page_no]); pg = pdf.pages[0]
    data = pg.Contents.read_bytes() if not isinstance(pg.Contents, Array) else b''.join(c.read_bytes() for c in pg.Contents)
    body = split_oc(data)[seg]
    if foil_to_k:   # FOIL-SILVER separation (tint 1) -> K100 mask
        assert body.count(b'/CS1 cs 1  scn') == 1 and b'/CS0' not in body
        body = body.replace(b'/CS1 cs 1  scn', b'/CS0 cs 0 0 0 1  scn')
    if rich_flood:  # v02 back: the one and only colour change = the full-bleed flood (first fill of the layer)
        head = b'/CS0 cs 0 0 0 1  scn\n/GS0 gs\n0 0 269.008 161.008 re\nf\n'
        assert body.startswith(head), 'back flood is not the first fill as expected'
        assert body.count(b'0 0 0 1  scn') == 1                       # no other K100 fill uses this operator
        body = body.replace(b'0 0 0 1  scn', RICH, 1)
    if rich_flood:  # v02 back: strict DeviceCMYK (no DeviceGray left): 0 g -> 0 0 0 1 k, same colour
        body, c0 = re.subn(rb'(?m)^0 g\s*$', b'0 0 0 1 k', body)
    dx, dy = SRC_TRIM[0] - BL, SRC_TRIM[1] - BL
    pg.Contents = pdf.make_stream(b'q 1 0 0 1 %.5f %.5f cm\n' % (-dx, -dy) + body + b'\nQ\n')
    for k in ('/PieceInfo', '/LastModified', '/ArtBox'):
        if k in pg: del pg[k]
    if '/Properties' in pg.Resources: del pg.Resources['/Properties']
    W, H = TW + 2 * BL, TH + 2 * BL
    pg.MediaBox = [0, 0, W, H]; pg.CropBox = [0, 0, W, H]; pg.BleedBox = [0, 0, W, H]
    pg.TrimBox = [BL, BL, BL + TW, BL + TH]
    if '/Group' in pg and '/CS' in pg.Group: pg.Group.CS = Name.DeviceCMYK
    to_device_cmyk(pdf, pg.Resources, set())
    if foil_to_k: pg.Resources.ColorSpace.CS0 = Name.DeviceCMYK
    if rich_flood: gray_to_k(pg.Resources, set())
    pg.Resources.ProcSet = Array([Name.PDF])
    with pdf.open_metadata(set_pikepdf_as_editor=False) as m:
        m['dc:title'] = out_name; m['pdf:Producer'] = 'Peppermint plate room'
    pdf.docinfo['/Title'] = out_name; pdf.docinfo['/Author'] = 'Peppermint · printpeppermint.com'
    pdf.remove_unreferenced_resources()
    path = os.path.join(O, out_name); pdf.save(path, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    return path


def plates():
    out = [make_plate(0, '/MC1', FILES['front_cmyk']),
           make_plate(0, '/MC2', FILES['front_foil'], foil_to_k=True),
           make_plate(1, '/MC0', FILES['back_cmyk'], rich_flood=BACK_RICH)]
    return out


# ---------- SVG masters (viewing / working file; layers as groups) ----------
def svg_body(pdf_path, prefix, recolor=None):
    import pymupdf
    s = pymupdf.open(pdf_path)[0].get_svg_image(text_as_path=True)
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', s)
    s = re.sub(r'(url\(#|href="#)([^")]+)', lambda m: f'{m.group(1)}{prefix}{m.group(2)}', s)
    inner = s[s.index('>', s.index('<svg')) + 1: s.rindex('</svg>')]
    if recolor: inner = re.sub(r'fill="#[0-9a-fA-F]{6}"', f'fill="{recolor}"', inner)
    return inner


def svg_masters():
    W, H = TW + 2 * BL, TH + 2 * BL
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W:g}pt" height="{H:g}pt" viewBox="0 0 {W:g} {H:g}">\n')
    guides = (f'<g id="GUIDES" inkscape:groupmode="layer" inkscape:label="GUIDES (non-printing): trim + 1/8 in safe" fill="none" stroke-width="0.35">'
              f'<rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" stroke="#ff00ff"/>'
              f'<rect x="{BL+9}" y="{BL+9}" width="{TW-18}" height="{TH-18}" stroke="#00aaff" stroke-dasharray="2 2"/></g>\n')
    f = (head + f'<!-- {P}FRONT master {V} · trim 252 x 144 pt (3.5 x 2 in) at {BL},{BL} · bleed 1/16 in · CMYK = rich black C60 M40 Y40 K100 flood · '
         f'FOIL = RF-SCX-SILVER (Raised Scodix Silver Foil), shown as #C9CDD2 for viewing; press file is the K100 mask PDF -->\n'
         f'<g id="PRINT-CMYK" inkscape:groupmode="layer" inkscape:label="FRONT · 1 · CMYK (C60 M40 Y40 K100 flood)" data-plate="ink" data-process="CMYK">'
         + svg_body(os.path.join(O, FILES['front_cmyk']), 'c_') + '</g>\n'
         f'<g id="FOIL-RF-SCX-SILVER" inkscape:groupmode="layer" inkscape:label="FRONT · 2 · RF-SCX-SILVER · Raised Scodix Silver Foil (on top, no knockout)" data-plate="mask" data-process="RF-SCX-SILVER">'
         + svg_body(os.path.join(O, FILES['front_foil']), 'f_', recolor='#C9CDD2') + '</g>\n' + guides + '</svg>\n')
    if BACK_RICH:
        bnote = (f'<!-- {P}BACK master {V} · printed CMYK: rich black flood C60 M40 Y40 K100 (matches front, per customer 7 Oct) · K20 type/icons/rules, '
                 f'K gradients + 60% K texture on the A mark as designed · no finishes on the back · SVG is a viewing file, the press file is the PDF -->\n')
        blabel = 'BACK · 1 · CMYK (C60 M40 Y40 K100 flood)'
    else:
        bnote = f'<!-- {P}BACK master {V} · K-only art printed CMYK (K100 flood, K20 type) · no finishes on the back -->\n'; blabel = 'BACK · 1 · CMYK (K only)'
    b = (head + bnote + f'<g id="PRINT-CMYK" inkscape:groupmode="layer" inkscape:label="{blabel}" data-plate="ink" data-process="CMYK">'
         + svg_body(os.path.join(O, FILES['back_cmyk']), 'b_') + '</g>\n' + guides + '</svg>\n')
    fp = os.path.join(O, f'{P}FRONT_master_{V}.svg'); bp = os.path.join(O, f'{P}BACK_master_{V}.svg')
    open(fp, 'w').write(f); open(bp, 'w').write(b)
    return [fp, bp]


if __name__ == '__main__':
    for p in plates(): print('plate', p)
    for p in svg_masters(): print('svg', p)
