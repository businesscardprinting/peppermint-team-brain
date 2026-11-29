#!/usr/bin/env python3
"""PP-2026-0788 Ellis & Thomas, Sapphire Authority Team Set (7 names) -- PROOF v1 + PLATES v01. Orders Autopilot run 129.
Rebuilt as clean vector from our approved layout (layout.jpg, 1300 px card = 252 pt): positions/sizes measured from the layout.
Type: Cormorant Garamond (monogram 600, firm name 700, person name 600, contact 600) + Montserrat 500 (tracked caps),
outlined from the Google variable fonts (static instances). Rules redrawn as rectangles.
Stock: 32pt deep navy dyed-through duplex, NO ink. Front: Warm Gold foil 104 (HF-CH-104) on everything + emboss registered
to the foil on the E|T monogram (incl. its rule) and ELLIS & THOMAS. Back (x7): Warm Gold foil 104, flat.
Plates: page = trim + 1/16 in bleed (261 x 153 pt), TrimBox 252 x 144 at 4.5 pt, DeviceCMYK K100, 0 fonts / images / text.
Run: python3 -I src/build0788.py
"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pymupdf, pikepdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from shapely import affinity
from scipy import ndimage
import fontgeo as F
import pp_brand as B

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
V = 'v01'; P = 'PP-2026-0788_'
TW, TH, BL = 252.0, 144.0, 4.5; PW, PH = TW + 2 * BL, TH + 2 * BL
MM = 72 / 25.4; SAFE = 3 * MM
SX = 1300 / 252; SY = 741 / 144            # layout px per pt (card 1300 x 741 px in layout.jpg)
FOIL = dict(code='104', proc='HF-CH-104', cust='Warm Gold foil', hex='#C9A25B')
MIN_PT = 7.0
FAT = 0.04
NOTES = []

PEOPLE = [  # exactly as in Business_Card_Order.xlsx (straight apostrophe kept: the layout has no curly quotes anywhere)
    ('DON-THOMAS', 'Don Thomas, II', 'Attorney', 'don@ellisandthomas.com', 500),
    ('CAMERON-ELLIS', 'Cameron Ellis', 'Attorney', 'cameron@ellisandthomas.com', 500),
    ('MELINDA-BANAMAR', 'Melinda Banamar', 'Office Manager', 'melinda@ellisandthomas.com', 250),
    ('NELLY-SALAMANCA', 'Nelly Salamanca', 'Litigation Paralegal', 'nelly@ellisandthomas.com', 250),
    ('RUTH-OCAMPO', "Ruth O'Campo", 'Case Manager', 'ruth@ellisandthomas.com', 250),
    ('YANELY-CABELLO', 'Yanely Cabello', 'Case Manager', 'yanely@ellisandthomas.com', 250),
    ('BRIANNA-GONZALEZ', 'Brianna Gonzalez', 'Case Manager', 'brianna@ellisandthomas.com', 250)]
PHONE = '[phone removed]'; WEB = 'www.ellisandthomas.com'; ADDR1 = '3401 Allen Parkway #200'; ADDR2 = 'Houston, TX 77019'


def polys(g):
    if g is None or g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']


def place(g, left=None, right=None, cx=None, bottom=None, baseline_shift=None):
    b = g.bounds; dx = dy = 0
    if left is not None: dx = left - b[0]
    if right is not None: dx = right - b[2]
    if cx is not None: dx = cx - (b[0] + b[2]) / 2
    if bottom is not None: dy = bottom - b[3]
    return affinity.translate(g, dx, dy)


def tline(text, fam, w, size, track=0.0, left=None, right=None, cx=None, baseline=0.0):
    g, _, _ = F.text_geom(text, fam, w, size, 0, baseline, track)
    return place(g, left=left, right=right, cx=cx)


def fit_track(text, fam, w, size, width):
    lo, hi = -0.05, 0.8
    for _ in range(40):
        m = (lo + hi) / 2; g, _, _ = F.text_geom(text, fam, w, size, 0, 0, m); ww = g.bounds[2] - g.bounds[0]
        lo, hi = (m, hi) if ww < width else (lo, m)
    return (lo + hi) / 2


def rule(x0, x1, yc, t):
    return box(x0, yc - t / 2, x1, yc + t / 2)


# ------------------------------------------------------------------ front
def build_front():
    E = tline('E', 'corm', 600, 36.3, left=534 / SX, baseline=347 / SY)
    T = tline('T', 'corm', 600, 36.3, left=679 / SX, baseline=347 / SY)
    vr = box(650.5 / SX - 0.37, 201 / SY, 650.5 / SX + 0.37, 356 / SY)          # 0.74 pt monogram rule
    mono = unary_union([E, T, vr])
    tr = fit_track('ELLIS & THOMAS', 'corm', 700, 16.17, 134.7)
    firm = tline('ELLIS & THOMAS', 'corm', 700, 16.17, tr, cx=(304 + 999) / 2 / SX, baseline=470 / SY)
    hr = rule(583 / SX, 717 / SX, 504 / SY, 0.43)                                 # layout 0.37 pt -> 0.43 pt (0.15 mm)
    # tagline: layout ~5.55 pt (tracked caps) -> 7 pt, tracking kept at the layout's 0.326 em
    tag = tline('ATTORNEYS AT LAW', 'mont', 500, MIN_PT, 0.326, cx=(431 + 868) / 2 / SX, baseline=547 / SY)
    NOTES.append(f'front firm-name tracking {tr:.3f} em at 16.17 pt')
    foil = unary_union([mono, firm, hr, tag])
    emb = unary_union([mono, firm])
    return dict(foil=foil, emboss=emb, parts=dict(mono=mono, firm=firm, rule=hr, tag=tag))


# ------------------------------------------------------------------ back
def build_back(name, title, email):
    trf = fit_track('ELLIS & THOMAS', 'corm', 700, 10.88, 89.6)
    firm = tline('ELLIS & THOMAS', 'corm', 700, 10.88, trf, left=97 / SX, baseline=155 / SY)
    fw = firm.bounds[2] - firm.bounds[0]
    # tagline: layout 3.9 pt -> 7 pt; tracking reduced so it spans exactly the firm name (keeps the block's width)
    trt = fit_track('ATTORNEYS AT LAW', 'mont', 500, MIN_PT, fw)
    tag = tline('ATTORNEYS AT LAW', 'mont', 500, MIN_PT, trt, left=firm.bounds[0], baseline=196 / SY)
    hr = rule(95 / SX, 196 / SX, 226 / SY, 0.43)
    nm = tline(name, 'corm', 600, 13.4, left=97 / SX, baseline=591 / SY)
    ttl = tline(title.upper(), 'mont', 500, MIN_PT, 0.30, left=94 / SX, baseline=649 / SY)   # layout 4.7 pt -> 7 pt
    R = 1206 / SX
    lines = [(PHONE, 460), (email, 505), (WEB, 548), (ADDR1, 606), (ADDR2, 650)]
    ct = [tline(t, 'corm', 600, MIN_PT, right=R, baseline=y / SY) for t, y in lines]       # layout ~6.8 pt -> 7 pt
    # Cormorant hairlines at 7 pt fall under the 0.10 mm floor: +0.04 pt per side on the person name + contact lines (plate compensation)
    nm = nm.buffer(FAT, join_style=2, mitre_limit=2.0); ct = [unary_union(ct).buffer(FAT, join_style=2, mitre_limit=2.0)]
    foil = unary_union([firm, tag, hr, nm, ttl] + ct)
    return dict(foil=foil, parts=dict(firm=firm, tag=tag, rule=hr, name=nm, title=ttl, contact=unary_union(ct)),
                tracks=dict(firm=trf, tag=trt), texts=dict(name=name, title=title.upper(), phone=PHONE, email=email, web=WEB, addr1=ADDR1, addr2=ADDR2))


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
         f'<!-- {P}{label} master {V} · trim 252 x 144 pt (3.5 x 2 in) at {BL},{BL} · 1/16 in bleed · 32pt deep navy dyed-through duplex, NO ink · colours for viewing only; press files are the PDFs (K100) -->\n'
         f'<g id="PAPER" inkscape:groupmode="layer" inkscape:label="PAPER (non-printing): 32pt deep navy, dyed through"><rect width="{PW:g}" height="{PH:g}" fill="#1D2B46"/></g>\n{body}'
         f'<g id="GUIDES" inkscape:groupmode="layer" inkscape:label="GUIDES (non-printing): trim + 3 mm safe" fill="none" stroke-width="0.35"><rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" stroke="#ff00ff"/><rect x="{BL+SAFE:.3f}" y="{BL+SAFE:.3f}" width="{TW-2*SAFE:.3f}" height="{TH-2*SAFE:.3f}" stroke="#00aaff" stroke-dasharray="2 2"/></g>\n</svg>\n')
    open(path, 'w').write(s)


FILES = {'FRONT_foil': f'{P}FRONT_1-{FOIL["proc"]}_{V}.pdf', 'FRONT_emboss': f'{P}FRONT_2-EMBOSS-REG-104_{V}.pdf'}
for k, *_ in PEOPLE: FILES[f'{k}_foil'] = f'{P}BACK-{k}_1-{FOIL["proc"]}_{V}.pdf'
MASTERS = {'FRONT': f'{P}FRONT_master_{V}.svg'}
for k, *_ in PEOPLE: MASTERS[k] = f'{P}BACK-{k}_master_{V}.svg'


def build_plates(FR, BK):
    pdf_plate(FILES['FRONT_foil'], FR['foil'], f'{FOIL["cust"]} {FOIL["code"]} ({FOIL["proc"]}) · K100 foil die art · front (all 7 names)')
    pdf_plate(FILES['FRONT_emboss'], FR['emboss'], 'Emboss (single level), registered to the 104 foil on the E|T monogram + ELLIS & THOMAS · K100 die art')
    svg_master(os.path.join(O, MASTERS['FRONT']), 'FRONT',
               [(f'FOIL-{FOIL["proc"]}', f'{FOIL["proc"]} · {FOIL["cust"]}', FR['foil'], FOIL['hex']),
                ('EMBOSS-REG-104', 'EMBOSS registered to the foil (outline only)', FR['emboss'].boundary.buffer(0.12), '#FF8A00')])
    for k, nm, *_ in PEOPLE:
        pdf_plate(FILES[f'{k}_foil'], BK[k]['foil'], f'{FOIL["cust"]} {FOIL["code"]} ({FOIL["proc"]}) · K100 foil die art · back {nm}')
        svg_master(os.path.join(O, MASTERS[k]), f'BACK {k}', [(f'FOIL-{FOIL["proc"]}', f'{FOIL["proc"]} · {FOIL["cust"]}', BK[k]['foil'], FOIL['hex'])])


# ------------------------------------------------------------------ checks
def rast(path, dpi=600):
    pix = pymupdf.open(path)[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY); im = Image.frombytes('L', (pix.width, pix.height), pix.samples)
    b = int(round(BL * dpi / 72)); return im.crop((b, b, im.width - b, im.height - b))


def to_mask(g, ppp=24, pad=2.0):
    b = g.bounds; x0, y0 = b[0] - pad, b[1] - pad
    w = int((b[2] - b[0] + 2 * pad) * ppp) + 1; h = int((b[3] - b[1] + 2 * pad) * ppp) + 1
    im = Image.new('L', (w, h), 0); dr = ImageDraw.Draw(im)
    for pg in polys(g):
        dr.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in pg.exterior.coords], fill=255)
        for i in pg.interiors: dr.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in i.coords], fill=0)
    return np.asarray(im) > 127


def widths(m, ppp):
    from skimage.morphology import skeletonize
    dt = ndimage.distance_transform_edt(m); sk = skeletonize(m)
    nb = ndimage.convolve(sk.astype(int), np.ones((3, 3), int), mode='constant') - 1; ends = sk & (nb <= 1)
    sel = sk & ~(ndimage.distance_transform_edt(~ends) < 0.6 * ppp)      # ignore the tapered last 0.6 pt of stroke ends
    return 2 * dt[sel] / ppp


def stroke_stats(g, ppp=24):
    w = widths(to_mask(g, ppp), ppp)
    return dict(min_mm=round(float(w.min()) / MM, 3), p1_mm=round(float(np.percentile(w, 1)) / MM, 3), med_mm=round(float(np.median(w)) / MM, 3))


def gap_stats(g, ppp=24):
    """width of navy (unfoiled) channels inside the foil: counters, letter gaps; only where both sides are foil"""
    from skimage.morphology import skeletonize
    m = to_mask(g, ppp); halo = ndimage.binary_dilation(m, iterations=int(0.4 * MM * ppp)); near = halo & ~m
    sk = skeletonize(near); dfoil = ndimage.distance_transform_edt(~m); drim = ndimage.distance_transform_edt(halo)
    sel = sk & (dfoil < drim - 1)
    ww = 2 * dfoil[sel] / ppp
    return dict(min_mm=round(float(ww.min()) / MM, 3), p1_mm=round(float(np.percentile(ww, 1)) / MM, 3)) if ww.size else {}


def hygiene(path):
    pdf = pikepdf.open(path); pg = pdf.pages[0]; res = pg.Resources
    c = pg.Contents.read_bytes() if not isinstance(pg.Contents, pikepdf.Array) else b''.join(x.read_bytes() for x in pg.Contents)
    return dict(fonts=len(res.get('/Font') or {}), images=sum(1 for k, x in (res.get('/XObject') or {}).items() if x.get('/Subtype') == '/Image'),
                bad_ops=sorted(set(m.decode() for m in re.findall(rb'(?<![A-Za-z/])(rg|RG|g|G|BT|Tj|TJ|sh|Do|cs|scn)(?![A-Za-z])', c))),
                k_ops=len(re.findall(rb'0 0 0 1 k', c)), trim=[float(v) for v in pg.TrimBox], media=[float(v) for v in pg.MediaBox],
                text=len(pymupdf.open(path)[0].get_text().strip()))


def _real(lost, w, k=3.0):
    out = []
    for p in polys(lost):
        bb = p.bounds; L = max(bb[2] - bb[0], bb[3] - bb[1])
        if L > max(k * w, 0.5 * MM) and p.area > 0.6 * w * w: out.append(p)   # a real stroke/channel section >= 0.5 mm long, not a tapered tip
    return out


def thinnest(g, mode='stroke', ws=(0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20, 0.25, 0.30)):
    """vector morphology scan. stroke: smallest w (mm) whose opening removes a real stroke section (>= 0.5 mm long);
    gap: smallest w whose closing fills a real navy channel. Thinnest feature lies between the previous step and w. 0.3+ = none found."""
    for wm in ws:
        w = wm * MM
        lost = g.difference(g.buffer(-w / 2, 8).buffer(w / 2, 8)) if mode == 'stroke' else g.buffer(w / 2, 8).buffer(-w / 2, 8).difference(g)
        r = _real(lost, w)
        if r: return wm, [round(v, 1) for v in max(r, key=lambda p: p.area).bounds]
    return 0.3, None


def run_checks(FR, BK):
    sc = {'hygiene': {k: hygiene(os.path.join(O, v)) for k, v in FILES.items()}}
    fe = unary_union([FR['parts']['mono'], FR['parts']['firm']])
    sc['emboss_xor_vector_pt2'] = round(fe.symmetric_difference(FR['emboss']).area, 6)
    ef = np.array(rast(os.path.join(O, FILES['FRONT_emboss']), 1200)) < 128
    ff = np.array(rast(os.path.join(O, FILES['FRONT_foil']), 1200)) < 128
    fm = np.array(Image.fromarray(ff.astype(np.uint8) * 255))
    sc['emboss_outside_foil_px_1200dpi'] = int((ef & ~ff).sum()); sc['emboss_px'] = int(ef.sum())
    # emboss vs foil restricted to monogram+firm region (raster XOR inside the emboss bbox, rule/tagline excluded)
    k = 1200 / 72; eb = FR['emboss'].bounds; y1 = int((FR['parts']['rule'].bounds[1] - 0.5) * k)
    sub = (slice(int((eb[1] - 1) * k), min(y1, int((eb[3] + 1) * k))), slice(int((eb[0] - 1) * k), int((eb[2] + 1) * k)))
    sc['emboss_xor_raster_px_1200dpi'] = int((ef[sub] ^ ff[sub]).sum())
    th = {}
    for lab, g in [('front_monogram', FR['parts']['mono']), ('front_firm', FR['parts']['firm']), ('front_tag', FR['parts']['tag']), ('front_rule', FR['parts']['rule'])] + \
                  [(f'back_{p}', BK['NELLY-SALAMANCA']['parts'][p]) for p in ('firm', 'tag', 'rule', 'title')]:
        th[lab] = dict(stroke=thinnest(g, 'stroke'), gap=thinnest(g, 'gap'))
    for kk, *_ in PEOPLE:
        th[f'name_{kk}'] = dict(stroke=thinnest(BK[kk]['parts']['name'], 'stroke'), gap=thinnest(BK[kk]['parts']['name'], 'gap'))
        th[f'contact_{kk}'] = dict(stroke=thinnest(BK[kk]['parts']['contact'], 'stroke'), gap=thinnest(BK[kk]['parts']['contact'], 'gap'))
    th['emboss'] = dict(stroke=thinnest(FR['emboss'], 'stroke'), gap=thinnest(FR['emboss'], 'gap'))
    sc['thin'] = th
    sc['margins_mm'] = {}
    for kk, g in [('FRONT', FR['foil'])] + [(kk, BK[kk]['foil']) for kk, *_ in PEOPLE]:
        b = g.bounds; sc['margins_mm'][kk] = [round(v / MM, 2) for v in (b[0], b[1], TW - b[2], TH - b[3])]
    sc['back_clear_mm'] = {kk: round(unary_union([BK[kk]['parts']['name'], BK[kk]['parts']['title']]).distance(BK[kk]['parts']['contact']) / MM, 2) for kk, *_ in PEOPLE}
    sc['tracks_back'] = BK['DON-THOMAS']['tracks']
    sc['layout_overlay'] = overlay_check(FR, BK['DON-THOMAS'])
    sc['notes'] = NOTES
    json.dump(sc, open(os.path.join(O, '_selfcheck.json'), 'w'), indent=1, default=str); return sc


def overlay_check(FR, DON):
    """approved layout (gold pixels) vs our plates at layout resolution; IoU and pixels off by > 2 px, per side"""
    a = np.asarray(Image.open(os.path.join(D, 'in', 'layout.jpg')).convert('RGB')).astype(int)
    gold = (a[..., 0] - a[..., 2] > 40) & (a[..., 0] > 100)
    rep = {}
    for side, y0, g in (('front', 148, FR['foil']), ('back_don', 1110, DON['foil'])):
        theirs = gold[y0:y0 + 741, 150:1450]
        m = Image.new('L', (1300, 741), 0); dr = ImageDraw.Draw(m)
        for pg in polys(g):
            dr.polygon([(x * SX, y * SY) for x, y in pg.exterior.coords], fill=255)
            for i in pg.interiors: dr.polygon([(x * SX, y * SY) for x, y in i.coords], fill=0)
        ours = np.asarray(m) > 127
        t2 = ndimage.binary_dilation(theirs, iterations=3); o2 = ndimage.binary_dilation(ours, iterations=3)
        rep[side] = dict(iou=round(float((ours & theirs).sum() / max(1, (ours | theirs).sum())), 3),
                         ours_not_theirs=round(float((ours & ~t2).sum() / max(1, ours.sum())), 4),
                         theirs_not_ours=round(float((theirs & ~o2).sum() / max(1, theirs.sum())), 4))
        Image.fromarray(np.dstack([theirs * 255, ours * 255, np.zeros_like(ours, np.uint8)]).astype(np.uint8)).save(os.path.join(D, 'work', f'overlay_{side}.png'))
    return rep


# ------------------------------------------------------------------ proof simulation
NAVY = np.array([29, 42, 68], np.float32)
FT = '/usr/share/fonts/opentype/inter'
def Fnt(sz, wt=400): return ImageFont.truetype(f'{FT}/Inter-{"SemiBold" if wt >= 600 else "Medium" if wt >= 500 else "Regular"}.otf', sz)
def hexrgb(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], np.float32)


def paper(h, w, seed):
    rng = np.random.default_rng(seed); n = rng.normal(0, 1, (h // 3 + 1, w // 3 + 1)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 30) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)), np.float32) - 128
    return NAVY + n[..., None] * np.array([0.05, 0.06, 0.09]) + rng.normal(0, 1.2, (h, w, 1)).astype(np.float32)


def metal(shape, base, t_shift=0.0, k=0.55):
    h, w = shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w) * 0.9 + (yy / h) * 0.6; sheen = 0.5 + 0.5 * np.cos((t - 0.6 + t_shift) * 6.0)
    tt = np.clip(0.45 + k * 0.5 * sheen, 0, 1)[..., None]
    sh = base * 0.66; hi = base + (255 - base) * 0.42
    return np.where(tt < 0.5, sh + (base - sh) * (tt * 2), base + (hi - base) * (tt * 2 - 1))


def card_img(foil_pdf, emboss_pdf=None, dpi=600, seed=3):
    gm = np.array(rast(foil_pdf, dpi)) < 128
    h, w = gm.shape; out = paper(h, w, seed); shade = None
    if emboss_pdf:
        em = np.array(rast(emboss_pdf, dpi)) < 128
        e8 = Image.fromarray((em * 255).astype(np.uint8)); hm = np.array(e8.filter(ImageFilter.GaussianBlur(dpi / 75)), np.float32) / 255
        gy, gx = np.gradient(hm); shade = -(gx + gy) * 240
        sh = np.roll(np.roll(np.array(e8.filter(ImageFilter.GaussianBlur(dpi / 45)), np.float32) / 255, int(dpi / 60), 0), int(dpi / 60), 1)
        out = out * (1 - 0.45 * sh[..., None] * (1 - em[..., None]))
    mf = np.array(Image.fromarray((gm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32)[..., None] / 255
    mt = metal(gm.shape, hexrgb(FOIL['hex']))
    if shade is not None: mt = mt + shade[..., None]
    out = out * (1 - mf) + mt * mf
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def card(sh, im, xy, w, guides=False):
    im = im.resize((w, int(round(w * TH / TW))), Image.LANCZOS)
    s = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40 + im.width, 50 + im.height), fill=(0, 0, 0, 90))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0] - 40, xy[1] - 40), s); sh.paste(im, xy)
    if guides:
        k = w / TW; d = ImageDraw.Draw(sh); m = SAFE * k
        for i in range(0, int(w - 2 * m), 14):
            d.line((xy[0] + m + i, xy[1] + m, xy[0] + m + min(i + 7, w - 2 * m), xy[1] + m), fill=(90, 170, 230), width=1)
            d.line((xy[0] + m + i, xy[1] + im.height - m, xy[0] + m + min(i + 7, w - 2 * m), xy[1] + im.height - m), fill=(90, 170, 230), width=1)
    return im.height


INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
APPROVE = "Please check every name, title and email letter by letter. Reply with any changes and we'll revise. When you're happy, click Approve Proof on your order page, or simply reply \"approved\". Nothing prints until you approve."
TITLE = 'PROOF v1  ·  PP-2026-0788'; SUB = 'Ellis & Thomas  ·  Sapphire Authority  ·  7 names'


def header(sh, W):
    return B.proof_header(sh, 90, 64, W - 90, TITLE, SUB, Fnt(40, 600), Fnt(26), logo_h=50)


def footer(sh, W, H, right_text):
    d = ImageDraw.Draw(sh); d.line((90, H - 110, W - 90, H - 110), fill=LINE, width=2)
    B.proof_footer(sh, 90, H - 84, Fnt(22), mark_h=28)
    d.text((W - 90, H - 70), right_text, font=Fnt(21), fill=MUTE, anchor='rm')


SPEC = [('Paper', '32pt deep navy, dyed all the way through (two navy sheets), navy edges, no ink'),
        ('Size', '3.5 × 2 in, square corners'),
        ('Front', 'Warm gold foil; the E|T monogram and ELLIS & THOMAS raised in exact register with the foil'),
        ('Back', 'Warm gold foil, flat: each person\'s name, title and email + the office details'),
        ('Quantity', '2,250 total: Don Thomas, II and Cameron Ellis 500 each; five names at 250 each')]


def page1(FRimg, DONimg):
    W, H = 2400, 2000; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); header(sh, W)
    d.line((90, 190, W - 90, 190), fill=LINE, width=2)
    cw = 1050
    d.text((90, 222), 'FRONT  ·  same for all 7', font=Fnt(28, 600), fill=INK); d.text((90 + cw, 226), 'gold foil, monogram + firm name raised', font=Fnt(22), fill=MUTE, anchor='ra')
    ch = card(sh, FRimg, (90, 276), cw, guides=True)
    x2 = 90 + cw + 120
    d.text((x2, 222), 'BACK  ·  Don Thomas, II', font=Fnt(28, 600), fill=INK); d.text((x2 + cw, 226), 'gold foil, flat', font=Fnt(22), fill=MUTE, anchor='ra')
    card(sh, DONimg, (x2, 276), cw, guides=True)
    y = 276 + ch + 40
    d.text((90, y), 'Dashed blue line = 3 mm safe area (guide only, not printed). Every name\'s back follows the same layout: see page 2.', font=Fnt(21), fill=MUTE)
    y += 80; d.text((90, y), 'SPECS', font=Fnt(28, 600), fill=INK); y += 52
    for k, v in SPEC:
        d.text((90, y), k, font=Fnt(23, 600), fill=INK); d.text((300, y), v, font=Fnt(23), fill=INK); y += 44
    y += 30; d.text((90, y), 'SMALL CHANGES FROM THE APPROVED LAYOUT', font=Fnt(28, 600), fill=INK); y += 52
    for ln in ['• The smallest lines (ATTORNEYS AT LAW, the job title and the contact lines) are set at 7 pt, slightly larger than the layout,',
               '   so the gold foil prints crisp and every letter stays open. Same fonts, same positions, same look.',
               '• The two thin gold rules are a hair heavier so they print as a clean, solid line.']:
        d.text((90, y), ln, font=Fnt(22), fill=INK); y += 38
    y += 30
    for ln in [APPROVE[:APPROVE.index('Reply')].strip(), APPROVE[APPROVE.index('Reply'):]]:
        d.text((90, y), ln, font=Fnt(24, 500), fill=INK); y += 42
    footer(sh, W, H, 'Screen colours are approximate. Real foil catches the light and changes as you tilt the card.')
    return sh


def page2(BKimgs, FRimg=None):
    W, H = 2400, 2330; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); header(sh, W)
    d.line((90, 190, W - 90, 190), fill=LINE, width=2)
    d.text((90, 220), 'ALL 7 BACKS  ·  please check each name, title and email', font=Fnt(28, 600), fill=INK)
    cw = 690; gx = 60; y0 = 290; rowh = int(cw * TH / TW) + 120
    for i, (k, nm, ttl, em, q) in enumerate(PEOPLE):
        r, c = divmod(i, 3); x = 90 + c * (cw + gx); y = y0 + r * rowh
        d.text((x, y), f'{i + 1}. {nm}', font=Fnt(24, 600), fill=INK); d.text((x + cw, y + 2), f'{q} cards', font=Fnt(21), fill=MUTE, anchor='ra')
        card(sh, BKimgs[k], (x, y + 42), cw)
    yy = y0 + 3 * rowh - 20
    if FRimg is not None:
        x = 90 + 1 * (cw + gx); y = y0 + 2 * rowh
        d.text((x, y), 'Front (same for all 7)', font=Fnt(24, 600), fill=INK); d.text((x + cw, y + 2), 'raised + gold', font=Fnt(21), fill=MUTE, anchor='ra')
        card(sh, FRimg, (x, y + 42), cw)
    d.text((90, yy), 'Every back shares the office lines: [phone removed]  ·  www.ellisandthomas.com  ·  3401 Allen Parkway #200, Houston, TX 77019.', font=Fnt(22), fill=INK)
    d.text((90, yy + 40), 'If anyone has a direct phone line, tell us before you approve and we\'ll add it to their card.', font=Fnt(22), fill=INK)
    footer(sh, W, H, 'Screen colours are approximate. Real foil catches the light and changes as you tilt the card.')
    return sh


def page3(sc):
    W, H = 2400, 2200; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg)
    B.paste_logo(pg, (90, 64), 50)
    d.text((W - 90, 66), 'PRODUCTION KEY  ·  PP-2026-0788  ·  proof v1  ·  files v01', font=Fnt(38, 600), fill=INK, anchor='ra')
    d.text((W - 90, 122), SUB, font=Fnt(26), fill=MUTE, anchor='ra'); d.line((90, 190, W - 90, 190), fill=LINE, width=2)
    th = sc['thin']; em = th['emboss']
    cts = min(v['stroke'][0] for k, v in th.items() if k.startswith('contact_')); ctg = min(v['gap'][0] for k, v in th.items() if k.startswith('contact_'))
    nms = {k[5:]: v['stroke'][0] for k, v in th.items() if k.startswith('name_')}; nmg = min(v['gap'][0] for k, v in th.items() if k.startswith('name_'))
    fst = th['front_firm']['stroke'][0]; fgp = th['front_firm']['gap'][0]; bst = th['back_firm']['stroke'][0]; bgp = th['back_firm']['gap'][0]
    rows = [('Order', 'PP-2026-0788 · Ellis & Thomas, PLLC (Don Thomas, II) · Sapphire Authority Team Set · 7 names · 2,250 cards (2 × 500 + 5 × 250)'),
            ('In-hand', 'TBC (quote said first half of November if the proof is approved this week). Priority: normal.'),
            ('Stock', '32pt deep navy, dyed through, duplex (2 navy plies), navy edges, uncoated. NO INK either side. Square corners, 3.5 × 2 in.'),
            ('Front ×1', f'1 {FOIL["proc"]} ({FOIL["cust"]} {FOIL["code"]}): E|T monogram + rule, ELLIS & THOMAS, short rule, ATTORNEYS AT LAW.'),
            ('', '2 EMBOSS single level, REGISTERED to the 104 foil on the monogram (incl. its rule) + ELLIS & THOMAS (foil + emboss combo die, one pass).'),
            ('', f'Emboss = foil geometry exactly: vector XOR {sc["emboss_xor_vector_pt2"]} pt², emboss outside foil {sc["emboss_outside_foil_px_1200dpi"]} px @1200 dpi. Emboss front ply only (duplex hides it).'),
            ('Backs ×7', f'1 {FOIL["proc"]} flat, no emboss, no show-through. Shared front die; 7 back dies (one per name). Quantities on page 2.'),
            ('Bleed', 'House 1/16 in (page 3.625 × 2.125 in, TrimBox 3.5 × 2). Nothing bleeds; all art ≥ 3 mm inside trim (min ' + f'{min(min(v) for v in sc["margins_mm"].values()):.1f} mm). 0 fonts, 0 images, K100 only.'),
            ('Pay attention', f'Contact lines (Cormorant SemiBold 7 pt, +0.04 pt/side plate compensation): serif hairlines ≈ {cts} mm = 0.10 floor (target 0.15). Gaps ≥ {ctg} mm.'),
            ('', f'Names 13.4 pt (+0.04 pt/side): hairlines {min(nms.values())}-{max(nms.values())} mm; smallest name gap ≈ {nmg} mm (the crotch of the M in Melinda). Fine.'),
            ('', f'ELLIS & THOMAS serif hairlines: front ≈ {fst} mm, back (10.9 pt) ≈ {bst} mm; serif-to-serif gaps front ≈ {fgp} mm, back ≈ {bgp} mm (M-A) vs 0.25 target.'),
            ('', f'Emboss: thinnest raised detail ≈ {em["stroke"][0]} mm (serif hairlines), monogram rule 0.26 mm, vs 0.3 mm target. Serifs will soften: fine. Keep foil pressure light.'),
            ('', 'Rules: monogram rule 0.74 pt (0.26 mm) foil + emboss; the two short rules 0.43 pt (0.15 mm). Smallest type anywhere 7 pt (layout had 3.9-6.8 pt; raised to 7).'),
            ('Files', f'{FILES["FRONT_foil"].replace(P, "")}  ·  {FILES["FRONT_emboss"].replace(P, "")}  ·  {MASTERS["FRONT"].replace(P, "")}'),
            ('', 'BACK-<NAME>_1-HF-CH-104_v01.pdf + BACK-<NAME>_master_v01.svg for DON-THOMAS, CAMERON-ELLIS, MELINDA-BANAMAR,'),
            ('', 'NELLY-SALAMANCA, RUTH-OCAMPO, YANELY-CABELLO, BRIANNA-GONZALEZ  ·  all files start PP-2026-0788_')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=Fnt(25, 600), fill=INK); d.text((360, y), v, font=Fnt(21), fill=INK); y += 50
    y += 20
    ks = [('FRONT_foil', 'FRONT 1 foil HF-CH-104'), ('FRONT_emboss', 'FRONT 2 emboss (reg. to 104)'), ('DON-THOMAS_foil', 'BACK DON-THOMAS foil'), ('BRIANNA-GONZALEZ_foil', 'BACK BRIANNA-GONZALEZ foil')]
    for i, (k, lab) in enumerate(ks):
        im = rast(os.path.join(O, FILES[k]), 220).convert('RGB').resize((520, int(520 * TH / TW)), Image.LANCZOS); x = 90 + i * 560; pg.paste(im, (x, y))
        ImageDraw.Draw(pg).rectangle((x, y, x + im.width, y + im.height), outline=(200, 0, 200), width=2)
        d.text((x, y + im.height + 10), lab, font=Fnt(19), fill=MUTE)
    y += int(520 * TH / TW) + 70
    d.text((90, y), 'Vector source: the approved layout rebuilt (no raster). Fonts: Cormorant Garamond 600/700 + Montserrat 500, outlined. Plates shown at trim (bleed cropped).', font=Fnt(20), fill=MUTE)
    B.proof_footer(pg, 90, H - 84, Fnt(22), mark_h=28)
    return pg


if __name__ == '__main__':
    os.makedirs(os.path.join(D, 'work'), exist_ok=True)
    FR = build_front(); BK = {k: build_back(nm, t, e) for k, nm, t, e, q in PEOPLE}
    build_plates(FR, BK); sc = run_checks(FR, BK)
    FRimg = card_img(os.path.join(O, FILES['FRONT_foil']), os.path.join(O, FILES['FRONT_emboss']), seed=3)
    BKimgs = {k: card_img(os.path.join(O, FILES[f'{k}_foil']), None, dpi=450, seed=7 + i) for i, (k, *_) in enumerate(PEOPLE)}
    p1 = page1(FRimg, BKimgs['DON-THOMAS']); p2 = page2(BKimgs, FRimg); p3 = page3(sc)
    for i, im in enumerate((p1, p2, p3), 1): im.save(os.path.join(O, f'{P}proof_{V}_p{i}.jpg'), quality=92)
    p1.save(os.path.join(O, f'{P}proof_{V}.pdf'), save_all=True, append_images=[p2, p3], resolution=200)
    p1.save(os.path.join(O, f'{P}proof_{V}_customer.pdf'), save_all=True, append_images=[p2], resolution=200)
    print(json.dumps({k: v for k, v in sc.items() if k != 'hygiene'}, indent=1))
    print(json.dumps({k: v for k, v in sc['hygiene'].items() if k in ('FRONT_foil', 'FRONT_emboss', 'DON-THOMAS_foil')}))
    print('hyg all clean:', all(h['fonts'] == 0 and h['images'] == 0 and not h['bad_ops'] and h['text'] == 0 for h in sc['hygiene'].values()))
