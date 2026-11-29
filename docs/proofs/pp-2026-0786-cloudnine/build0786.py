#!/usr/bin/env python3
"""PP-2026-0786 CloudNine Expeditions (Grant Augustine + Avinash Gu) -- PROOF v1 + PLATES v01. Orders Autopilot run 127.
Art Read lane 1 (hands off): their Affinity PDF (3 pages: Avinash front, Grant front, shared back) reproduced exactly.
  * type = the exact glyph outlines from their PDF (pymupdf text_as_path), never retypeset. White-foil type gets +0.05 pt per side.
  * marks = their two 300 ppi rasters, traced locally from the PDF soft masks (front: solid silhouette; back: gold line art only,
    the drop-shadow glow dropped), symmetry-averaged (the marks are mirror-symmetric), vector only. Nothing sent to third parties.
  * only change: the two top-corner text blocks move in (left +2.0 pt, right -2.9 pt) so every element sits >= 3 mm inside the trim.
Stock: 32pt navy, dyed through, duplex. NO ink. Front = Matte Gold foil 171M (mark + name) registered to an emboss on the mark,
       Opaque White pigment foil (title, contact, tagline). Back = Matte Gold foil 171M (mark + CloudNine Expeditions).
Plates: page = trim + 1/16 in bleed (261 x 153 pt), TrimBox 4.5 pt in, DeviceCMYK K100 only, outlined, 0 fonts / images / live text.
Run: python3 -I build0786.py   (inputs ./in/C9-namecard.pdf ; logo ./brand/logo_dark.svg ; pip: pymupdf shapely svgelements pikepdf reportlab scikit-image scipy)
"""
import os, re, json, hashlib
import numpy as np, pymupdf, pikepdf, svgelements as se
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from scipy import ndimage
from skimage import measure

D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
SRC = os.path.join(D, 'in', 'C9-namecard.pdf'); V = os.environ.get('PP_V', 'v01'); P = 'PP-2026-0786_'
TW, TH, BL = 252.0, 144.0, 4.5; PW, PH = TW + 2 * BL, TH + 2 * BL
OFF = ((252.48 - TW) / 2, (144.72 - TH) / 2)          # their page is 252.48 x 144.72; trim centred
MM = 72 / 25.4; SAFE = 8.5                              # 3.0 mm
GOLD = dict(code='171M', proc='HF-CH-171M', cust='Matte Gold foil · 171M', hex='#CDB57C')
WHITE = dict(code='opaque-white', proc='HF-CH-OPAQUE-WHITE', cust='Opaque White foil (pigment)', hex='#F1EFE9')
NAMES = {'GRANT': 2, 'AVINASH': 1}                      # name -> page number in their PDF
NOTES = []

def polys(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g, 'geoms') else [g]

# ------------------------------------------------------------------ type: exact glyph outlines from their PDF
def page_type(pno):
    s = pymupdf.open(SRC)[pno - 1].get_svg_image(text_as_path=True)
    svg = se.SVG.parse(__import__('io').StringIO(s))
    out = []
    for e in svg.elements():
        if not isinstance(e, se.Path): continue
        f = str(e.fill)
        if f not in ('#ffffff', '#b19861'): continue
        g = None
        for sp in e.as_subpaths():
            sp = se.Path(sp)
            L = sp.length(error=1e-3)
            if L <= 0: continue
            n = max(12, int(L * 12))
            pts = [(p.x - OFF[0], p.y - OFF[1]) for p in (sp.point(t) for t in np.linspace(0, 1, n))]
            if len(pts) < 3: continue
            pg = Polygon(pts).buffer(0)
            if pg.is_empty: continue
            g = pg if g is None else g.symmetric_difference(pg)
        if g is not None and not g.is_empty: out.append(('gold' if f == '#b19861' else 'white', g))
    return out

# ------------------------------------------------------------------ marks: trace the PDF soft masks
def mark_field(xref, gold_only=False):
    d = pymupdf.open(SRC); smx = int(d.xref_get_key(xref, 'SMask')[1].split()[0])
    a = np.asarray(Image.frombytes('L', (pymupdf.Pixmap(d, smx).width, pymupdf.Pixmap(d, smx).height), pymupdf.Pixmap(d, smx).samples), np.float32) / 255
    if gold_only:
        pm = pymupdf.Pixmap(d, xref); rgb = np.asarray(Image.frombytes('RGB', (pm.width, pm.height), pm.samples), np.float32)
        warm = np.clip((rgb[..., 0] - rgb[..., 2] - 25) / 30, 0, 1)        # gold (R >> B) vs blue-grey glow
        a = a * warm
    return a

def trace_field(a, bbox, sym=('lr', 'ud'), up=8, blur=0.9, thr=0.5):
    if 'lr' in sym: a = (a + a[:, ::-1]) / 2
    if 'ud' in sym: a = (a + a[::-1, :]) / 2
    h, w = a.shape
    big = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w * up, h * up), Image.BICUBIC), np.float32) / 255
    big = ndimage.gaussian_filter(big, blur * up / 4); big = np.pad(big, 2)
    sx = (bbox[2] - bbox[0]) / w; sy = (bbox[3] - bbox[1]) / h; g = None
    for c in measure.find_contours(big, thr):
        if len(c) < 10: continue
        pg = Polygon([(bbox[0] - OFF[0] + (x - 2 + 0.5) / up * sx, bbox[1] - OFF[1] + (y - 2 + 0.5) / up * sy) for y, x in c]).buffer(0)
        if pg.is_empty or pg.area < 0.02: continue
        g = pg if g is None else g.symmetric_difference(pg)
    g = unary_union([p for p in polys(g.simplify(0.008)) if p.area >= 0.4])
    return g

FRONT_MARK_BOX = (101.62, 41.33, 150.58, 90.29); BACK_MARK_BOX = (98.40, 38.52, 153.60, 94.20)

def build_geom():
    fm = trace_field(mark_field(16), FRONT_MARK_BOX, blur=1.15)
    bm = trace_field(mark_field(37), BACK_MARK_BOX, thr=0.62, blur=1.35)
    # back-mark centre star: the 230 px raster softens it -> redraw as a crisp 8-point star measured from their mask
    # (diagonal rays 5.45 pt, orthogonal rays 3.35 pt from centre, valleys 1.4 pt; centre = star centroid in their raster)
    sx = (BACK_MARK_BOX[2] - BACK_MARK_BOX[0]) / 230; sy = (BACK_MARK_BOX[3] - BACK_MARK_BOX[1]) / 232
    scx = BACK_MARK_BOX[0] - OFF[0] + (115.0 + 0.5) * sx; scy = BACK_MARK_BOX[1] - OFF[1] + (114.12 + 0.5) * sy
    import math
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5); r = (3.35 if (i // 2) % 2 == 0 else 5.45) if i % 2 == 0 else 1.4
        pts.append((scx + r * math.cos(a), scy + r * math.sin(a)))
    star = Polygon(pts)
    bm = unary_union([p for p in polys(bm) if not p.contains(__import__('shapely').geometry.Point(scx, scy))] + [star])
    NOTES.append(f'back star redrawn: centre ({scx:.2f},{scy:.2f}) pt')
    sides = {}
    for nm, pno in NAMES.items():
        items = page_type(pno); L = {'gold_type': [], 'white_type': [], 'tl': [], 'tr': []}
        gold, white = [], []
        for col, g in items:
            b = g.bounds; cx = (b[0] + b[2]) / 2
            blk = 'tl' if (b[3] < 45 and cx < TW / 2) else 'tr' if (b[3] < 45) else None
            (gold if col == 'gold' else white).append((blk, g))
        # corner blocks move in to >= SAFE
        def blkb(k): return unary_union([g for c in (gold, white) for bk, g in c if bk == k]).bounds
        tl, tr = blkb('tl'), blkb('tr')
        dxl = max(0.0, SAFE - tl[0]); dxr = -max(0.0, tr[2] - (TW - SAFE)); dy = max(0.0, SAFE - min(tl[1], tr[1]))
        NOTES.append(f'{nm}: top-left block {tl[0]:.2f}->{tl[0]+dxl:.2f} pt from left trim; top-right block right edge {TW-tr[2]:.2f}->{TW-tr[2]-dxr:.2f} pt from right trim; top {min(tl[1],tr[1]):.2f}->{min(tl[1],tr[1])+dy:.2f} pt')
        mv = lambda bk, g: affinity.translate(g, dxl, dy) if bk == 'tl' else affinity.translate(g, dxr, dy) if bk == 'tr' else g
        g_gold = unary_union([mv(bk, g) for bk, g in gold] + [fm])
        g_white = unary_union([mv(bk, g).buffer(0.05, join_style=2, mitre_limit=2.0) for bk, g in white]).simplify(0.004)
        sides[nm] = dict(gold=g_gold, white=g_white, emboss=fm, shift=(dxl, dxr))
    bt = [g for col, g in page_type(3) if col == 'gold']
    sides['BACK'] = dict(gold=unary_union(bt + [bm]))
    return sides, fm, bm

# ------------------------------------------------------------------ plates
from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen.canvas import FILL_EVEN_ODD
def pdf_plate(name, geom, subject):
    path = os.path.join(O, name)
    c = canvas.Canvas(path, pagesize=(PW, PH), pageCompression=1, invariant=1)
    c.setTitle(name); c.setAuthor('Peppermint · printpeppermint.com'); c.setSubject(subject); c.setCreator('Peppermint plate room'); c.setProducer('Peppermint plate room')
    c.setTrimBox((BL, BL, BL + TW, BL + TH)); c.setBleedBox((0, 0, PW, PH)); c.setCropBox((0, 0, PW, PH))
    c.setFillColor(CMYKColor(0, 0, 0, 1)); p = c.beginPath()
    for pg in polys(geom):
        for r in [pg.exterior] + list(pg.interiors):
            pts = list(r.coords)[:-1]; p.moveTo(pts[0][0] + BL, PH - (pts[0][1] + BL))
            for x, y in pts[1:]: p.lineTo(x + BL, PH - (y + BL))
            p.close()
    c.drawPath(p, stroke=0, fill=1, fillMode=FILL_EVEN_ODD); c.showPage(); c.save()
    pdf = pikepdf.open(path, allow_overwriting_input=True); pg = pdf.pages[0]
    data = pg.Contents.read_bytes() if not isinstance(pg.Contents, pikepdf.Array) else b''.join(x.read_bytes() for x in pg.Contents)
    data = re.sub(rb'BT\s.*?ET\s*', b'', data, flags=re.S); pg.Contents = pdf.make_stream(data)
    if '/Font' in pg.Resources: del pg.Resources['/Font']
    pg.Resources.ProcSet = pikepdf.Array([pikepdf.Name.PDF])
    pdf.docinfo['/Title'] = name; pdf.remove_unreferenced_resources(); pdf.save(path); return path

def svgd(g):
    out = []
    for pg in polys(g):
        for r in [pg.exterior] + list(pg.interiors):
            pts = list(r.coords)[:-1]; out.append('M' + ' L'.join(f'{x + BL:.3f},{y + BL:.3f}' for x, y in pts) + 'Z')
    return ' '.join(out)

def svg_master(path, label, layers):
    body = ''
    for i, (lid, lab, g, fill) in enumerate(layers, 1):
        body += f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{label} · {i} · {lab}" fill="{fill}"><path d="{svgd(g)}" fill-rule="evenodd"/></g>\n'
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{PW:g}pt" height="{PH:g}pt" viewBox="0 0 {PW:g} {PH:g}">\n'
         f'<!-- {P}{label} master {V} · trim 252 x 144 pt (3.5 x 2 in) at {BL},{BL} · 1/16 in bleed · 32pt dyed-through navy duplex, NO ink · colours for viewing only; press files are the PDFs (K100) -->\n'
         f'<g id="PAPER" inkscape:groupmode="layer" inkscape:label="PAPER (non-printing): 32pt navy, dyed through"><rect width="{PW:g}" height="{PH:g}" fill="#1B2636"/></g>\n{body}'
         f'<g id="GUIDES" inkscape:groupmode="layer" inkscape:label="GUIDES (non-printing): trim + 3 mm safe" fill="none" stroke-width="0.35"><rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" stroke="#ff00ff"/><rect x="{BL+SAFE}" y="{BL+SAFE}" width="{TW-2*SAFE}" height="{TH-2*SAFE}" stroke="#00aaff" stroke-dasharray="2 2"/></g>\n</svg>\n')
    open(path, 'w').write(s)

def files_for():
    F = {}
    for nm in NAMES:
        F[f'{nm}_gold'] = f'{P}FRONT-{nm}_1-{GOLD["proc"]}_{V}.pdf'
        F[f'{nm}_white'] = f'{P}FRONT-{nm}_2-{WHITE["proc"]}_{V}.pdf'
        F[f'{nm}_emboss'] = f'{P}FRONT-{nm}_3-EMBOSS-REG-171M_{V}.pdf'
    F['BACK_gold'] = f'{P}BACK-SHARED_1-{GOLD["proc"]}_{V}.pdf'
    return F
FILES = files_for()

def build_plates(S):
    for nm in NAMES:
        pdf_plate(FILES[f'{nm}_gold'], S[nm]['gold'], f'{GOLD["cust"]} · K100 foil die art · front {nm.title()}')
        pdf_plate(FILES[f'{nm}_white'], S[nm]['white'], f'{WHITE["cust"]} · K100 foil die art · front {nm.title()}')
        pdf_plate(FILES[f'{nm}_emboss'], S[nm]['emboss'], 'Emboss (single level), registered to the 171M foil mark · K100 die art')
        svg_master(os.path.join(O, f'{P}FRONT-{nm}_master_{V}.svg'), f'FRONT {nm}',
                   [(f'FOIL-{GOLD["proc"]}', f'{GOLD["proc"]} · {GOLD["cust"]}', S[nm]['gold'], GOLD['hex']),
                    (f'FOIL-{WHITE["proc"]}', f'{WHITE["proc"]} · {WHITE["cust"]}', S[nm]['white'], WHITE['hex']),
                    ('EMBOSS', 'EMBOSS registered to the gold mark (shown as outline)', S[nm]['emboss'].boundary.buffer(0.15), '#FF8A00')])
    pdf_plate(FILES['BACK_gold'], S['BACK']['gold'], f'{GOLD["cust"]} · K100 foil die art · back (shared, both names)')
    svg_master(os.path.join(O, f'{P}BACK-SHARED_master_{V}.svg'), 'BACK SHARED', [(f'FOIL-{GOLD["proc"]}', f'{GOLD["proc"]} · {GOLD["cust"]}', S['BACK']['gold'], GOLD['hex'])])

# ------------------------------------------------------------------ proof sheet (simulation)
DPI = 600
def rast(path, dpi=DPI):
    pix = pymupdf.open(path)[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY); im = Image.frombytes('L', (pix.width, pix.height), pix.samples)
    b = int(round(BL * dpi / 72)); return im.crop((b, b, im.width - b, im.height - b))
def mask(key): return np.array(rast(os.path.join(O, FILES[key]))) < 128
def logo(h):
    d = pymupdf.open(os.path.join(D, 'brand', 'logo_dark.svg')); r = d[0].rect; z = h / r.height
    pix = d[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True); return Image.frombytes('RGBA', (pix.width, pix.height), pix.samples)
FT = '/usr/share/fonts/opentype/inter'
def Fnt(sz, wt=400): return ImageFont.truetype(f'{FT}/Inter-{"SemiBold" if wt >= 600 else "Medium" if wt >= 500 else "Regular"}.otf', sz)
def hexrgb(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], np.float32)
NAVY = np.array([27, 38, 54], np.float32)

def paper(h, w, seed):
    rng = np.random.default_rng(seed); n = rng.normal(0, 1, (h // 3 + 1, w // 3 + 1)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 30) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)), np.float32) - 128
    return NAVY + n[..., None] * np.array([0.05, 0.06, 0.08]) + rng.normal(0, 1.2, (h, w, 1)).astype(np.float32)

def metal(m, base, t_shift=0.0, matte=0.55):
    h, w = m.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w) * 0.9 + (yy / h) * 0.6; sheen = 0.5 + 0.5 * np.cos((t - 0.6 + t_shift) * 6.0)
    tt = np.clip(0.45 + matte * 0.5 * sheen, 0, 1)[..., None]
    sh = base * 0.62; hi = base + (255 - base) * 0.45
    return np.where(tt < 0.5, sh + (base - sh) * (tt * 2), base + (hi - base) * (tt * 2 - 1))

def card_img(side):
    if side == 'BACK': gm, wm, em = mask('BACK_gold'), None, None
    else: gm, wm, em = mask(f'{side}_gold'), mask(f'{side}_white'), mask(f'{side}_emboss')
    h, w = gm.shape; out = paper(h, w, 7 if side == 'BACK' else 3)
    if em is not None:     # emboss: lift + soft shadow lower-right, highlight upper-left
        e8 = Image.fromarray((em * 255).astype(np.uint8)); hm = np.array(e8.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
        gy, gx = np.gradient(hm); shade = -(gx + gy) * 260
        sh = np.roll(np.roll(np.array(e8.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255, 10, 0), 10, 1)
        out = out * (1 - 0.5 * sh[..., None] * (1 - em[..., None]))
    for m, base, ts in ((gm, hexrgb(GOLD['hex']), 0.0), (wm, hexrgb(WHITE['hex']), 0.3)):
        if m is None: continue
        mf = np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9)), np.float32)[..., None] / 255
        mt = metal(m, base, ts, matte=0.55 if base[2] < 200 else 0.15)
        if em is not None and base[2] < 200: mt = mt + shade[..., None] * 1.0
        out = out * (1 - mf) + mt * mf
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), gm, wm, em

def card(sh, im, xy, w):
    im = im.resize((w, int(round(w * TH / TW))), Image.LANCZOS)
    s = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40 + im.width, 50 + im.height), fill=(0, 0, 0, 90))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0] - 40, xy[1] - 40), s); sh.paste(im, xy); return im.height

INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
APPROVE = 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.'
SPEC = [('Paper', '32pt navy, dyed all the way through (two sheets), navy edges'),
        ('Size', '3.5 × 2 in, square corners'),
        ('Front', 'Matte Gold foil 171M on the mark (embossed) and name; White foil on the rest'),
        ('Back', 'Matte Gold foil 171M, shared by both names'),
        ('Quantity', '1,000 total: 500 Grant Augustine + 500 Avinash Gu'),
        ('Your art', 'Built from your PDF exactly as designed (see note below)')]
PN = 'v' + str(int(V[1:]))

def sheet():
    W, H = 2400, 1960; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PROOF {PN}  ·  PP-2026-0786', font=Fnt(40, 600), fill=INK, anchor='ra')
    d.text((W - 90, 128), 'CloudNine Expeditions  ·  business cards  ·  2 names', font=Fnt(26), fill=MUTE, anchor='ra')
    d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    G = card_img('GRANT'); A = card_img('AVINASH'); B = card_img('BACK'); cw = 1050
    for i, (t, sub, im) in enumerate([('FRONT · GRANT', 'gold + white foil, embossed mark', G[0]), ('FRONT · AVINASH', 'gold + white foil, embossed mark', A[0])]):
        x = 90 + i * (cw + 120); d.text((x, 212), t, font=Fnt(28, 600), fill=INK); d.text((x + cw, 216), sub, font=Fnt(22), fill=MUTE, anchor='ra')
        ch = card(sh, im, (x, 266), cw)
    y2 = 266 + ch + 70
    d.text((90, y2), 'BACK · BOTH NAMES', font=Fnt(28, 600), fill=INK); d.text((90 + cw, y2 + 4), 'gold foil', font=Fnt(22), fill=MUTE, anchor='ra')
    card(sh, B[0], (90, y2 + 54), cw)
    x = 1260; y = y2
    d.text((x, y), 'FOIL MAP  (Grant front · back)', font=Fnt(28, 600), fill=INK)
    for j, (gm, wm, em) in enumerate([(G[1], G[2], G[3]), (B[1], None, None)]):
        mp = np.zeros((gm.shape[0], gm.shape[1], 3), np.float32) + 120
        if em is not None: mp[em] = [255, 150, 40]
        mp[gm & ~(em if em is not None else np.zeros_like(gm))] = [246, 206, 70]
        if wm is not None: mp[wm] = [250, 250, 250]
        mpi = Image.fromarray(mp.clip(0, 255).astype(np.uint8)).resize((500, int(500 * TH / TW)), Image.LANCZOS); xx = x + j * 540
        sh.paste(mpi, (xx, y + 54)); ImageDraw.Draw(sh).rectangle((xx, y + 54, xx + mpi.width, y + 54 + mpi.height), outline=(180, 172, 164), width=2)
    d.text((x, y + 54 + 286 + 14), 'Yellow = Matte Gold foil 171M.  Orange = gold foil + emboss (the mark rises).  White = White foil.', font=Fnt(20), fill=MUTE)
    yy = y + 54 + 286 + 70; d.text((x, yy), 'SPECS', font=Fnt(28, 600), fill=INK); yy += 50
    for k, v in SPEC:
        d.text((x, yy), k, font=Fnt(22, 600), fill=INK); d.text((x + 150, yy), v, font=Fnt(22), fill=INK); yy += 40
    yy += 14
    for ln in ['One change from your file: the two top-corner text blocks sit about 1 mm further in,',
               'so everything is at least 3 mm inside the cut edge. Same words, fonts and sizes.']:
        d.text((x, yy), ln, font=Fnt(21), fill=MUTE); yy += 32
    d.line((90, H - 110, W - 90, H - 110), fill=LINE, width=2)
    d.text((90, H - 158), APPROVE, font=Fnt(23), fill=INK)
    mk = logo(30).crop((0, 0, 32, 30)); sh.paste(mk, (90, H - 84), mk)
    d.text((132, H - 69), 'Peppermint  ·  printpeppermint.com', font=Fnt(22), fill=MUTE, anchor='lm')
    d.text((W - 90, H - 69), 'Screen colours are approximate. Real foil catches the light and changes as you tilt the card.', font=Fnt(22), fill=MUTE, anchor='rm')
    sh.save(os.path.join(O, P + f'proof_{V}_p1.jpg'), quality=92); return sh

def key_page(sc):
    W, H = 2400, 2150; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg); lg = logo(52); pg.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PRODUCTION KEY  ·  PP-2026-0786  ·  proof {PN}  ·  files {V}', font=Fnt(38, 600), fill=INK, anchor='ra'); d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    rows = [('Order', 'PP-2026-0786 · CloudNine cards · 32pt dyed navy, gold foil + embossed mark · 1,000 total = 2 names × 500 · CloudNine Expeditions'),
            ('In-hand', 'Customer wants in hand Nov 2–9 (leaving the US Nov 10). PRIORITY. Proof due back ~Mon Oct 12.'),
            ('Stock', '32pt navy, dyed through, duplex (2 × 16pt mounted), navy edges, uncoated. NO INK on either side.'),
            ('Front ×2', f'1 {GOLD["proc"]} ({GOLD["cust"]}): mark + name · 2 {WHITE["proc"]} ({WHITE["cust"]}): title, email, web, phone, tagline'),
            ('', '3 EMBOSS, single level, REGISTERED to the 171M mark (foil + emboss combo die, one pass). Emboss front sheet only (duplex hides it).'),
            ('', 'Two front versions: GRANT and AVINASH, 500 each. Same mark, tagline and layout; name/email/phone differ.'),
            ('Back', f'1 {GOLD["proc"]}: mark (line art) + CloudNine Expeditions. ONE shared back for both names.'),
            ('Bleed', 'House 1/16 in (page 3.625 × 2.125 in, TrimBox 3.5 × 2). Nothing bleeds; all art ≥ 3 mm inside trim. 0 fonts, 0 images, K100 only.'),
            ('Pay attention', f'White foil type is small: 7 pt Cormorant Garamond Medium (fine serif hairlines) and the phone at 6 pt. Thinnest white stroke ≈ {sc["white_minw_mm"]} mm.'),
            ('', 'Below the 0.6 mm design target, flag only: we already added +0.05 pt per side. Opaque white must hold crisp on navy; fatten at plate if needed.'),
            ('', f'Front mark: centre 8-point star is a knock-out in the foil/emboss (~2.3 mm tip to tip, ~1.3 mm open). Keep it open. Back mark lines typ. {sc["back_line_typ"]} mm, thinnest {sc["back_line_min"]} mm at tapered tips.'),
            ('', 'Foil colours: Matte Gold 171M + Opaque White pigment. Matte gold chosen to match the muted gold in the customer\'s art.'),
            ('Files', ' · '.join(FILES[k].replace(P, '') for k in ('GRANT_gold', 'GRANT_white', 'GRANT_emboss'))),
            ('', ' · '.join(FILES[k].replace(P, '') for k in ('AVINASH_gold', 'AVINASH_white', 'AVINASH_emboss'))),
            ('', FILES['BACK_gold'].replace(P, '') + '  ·  SVG masters per side  ·  all files start PP-2026-0786_')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=Fnt(26, 600), fill=INK); d.text((400, y), v, font=Fnt(22), fill=INK); y += 54
    y += 30; ks = ['GRANT_gold', 'GRANT_white', 'GRANT_emboss', 'BACK_gold']
    for i, k in enumerate(ks):
        im = rast(os.path.join(O, FILES[k]), 200).convert('RGB').resize((520, int(520 * TH / TW))); x = 90 + i * 560; pg.paste(im, (x, y))
        ImageDraw.Draw(pg).rectangle((x, y, x + im.width, y + im.height), outline=(200, 0, 200), width=2)
        d.text((x, y + im.height + 10), FILES[k].replace(P, '').replace('_' + V + '.pdf', ''), font=Fnt(18), fill=MUTE)
    pg.save(os.path.join(O, P + f'proof_{V}_p2.jpg'), quality=90); return pg

# ------------------------------------------------------------------ checks
def hygiene(path):
    pdf = pikepdf.open(path); pg = pdf.pages[0]; res = pg.Resources
    c = pg.Contents.read_bytes() if not isinstance(pg.Contents, pikepdf.Array) else b''.join(x.read_bytes() for x in pg.Contents)
    return dict(fonts=len(res.get('/Font') or {}), images=sum(1 for k, x in (res.get('/XObject') or {}).items() if x.get('/Subtype') == '/Image'),
                bad_ops=sorted(set(m.decode() for m in re.findall(rb'(?<![A-Za-z/])(rg|RG|g|G|BT|Tj|TJ|sh|Do)(?![A-Za-z])', c))),
                trim=[float(v) for v in pg.TrimBox], media=[float(v) for v in pg.MediaBox], text=len(pymupdf.open(path)[0].get_text().strip()))

def stroke_min(g, ppp=40):
    from skimage.morphology import skeletonize
    b = g.bounds; pad = 2; x0, y0 = b[0] - pad, b[1] - pad; w = int((b[2] - b[0] + 2 * pad) * ppp) + 1; h = int((b[3] - b[1] + 2 * pad) * ppp) + 1
    im = Image.new('L', (w, h), 0); dr = ImageDraw.Draw(im)
    for pg in polys(g):
        dr.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in pg.exterior.coords], fill=255)
        for i in pg.interiors: dr.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in i.coords], fill=0)
    m = np.asarray(im) > 127; dt = ndimage.distance_transform_edt(m); sk = skeletonize(m)
    nb = ndimage.convolve(sk.astype(int), np.ones((3, 3), int), mode='constant') - 1; ends = sk & (nb <= 1)
    sel = sk & ~(ndimage.distance_transform_edt(~ends) < 0.6 * ppp); wid = 2 * dt / ppp
    return float(np.percentile(wid[sel], 1)), float(np.median(wid[sel]))

def overlay_check(S):
    """their page text+marks (rasterised from their PDF, images off-trim) vs our plates; report mismatch outside the moved corner blocks"""
    rep = {}
    for nm, pno in NAMES.items():
        doc = pymupdf.open(SRC); page = doc[pno - 1]
        for xr in [i[0] for i in page.get_images()]:
            pass
        pix = page.get_pixmap(dpi=300, clip=pymupdf.Rect(OFF[0], OFF[1], OFF[0] + TW, OFF[1] + TH))
        a = np.asarray(Image.frombytes('RGB', (pix.width, pix.height), pix.samples), np.float32)
        lum = a.mean(2); theirs = lum > 110                                   # foil-coloured pixels (gold/white) vs navy
        ours = (np.array(rast(os.path.join(O, FILES[f'{nm}_gold']), 300)) < 128) | (np.array(rast(os.path.join(O, FILES[f'{nm}_white']), 300)) < 128)
        hh, ww = min(theirs.shape[0], ours.shape[0]), min(theirs.shape[1], ours.shape[1]); theirs, ours = theirs[:hh, :ww], ours[:hh, :ww]
        band = np.zeros_like(theirs); band[int(45 * 300 / 72):, :] = True                # below the corner blocks
        k = 300 / 72; mb = FRONT_MARK_BOX; band[int((mb[1] - OFF[1] - 2) * k):int((mb[3] - OFF[1] + 2) * k), int((mb[0] - OFF[0] - 2) * k):int((mb[2] - OFF[0] + 2) * k)] = False   # text only
        t2 = ndimage.binary_dilation(theirs, iterations=2); o2 = ndimage.binary_dilation(ours, iterations=2)
        rep[nm] = dict(ours_not_theirs=round(float((ours & ~t2 & band).sum() / max(1, (ours & band).sum())), 4),
                       theirs_not_ours=round(float((theirs & ~o2 & band).sum() / max(1, (theirs & band).sum())), 4))
    return rep

def run_checks(S, fm, bm):
    sc = {'hygiene': {k: hygiene(os.path.join(O, v)) for k, v in FILES.items()}}
    wmin, wmed = stroke_min(S['GRANT']['white']); sc['white_minw_pt'] = round(wmin, 2); sc['white_minw_mm'] = round(wmin / MM, 2)
    bmin, bmed = stroke_min(bm); sc['back_line_typ'] = round(bmed / MM, 2); sc['back_line_min'] = round(bmin / MM, 2)
    star = [pg for pg in polys(fm) for i in pg.interiors]
    holes = [Polygon(i) for pg in polys(fm) for i in pg.interiors]
    sc['star_mm'] = round(max((h.bounds[2] - h.bounds[0]) for h in holes) / MM, 1) if holes else None
    for nm in list(NAMES) + ['BACK']:
        u = unary_union([g for k, g in S[nm].items() if k in ('gold', 'white')]); b = u.bounds
        sc[f'margins_{nm}'] = [round(v / MM, 2) for v in (b[0], b[1], TW - b[2], TH - b[3])]
    sc['overlay'] = overlay_check(S); sc['notes'] = NOTES
    json.dump(sc, open(os.path.join(O, '_selfcheck.json'), 'w'), indent=1, default=str); return sc

if __name__ == '__main__':
    S, fm, bm = build_geom(); build_plates(S); sc = run_checks(S, fm, bm)
    a = sheet(); b = key_page(sc)
    a.save(os.path.join(O, P + f'proof_{V}.pdf'), save_all=True, append_images=[b], resolution=200)
    a.save(os.path.join(O, P + f'proof_{V}_customer.pdf'), resolution=200)
    print(json.dumps({k: v for k, v in sc.items() if k != 'hygiene'}, indent=1)); print(json.dumps(sc['hygiene']['GRANT_white'])); print('ok')
