#!/usr/bin/env python3
"""PP-2026-0783 Avi @ Erebor Bank -- proof v1 + press plates v01 (5 names).
Lane 1 (hands off): the customer's Figma SVGs (trim 252 x 144 pt = 3.5 x 2 in, outlined type, no fonts) are
converted path-for-path into DeviceCMYK PDF plates. Nothing redrawn, moved or re-set.
  FRONT_1-CMYK       rich black flood C60 M40 Y40 K100, full bleed (their Front_PRINT_Black_flood, extended to 1/16 in bleed)
  FRONT_2-RAISED-UV  K100 mask = their Front_UV_MASK (EREBOR wordmark), raised clear gloss on the soft-touch black
  BACK_1-CMYK_<name> their Back_<name>: #1A1104 -> K100, grey #696762 -> K65 (small type stays single-plate sharp)
Page = trim + 1/16 in bleed (261 x 153 pt), TrimBox 4.5 pt in. Edges: painted solid black, all four (no file).
Run: python3 -I build0783.py <dir with the 7 SVGs>   (outputs in ./out)
"""
import os, sys, json, re
import pikepdf
from pikepdf import Name, Array, Dictionary
from svgelements import SVG, Path, Move, Line, CubicBezier, QuadraticBezier, Close, Arc

D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'in')
P = 'PP-2026-0783_'; V = 'v01'
TW, TH, BL = 252.0, 144.0, 4.5
W, H = TW + 2 * BL, TH + 2 * BL
NAMES = ['Ann_Kim', 'Fernando_Iribarren', 'Jacob_Hirshman', 'Naim_Askar', 'Suzanne_Miller']
COLMAP = {'#1a1104': (0, 0, 0, 1), '#696762': (0, 0, 0, 0.65), '#000000': (0, 0, 0, 1)}
RICH = (0.6, 0.4, 0.4, 1)


def paths(svgfile):
    """Yield (fill_hex, reified Path) for every filled path, in document order."""
    s = SVG.parse(svgfile)
    for e in s.elements():
        if isinstance(e, Path) and e.fill is not None and e.fill.value is not None:
            p = abs(e)            # transforms applied
            p.approximate_arcs_with_cubics()
            yield e.fill.hex[:7].lower(), p


def pdf_ops(p):
    """svgelements Path -> PDF path operators in page space (y up, trim offset BL)."""
    X = lambda x: x + BL
    Y = lambda y: BL + TH - y
    out = []
    for seg in p:
        if isinstance(seg, Move):
            out.append('%.4f %.4f m' % (X(seg.end.x), Y(seg.end.y)))
        elif isinstance(seg, Line):
            out.append('%.4f %.4f l' % (X(seg.end.x), Y(seg.end.y)))
        elif isinstance(seg, CubicBezier):
            out.append('%.4f %.4f %.4f %.4f %.4f %.4f c' % (X(seg.control1.x), Y(seg.control1.y), X(seg.control2.x), Y(seg.control2.y), X(seg.end.x), Y(seg.end.y)))
        elif isinstance(seg, QuadraticBezier):
            s0, c, e = seg.start, seg.control, seg.end
            c1 = (s0.x + 2 / 3 * (c.x - s0.x), s0.y + 2 / 3 * (c.y - s0.y)); c2 = (e.x + 2 / 3 * (c.x - e.x), e.y + 2 / 3 * (c.y - e.y))
            out.append('%.4f %.4f %.4f %.4f %.4f %.4f c' % (X(c1[0]), Y(c1[1]), X(c2[0]), Y(c2[1]), X(e.x), Y(e.y)))
        elif isinstance(seg, Close):
            out.append('h')
        elif isinstance(seg, Arc):
            raise ValueError('arc left after approximation')
    return '\n'.join(out)


def write_pdf(content, name):
    pdf = pikepdf.new()
    pg = pdf.add_blank_page(page_size=(W, H))
    pg.Contents = pdf.make_stream(content.encode())
    pg.MediaBox = [0, 0, W, H]; pg.CropBox = [0, 0, W, H]; pg.BleedBox = [0, 0, W, H]
    pg.TrimBox = [BL, BL, BL + TW, BL + TH]
    pdf.docinfo['/Title'] = name; pdf.docinfo['/Author'] = 'Peppermint · printpeppermint.com'
    pdf.docinfo['/Producer'] = 'Peppermint plate room'
    path = os.path.join(O, name); pdf.save(path); return path


def art_plate(svgfile, name, skip_white=True):
    ops = ['q']
    n = 0
    for hexc, p in paths(svgfile):
        if hexc in ('#ffffff',):
            continue
        c = COLMAP[hexc]
        ops.append('%g %g %g %g k' % c); ops.append(pdf_ops(p)); ops.append('f'); n += 1
    ops.append('Q')
    return write_pdf('\n'.join(ops) + '\n', name), n


def plates():
    out = {}
    out['front_cmyk'] = write_pdf('q %g %g %g %g k 0 0 %g %g re f Q\n' % (*RICH, W, H), f'{P}FRONT_1-CMYK_{V}.pdf')
    out['front_uv'], n = art_plate(os.path.join(SRC, 'Front_UV_MASK.svg'), f'{P}FRONT_2-RAISED-UV_{V}.pdf'); assert n == 6, n
    for nm in NAMES:
        out['back_' + nm], n = art_plate(os.path.join(SRC, f'Back_{nm}.svg'), f'{P}BACK_1-CMYK_{nm.replace("_", "-")}_{V}.pdf'); assert n == 4, (nm, n)
    return out


def svg_master(svgfile, label_fill, out_name, front=False):
    """Viewing master: bleed artboard, layers as groups, real colours for viewing."""
    body = []
    for hexc, p in paths(svgfile):
        if hexc == '#ffffff': continue
        body.append(f'<path d="{p.d()}" fill="{label_fill.get(hexc, hexc)}"/>')
    g = '\n'.join(body)
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
            f'width="{W:g}pt" height="{H:g}pt" viewBox="0 0 {W:g} {H:g}">\n')
    guides = (f'<g id="GUIDES" inkscape:groupmode="layer" inkscape:label="GUIDES (non-printing): trim + 1/8 in safe" fill="none" stroke-width="0.35">'
              f'<rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" stroke="#ff00ff"/>'
              f'<rect x="{BL+9}" y="{BL+9}" width="{TW-18}" height="{TH-18}" stroke="#00aaff" stroke-dasharray="2 2"/></g>\n')
    if front:
        s = (head + f'<!-- {P}FRONT master {V} (all 5 names) · trim 3.5 x 2 in at {BL},{BL} · bleed 1/16 in · CMYK rich black C60 M40 Y40 K100 flood · '
             f'RAISED-UV = raised clear gloss (shown #3A3A3E for viewing; press file = K100 mask PDF) · SVG is a viewing file -->\n'
             f'<g id="PRINT-CMYK" inkscape:groupmode="layer" inkscape:label="FRONT · 1 · CMYK rich black flood"><rect x="0" y="0" width="{W:g}" height="{H:g}" fill="#1E1E20"/></g>\n'
             f'<g id="RAISED-UV" inkscape:groupmode="layer" inkscape:label="FRONT · 2 · RAISED-UV (clear raised gloss, on top)" transform="translate({BL} {BL})">{g}</g>\n' + guides + '</svg>\n')
    else:
        s = (head + f'<!-- {P}BACK master {V} · white soft touch · K100 (their #1A1104) + K65 (their #696762 title) · no finish · SVG is a viewing file -->\n'
             f'<g id="PRINT-CMYK" inkscape:groupmode="layer" inkscape:label="BACK · 1 · CMYK (K only)" transform="translate({BL} {BL})">{g}</g>\n' + guides + '</svg>\n')
    path = os.path.join(O, out_name); open(path, 'w').write(s); return path


def masters():
    out = [svg_master(os.path.join(SRC, 'Front_UV_MASK.svg'), {'#000000': '#3A3A3E'}, f'{P}FRONT_master_{V}.svg', front=True)]
    for nm in NAMES:
        out.append(svg_master(os.path.join(SRC, f'Back_{nm}.svg'), {'#1a1104': '#231F20', '#696762': '#6E6C6A'}, f'{P}BACK_master_{nm.replace("_", "-")}_{V}.svg'))
    return out


if __name__ == '__main__':
    pl = plates(); json.dump(pl, open(os.path.join(O, '_plates.json'), 'w'), indent=1)
    for k, v in pl.items(): print('plate', k, os.path.basename(v))
    for m in masters(): print('svg', os.path.basename(m))
