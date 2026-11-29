#!/usr/bin/env python3
"""PP-2026-0784 Drift Away Luxury Lodging (Jodi Cantonis) -- PROOF v3 + PLATES v03. Orders Autopilot run 133 (2026-10-08).
History: v1 (7 Oct) first rebuild; v2 (run 131) her revised back (JODI & STEVE / CANTONIS / OWNERS) as A (as sent) + B (our take, icons dropped).
Why v3: Jodi 19:36 UTC: "Agree ... much less crowded without the icons. And let's get rid of Blue Ridge GA on the back since it's repetitive.
         I'm not married to the DA logo either, but I guess it 'balances' the back."  => B, minus the location line, DA stays.
BACK v03 = v02 BACK-B with 'Blue Ridge, Georgia' removed (it is on the front). Divider trimmed to the new content height (26-109 pt, was 26-116)
           so it ends ~2 pt past the content top and bottom. Everything else identical to v02 B (same code path, same DA trace).
FRONT: unchanged, v1 files reused (FRONT_1-CMYK_v01.pdf + FRONT_2-HF-CH-115-1_v01.pdf).
House Spec v2: foil lines target 0.15 mm / floor 0.1 mm; gaps 0.25 / 0.15 mm; below floor = PAY-ATTENTION only.
Inputs: PP_IN with back_rev.png, proof_v01_p1.jpg; fonts ./fonts (cinzel-600, mulish-400/500, Montserrat-400/500/600 from @fontsource woff);
        logo PP_LOGO (claude/brand/peppermint-logo-dark.svg). pip: shapely uharfbuzz pikepdf reportlab pymupdf scikit-image fonttools scipy; tesseract.
Run: PP_IN=/home/claude/r133/in0784 python3 -I build0784.py
"""
import os, re, json, subprocess
import numpy as np, pikepdf, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
from scipy import ndimage
from skimage import measure
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
FD = os.path.join(D, 'fonts'); IN = os.environ.get('PP_IN', '/home/claude/r133/in0784'); LOGO = os.environ.get('PP_LOGO', '/home/claude/r133/logo_dark.svg')
P = 'PP-2026-0784_'; V = 'v03'; PN = 'v3'
TW, TH, BL = 252.0, 144.0, 4.5; PW, PH = TW + 2 * BL, TH + 2 * BL
PXS = TW / 1659.0; MM = 72 / 25.4; MIN_W = 0.18 * MM; RULE = 0.70
FOIL = dict(code='115-1', name='Copper foil', hex='#BC7C3E'); CODE = FOIL['code']; PROC = f'HF-CH-{CODE}'; CUST = f'{FOIL["name"]} · {CODE}'
RICH = (0.6, 0.4, 0.4, 1.0)
FILES = {'cmyk': f'{P}BACK_1-CMYK_{V}.pdf', 'foil': f'{P}BACK_2-{PROC}_{V}.pdf'}; SVG = f'{P}BACK_master_{V}.svg'

_FC = {}
def _font(name):
    if name not in _FC:
        p = os.path.join(FD, name + '.ttf'); tt = TTFont(p); face = hb.Face(hb.Blob.from_file_path(p))
        _FC[name] = (tt, hb.Font(face), tt.getGlyphSet(), tt['head'].unitsPerEm)
    return _FC[name]

class FlatPen(BasePen):
    def __init__(self, gs): super().__init__(gs); self.cs = []; self.cur = None
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, 17):
            t = i / 16; u = 1 - t
            self.cur.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0], u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, 13):
            t = i / 12; u = 1 - t
            self.cur.append((u*u*p0[0] + 2*u*t*p1[0] + t*t*p2[0], u*u*p0[1] + 2*u*t*p1[1] + t*t*p2[1]))
    def _closePath(self):
        if self.cur and len(self.cur) > 2: self.cs.append(self.cur)
        self.cur = None
    _endPath = _closePath

def shape(fontname, text):
    tt, hf, gs, upm = _font(fontname); buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hf, buf, {'kern': True, 'liga': False}); order = tt.getGlyphOrder()
    return [(order[i.codepoint], p.x_advance) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

def glyph_poly(fontname, gname, size, ox, base):
    tt, hf, gs, upm = _font(fontname); pen = FlatPen(gs); gs[gname].draw(pen); k = size / upm; g = None
    for c in pen.cs:
        pg = Polygon([(ox + x * k, base - y * k) for x, y in c]).buffer(0)
        g = pg if g is None else g.symmetric_difference(pg)
    return g

def text_poly(fontname, text, size, base, x=None, cx=None, width=None, track=None, grow=0.0):
    tt, hf, gs, upm = _font(fontname); gl = shape(fontname, text); k = size / upm
    nat = sum(a for _, a in gl) * k; n = len(gl)
    tr = (width - nat) / (n - 1) if width is not None else (track or 0.0) * size
    tot = nat + tr * (n - 1); x0 = x if x is not None else cx - tot / 2
    pos = x0; geoms = []
    for (g, a) in gl:
        if g not in ('space', 'uni00A0'): geoms.append(glyph_poly(fontname, g, size, pos, base))
        pos += a * k + tr
    geom = unary_union([g for g in geoms if g is not None and not g.is_empty])
    if grow: geom = geom.buffer(grow, join_style=2, mitre_limit=2.5).simplify(0.003)
    return geom, tr / size, x0, geom.bounds[2]

def polys(g):
    if g is None or g.is_empty: return []
    return list(g.geoms) if hasattr(g, 'geoms') else [g]

def trace(png, crop, thr_fn, up=4, blur=1.1, fill_holes_px=0, simplify=0.004):
    im = Image.open(png).convert('RGB').crop(crop); w, h = im.size
    im = im.resize((w * up, h * up), Image.BICUBIC); a = np.asarray(im, np.float32)
    f = thr_fn(a); f = ndimage.gaussian_filter(f, blur * up / 4)
    if fill_holes_px:
        m = f > 0.5; lab, n = ndimage.label(~m)
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        for i, s in enumerate(sizes, 1):
            if s < fill_holes_px * up * up:
                ys, xs = np.nonzero(lab == i)
                if ys.min() > 0 and xs.min() > 0 and ys.max() < f.shape[0] - 1 and xs.max() < f.shape[1] - 1: f[lab == i] = 1.0
    f = np.pad(f, 2); g = None
    for c in measure.find_contours(f, 0.5):
        if len(c) < 8: continue
        pg = Polygon([((crop[0] + (x - 2 + 0.5) / up) * PXS, (crop[1] + (y - 2 + 0.5) / up) * PXS) for y, x in c]).buffer(0)
        if pg.is_empty or pg.area < 0.01: continue
        g = pg if g is None else g.symmetric_difference(pg)
    return g.simplify(simplify) if g is not None else None

def lift_thin(g, W=MIN_W, ppp=48):
    from skimage.morphology import skeletonize
    b = g.bounds; pad = 3.0; x0, y0 = b[0] - pad, b[1] - pad
    w = int((b[2] - b[0] + 2 * pad) * ppp) + 1; h = int((b[3] - b[1] + 2 * pad) * ppp) + 1
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    for pg in polys(g):
        d.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in pg.exterior.coords], fill=255)
        for i in pg.interiors: d.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in i.coords], fill=0)
    m = np.asarray(im) > 127; dt = ndimage.distance_transform_edt(m); sk = skeletonize(m)
    sel = sk & (2 * dt / ppp < W * 0.97)
    add = ndimage.distance_transform_edt(~sel) <= (W / 2 * ppp)
    m2 = ndimage.gaussian_filter((m | add).astype(np.float32), 0.8); out = None
    for c in measure.find_contours(np.pad(m2, 2), 0.5):
        if len(c) < 8: continue
        pg = Polygon([(x0 + (x - 2 + 0.5) / ppp, y0 + (y - 2 + 0.5) / ppp) for y, x in c]).buffer(0)
        if pg.is_empty or pg.area < 0.01: continue
        out = pg if out is None else out.symmetric_difference(pg)
    return out.simplify(0.004)

def da_mark():
    return trace(f'{IN}/back_rev.png', (1065, 262, 1575, 500), lambda a: np.clip((a[..., 0] - 60) / 50, 0, 1), fill_holes_px=60)

def place(g, x, y, w):
    b = g.bounds; s = w / (b[2] - b[0]); g = affinity.scale(g, s, s, origin=(b[0], b[1])); b = g.bounds
    return lift_thin(affinity.translate(g, x - b[0], y - b[1]))

def hline(x0, x1, y, w): return box(x0, y - w / 2, x1, y + w / 2)
def vline(x, y0, y1, w): return box(x - w / 2, y0, x + w / 2, y1)

NAME_F, NAME_GROW = 'cinzel-600', 0.12
TXT_F, TXT_GROW, TXT_SZ = 'mulish-500', 0.05, 7.5
TAG_F, TAG_SZ = 'mulish-500', 7.0
TAGLINE = ['UNWIND.', 'RECONNECT.', 'DRIFT AWAY.']
NOTES = []

def back(contact, div):
    """v02 BACK-B code path; contact = list of lines; div = (y0, y1) of the divider."""
    L = {}; X0 = 20.0; capH = 7.3; size = capH / 0.70
    L['name1'] = text_poly(NAME_F, 'JODI & STEVE', size, 35.4, x=X0, width=92.4, grow=NAME_GROW)[0]
    L['name2'] = text_poly(NAME_F, 'CANTONIS', size, 46.9, x=X0, width=71.5, grow=NAME_GROW)[0]
    L['title'] = text_poly('mulish-400', 'OWNERS', 7.2, 56.7, x=X0 + 0.4, width=36.8, grow=0.05)[0]
    L['rule'] = hline(X0, X0 + 25.4, 63.3, RULE)
    y0, pitch = 81.0, 11.8; ends = []
    for i, txt in enumerate(contact):
        g, _, _, x1 = text_poly(TXT_F, txt, TXT_SZ, y0 + i * pitch, x=X0, track=0.0, grow=TXT_GROW); L[f'txt{i}'] = g; ends.append(x1)
    DX = max(ends) + 18.0
    L['divider'] = vline(DX, div[0], div[1], RULE)
    RX = DX + 14.0; daw = min(72.0, 239.0 - RX)
    L['da'] = place(da_mark(), RX, 43.0, daw)
    t, tr, _, _ = text_poly(TAG_F, 'DRIFT AWAY.', TAG_SZ, 88.5 + 2 * 9.2, x=RX + 2.5 * daw / 73.0, width=55.3 * daw / 73.0, grow=0.03)
    L['tag1'] = text_poly(TAG_F, 'UNWIND.', TAG_SZ, 88.5, x=RX + 2.5 * daw / 73.0, track=tr, grow=0.03)[0]
    L['tag2'] = text_poly(TAG_F, 'RECONNECT.', TAG_SZ, 88.5 + 9.2, x=RX + 2.5 * daw / 73.0, track=tr, grow=0.03)[0]
    L['tag3'] = t
    NOTES.append(f'divider x {DX:.1f} pt, y {div[0]}-{div[1]}; DA {daw:.1f} pt wide; contact ends {max(ends):.1f} pt')
    return L

CONTACT_V2 = ['[phone removed]', 'stay@driftawayluxurylodging.com', 'driftawayluxurylodging.com', 'Blue Ridge, Georgia']
CONTACT_V3 = CONTACT_V2[:3]
TEXTS = ['JODI & STEVE', 'CANTONIS', 'OWNERS'] + CONTACT_V3 + TAGLINE
def U(L): return unary_union([g for g in L.values() if g is not None and not g.is_empty])

from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen.canvas import FILL_EVEN_ODD
def pdf_plate(name, geom=None, flood=None):
    path = os.path.join(O, name); c = canvas.Canvas(path, pagesize=(PW, PH), pageCompression=1, invariant=1)
    c.setTitle(name); c.setAuthor('printpeppermint.com'); c.setCreator('Peppermint plate room'); c.setProducer('Peppermint plate room')
    c.setTrimBox((BL, BL, BL + TW, BL + TH)); c.setBleedBox((0, 0, PW, PH)); c.setCropBox((0, 0, PW, PH))
    if flood: c.setFillColor(CMYKColor(*flood)); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    if geom is not None:
        c.setFillColor(CMYKColor(0, 0, 0, 1)); p = c.beginPath()
        for pg in polys(geom):
            for rc in [pg.exterior] + list(pg.interiors):
                pts = list(rc.coords)[:-1]; p.moveTo(pts[0][0] + BL, PH - (pts[0][1] + BL))
                for x, y in pts[1:]: p.lineTo(x + BL, PH - (y + BL))
                p.close()
        c.drawPath(p, stroke=0, fill=1, fillMode=FILL_EVEN_ODD)
    c.showPage(); c.save()
    pdf = pikepdf.open(path, allow_overwriting_input=True); pg = pdf.pages[0]
    data = pg.Contents.read_bytes() if not isinstance(pg.Contents, pikepdf.Array) else b''.join(x.read_bytes() for x in pg.Contents)
    data = re.sub(rb'BT\s.*?ET\s*', b'', data, flags=re.S); pg.Contents = pdf.make_stream(data)
    if '/Font' in pg.Resources: del pg.Resources['/Font']
    pg.Resources.ProcSet = pikepdf.Array([pikepdf.Name.PDF])
    pdf.docinfo['/Title'] = name; pdf.remove_unreferenced_resources(); pdf.save(path); return path

def svgd(g):
    out = []
    for pg in polys(g):
        for rc in [pg.exterior] + list(pg.interiors):
            pts = list(rc.coords)[:-1]; out.append('M' + ' L'.join(f'{x + BL:.3f},{y + BL:.3f}' for x, y in pts) + 'Z')
    return ' '.join(out)

def svg_master(path, L):
    groups = ''.join(f'<path id="{k}" d="{svgd(g)}" fill-rule="evenodd"/>' for k, g in L.items() if g is not None and not g.is_empty)
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{PW:g}pt" height="{PH:g}pt" viewBox="0 0 {PW:g} {PH:g}">\n'
         f'<!-- {P}BACK master {V} · trim 252 x 144 pt at {BL},{BL} · 1/16 in bleed · rich black C60 M40 Y40 K100 flood + {CUST} ({PROC}) · all type outlined -->\n'
         f'<g id="PRINT-CMYK" inkscape:groupmode="layer" inkscape:label="BACK · 1 · CMYK rich black flood" data-plate="ink"><rect x="0" y="0" width="{PW:g}" height="{PH:g}" fill="#231F20"/></g>\n'
         f'<g id="FOIL-{PROC}" inkscape:groupmode="layer" inkscape:label="BACK · 2 · {PROC} (on top, no knockout)" data-plate="mask" fill="{FOIL["hex"]}">{groups}</g>\n'
         f'<g id="GUIDES" fill="none" stroke-width="0.35"><rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" stroke="#ff00ff"/></g></svg>\n')
    open(path, 'w').write(s)

DPI = 600; SOFT_BLACK = np.array([30, 30, 32], np.float32)
def rast(pdf, dpi=DPI, gray=True):
    pix = pymupdf.open(pdf)[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY if gray else pymupdf.csRGB)
    return Image.frombytes('L' if gray else 'RGB', (pix.width, pix.height), pix.samples)
def trim(im, dpi=DPI):
    b = int(round(BL * dpi / 72)); return im.crop((b, b, im.width - b, im.height - b))
def logo(h):
    d = pymupdf.open(LOGO); r = d[0].rect; z = h / r.height
    pix = d[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True); return Image.frombytes('RGBA', (pix.width, pix.height), pix.samples)
def Fnt(sz, wt=400): return ImageFont.truetype(f'{FD}/Montserrat-{600 if wt >= 600 else 500 if wt >= 500 else 400}.ttf', sz)
def hexrgb(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], np.float32)

def metal_ramp(t, base):
    sh = base * 0.50; hi = base + (255 - base) * 0.62
    t = t[..., None]; lo = np.clip(t * 2, 0, 1); up = np.clip(t * 2 - 1, 0, 1)
    return np.where(t < 0.5, sh + (base - sh) * lo, base + (hi - base) * up)

def card_img(pdfpath):
    m = np.array(trim(rast(pdfpath))) < 128; h, w = m.shape; base = hexrgb(FOIL['hex'])
    out = np.zeros((h, w, 3), np.float32) + SOFT_BLACK
    mf8 = Image.fromarray((m * 255).astype(np.uint8)); mf = np.array(mf8.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w) * 0.9 + (yy / h) * 0.6; sheen = 0.5 + 0.5 * np.cos((t - 0.62 + 0.2) * 7.0)
    brush = np.repeat(np.random.default_rng(7).normal(0, 1, (1, w)).astype(np.float32), h, 0)
    brush = np.array(Image.fromarray(((brush * 20) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
    metal = metal_ramp(np.clip(0.40 + 0.58 * sheen + brush * 0.0025, 0, 1), base)
    hm = np.array(mf8.filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32) / 255
    gy, gx = np.gradient(hm); metal = metal + (-(gx + gy) * 300)[..., None]
    sh = np.roll(np.roll(np.array(mf8.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255, 4, 0), 4, 1)
    out = out * (1 - 0.45 * sh[..., None]); out = out * (1 - mf[..., None]) + metal * mf[..., None]
    out = out + np.random.default_rng(3).normal(0, 1.4, (h, w, 1)).astype(np.float32)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), m

def shadow_paste(sh, im, xy):
    s = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40 + im.width, 50 + im.height), fill=(0, 0, 0, 95))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0] - 40, xy[1] - 40), s); sh.paste(im, xy)
def card(sh, im, xy, w):
    im = im.resize((w, int(round(w * TH / TW))), Image.LANCZOS); shadow_paste(sh, im, xy); return im.height

INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
APPROVE = 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or reply "approved". Nothing prints until you approve.'

def sheet(bk3, m3, bk2):
    W, H = 2400, 1650; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh)
    lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PROOF {PN}  ·  PP-2026-0784', font=Fnt(40, 600), fill=INK, anchor='ra')
    d.text((W - 90, 128), 'Drift Away Luxury Lodging  ·  business cards  ·  250', font=Fnt(26), fill=MUTE, anchor='ra'); d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    v1 = Image.open(f'{IN}/proof_v01_p1.jpg').convert('RGB'); fr = v1.crop((90, 266, 1140, 866)); fmap = v1.crop((90, 1000, 610, 1297)); cw = 1050
    d.text((90, 212), 'FRONT', font=Fnt(28, 600), fill=INK); d.text((90 + cw, 216), 'copper foil on black · unchanged', font=Fnt(22), fill=MUTE, anchor='ra')
    shadow_paste(sh, fr, (90, 266))
    x = 90 + cw + 120; d.text((x, 212), 'BACK', font=Fnt(28, 600), fill=INK); d.text((x + cw, 216), 'copper foil on black · Blue Ridge line removed', font=Fnt(22), fill=MUTE, anchor='ra')
    ch = card(sh, bk3, (x, 266), cw)
    y = 266 + ch + 80
    d.text((90, y), 'FOIL MAP', font=Fnt(28, 600), fill=INK)
    mp = np.zeros((m3.shape[0], m3.shape[1], 3), np.float32) + 120; mp[m3] = [246, 206, 70]
    for j, (nm, t) in enumerate([('FRONT', fmap), ('BACK', Image.fromarray(mp.astype(np.uint8)).resize((520, int(520 * TH / TW)), Image.LANCZOS))]):
        xx = 90 + j * 570; sh.paste(t, (xx, y + 54)); d.rectangle((xx, y + 54, xx + t.width, y + 54 + t.height), outline=(180, 172, 164), width=2)
        d.text((xx, y + 54 + t.height + 10), nm, font=Fnt(21, 600), fill=MUTE)
    d.text((90, y + 54 + 297 + 44), 'Yellow = copper foil: everything printed on the black, on both sides. The black itself is the card.', font=Fnt(21), fill=MUTE)
    x = 1290; d.text((x, y), 'WHAT CHANGED SINCE v2', font=Fnt(28, 600), fill=INK)
    t2 = bk2.resize((300, int(300 * TH / TW)), Image.LANCZOS); t3 = bk3.resize((300, int(300 * TH / TW)), Image.LANCZOS)
    sh.paste(t2, (x, y + 54)); sh.paste(t3, (x + 340, y + 54))
    d.text((x, y + 54 + t2.height + 10), 'v2 (B)', font=Fnt(21), fill=MUTE); d.text((x + 340, y + 54 + t3.height + 10), 'v3', font=Fnt(21, 600), fill=INK)
    yy = y + 54 + t2.height + 64
    for k, t in enumerate(['Back is your pick B: no contact icons.', 'Blue Ridge, Georgia is off the back (it stays on the front).',
                           'Divider trimmed and the layout re-centred top to bottom. Same words, same DA.', 'Paper: 32pt black soft touch, double thick · 3.5 × 2 in · 250']):
        d.text((x, yy + k * 40), t, font=Fnt(23, 500 if k < 3 else 400), fill=INK if k < 3 else MUTE)
    d.line((90, H - 110, W - 90, H - 110), fill=LINE, width=2)
    d.text((90, H - 158), APPROVE, font=Fnt(23), fill=INK)
    lg = logo(26); sh.paste(lg, (90, H - 82), lg)
    d.text((90 + lg.width + 18, H - 69), '·  printpeppermint.com', font=Fnt(22), fill=MUTE, anchor='lm')
    d.text((W - 90, H - 69), 'Screen colors are approximate. Real foil catches the light as you tilt the card.', font=Fnt(22), fill=MUTE, anchor='rm')
    sh.save(os.path.join(O, P + f'proof_{V}_p1.jpg'), quality=92); return sh

def hygiene(path):
    pdf = pikepdf.open(path); pg = pdf.pages[0]; res = pg.Resources; r = {}
    r['fonts'] = len(res.get('/Font') or {}); r['images'] = sum(1 for k, x in (res.get('/XObject') or {}).items() if x.get('/Subtype') == '/Image')
    c = pg.Contents.read_bytes() if not isinstance(pg.Contents, pikepdf.Array) else b''.join(x.read_bytes() for x in pg.Contents)
    r['bad_ops'] = sorted(set(m.decode() for m in re.findall(rb'(?<![A-Za-z/])(rg|RG|g|G|BT|Tj|TJ|sh|Do)(?![A-Za-z])', c)))
    r['trim'] = [float(v) for v in pg.TrimBox]; r['media'] = [float(v) for v in pg.MediaBox]; return r

def _raster(g, ppp, pad=3.0):
    b = g.bounds; x0, y0 = b[0] - pad, b[1] - pad; w = int((b[2] - b[0] + 2 * pad) * ppp) + 1; h = int((b[3] - b[1] + 2 * pad) * ppp) + 1
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    for pg in polys(g):
        d.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in pg.exterior.coords], fill=255)
        for i in pg.interiors: d.polygon([((x - x0) * ppp, (y - y0) * ppp) for x, y in i.coords], fill=0)
    return np.asarray(im) > 127, x0, y0

def stroke_stats(g, ppp=40):
    from skimage.morphology import skeletonize
    m, x0, y0 = _raster(g, ppp); dt = ndimage.distance_transform_edt(m); sk = skeletonize(m)
    nb = ndimage.convolve(sk.astype(int), np.ones((3, 3), int), mode='constant') - 1; ends = sk & (nb <= 1)
    near_end = ndimage.distance_transform_edt(~ends) < 0.6 * ppp; wid = 2 * dt / ppp; sel = sk & ~near_end
    mw = float(np.percentile(wid[sel], 0.05)); return dict(min_w_mm=round(mw / MM, 3))

def gap_check(g, ppp=24, Ts=(0.25, 0.20, 0.15, 0.10)):
    m, x0, y0 = _raster(g, ppp); bg = ~m; dtb = ndimage.distance_transform_edt(bg); passT = None
    for T in Ts:
        r = T * MM * ppp / 2; er = dtb > r; op = ndimage.distance_transform_edt(~er) <= r
        rem = bg & ~op; lab, n = ndimage.label(rem)
        areas = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)) if n else []
        if not [a for a in areas if a > 1.5 * (2 * r) ** 2] and passT is None: passT = T
    return dict(gap_pass_mm=passT)

def ocr(path):
    im = trim(rast(path, 900), 900); p = os.path.join(O, '_ocr.png'); im.save(p)
    txt = subprocess.run(['tesseract', p, '-', '--psm', '11'], capture_output=True, text=True).stdout
    n = lambda s: re.sub(r'\s+', '', s); flat = n(txt)
    return {t: (n(t) in flat) for t in TEXTS}, ('BlueRidge' in flat or 'Georgia' in flat)

if __name__ == '__main__':
    L3 = back(CONTACT_V3, (26.0, 109.0))
    L3 = {k: affinity.translate(g, 0, 4.5) for k, g in L3.items()}   # re-centre vertically: top/bottom margins 30.5 / 30.5 pt (were 26 / 35 after the line came out)
    NOTES.append('v3 block shifted down 4.5 pt so the top and bottom margins match'); g3 = U(L3)
    pdf_plate(FILES['cmyk'], flood=RICH); pdf_plate(FILES['foil'], geom=g3); svg_master(os.path.join(O, SVG), L3)
    L2 = back(CONTACT_V2, (26.0, 116.0)); pdf_plate('_v2B_foil_rebuild.pdf', geom=U(L2))
    bk3, m3 = card_img(os.path.join(O, FILES['foil'])); bk2, _ = card_img(os.path.join(O, '_v2B_foil_rebuild.pdf'))
    p1 = sheet(bk3, m3, bk2); p1.save(os.path.join(O, P + f'proof_{V}.pdf'), resolution=200)
    bk3.resize((1260, 720), Image.LANCZOS).save(os.path.join(O, '_render_v3.png'))
    o, loc = ocr(os.path.join(O, FILES['foil']))
    sc = dict(hygiene={k: hygiene(os.path.join(O, f)) for k, f in FILES.items()}, stroke=stroke_stats(g3), gaps=gap_check(g3),
              cov=round(g3.area / (TW * TH) * 100, 2), margins_pt=[round(v, 1) for v in (g3.bounds[0], g3.bounds[1], TW - g3.bounds[2], TH - g3.bounds[3])],
              ocr=o, location_line_present=loc, notes=NOTES)
    json.dump(sc, open(os.path.join(O, '_selfcheck.json'), 'w'), indent=1, default=str); print(json.dumps(sc, indent=1, default=str))
