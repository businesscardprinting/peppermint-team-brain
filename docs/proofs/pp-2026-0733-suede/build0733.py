# PP-2026-0733 Kaitlyn Judge @ Suede Studio · 2 x 100 cards, 20pt soft touch, CMYK 4/4, raised spot UV on the SS (front only)
# v01: Orders Autopilot run 101 (2026-10-07). v02: run 108 (2026-10-07): Christa's full name (2-line stack at the same 13.5 pt)
#      + SS scaled down (SS_S 1.19 -> SS_S2, anchored top-right) so more of the bottom curve shows. Set V / SS_S via env.
# v03 (2026-10-07, customer reply to v2): keep v02 front exactly (SS 1.06 top-left, loc track 0.08 em), Kaitlyn back unchanged;
#      Christa back goes back to ONE line "Christa Swanson" at 13.5 pt with the v01 single-line name/title positions.
#      Christa's name is picked by V (v02 = 2-line "Christa Palecki / Swanson", v01 + v03 and later = "Christa Swanson");
#      override with env CHRISTA_NAME (use "|" between lines).
# Source of truth = this geometry. SS + suede/studio wordmark = her own vector paths from "Suede Studio Biz Card Select Outlined Type.ai"
# (page 2 = her spot-finish SS layer, page 1 = outlined wordmark). Type = Montserrat / Cormorant Garamond, shaped with HarfBuzz, outlined.
import os, sys, json, math
import numpy as np
import pymupdf, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from reportlab.pdfgen import canvas as rlc
from reportlab.lib.colors import CMYKColor, Color

D = os.path.dirname(os.path.abspath(__file__)); IN = os.path.join(D, 'in'); FT = '/home/claude/fonts'
O = os.path.join(D, 'out'); os.makedirs(O, exist_ok=True)
AI = os.path.join(IN, '1790790068726-6l6fzj.ai')
P = 'PP-2026-0733_'; V = os.environ.get('V', 'v03')
TW, TH = 252.0, 144.0
BL = 4.5
PW, PH = TW + 2*BL, TH + 2*BL
UV_INSET = 4.5

COL = {
    'green':    ((0.88, 0.48, 0.66, 0.50), '#083630'),
    'wordmark': ((0.76, 0.40, 0.60, 0.22), '#3B6B61'),
    'sage':     ((0.38, 0.17, 0.32, 0.00), '#A3B8AC'),
}

def from_mupdf(drawing, M=(1, 0, 0, 1, 0, 0)):
    a, b, c, d, e, f = M
    T = lambda p: (a*p.x + c*p.y + e, b*p.x + d*p.y + f)
    ops = []; cur = None
    for it in drawing['items']:
        k = it[0]
        if k == 're':
            r = it[1]; pts = [T(pymupdf.Point(r.x0, r.y0)), T(pymupdf.Point(r.x1, r.y0)), T(pymupdf.Point(r.x1, r.y1)), T(pymupdf.Point(r.x0, r.y1))]
            ops += [('M',) + pts[0], ('L',) + pts[1], ('L',) + pts[2], ('L',) + pts[3], ('Z',)]; cur = None; continue
        s = T(it[1])
        if cur is None or abs(s[0]-cur[0]) > 1e-3 or abs(s[1]-cur[1]) > 1e-3:
            if ops: ops.append(('Z',))
            ops.append(('M',) + s)
        if k == 'l': e2 = T(it[2]); ops.append(('L',) + e2); cur = e2
        elif k == 'c': c1, c2, e2 = T(it[2]), T(it[3]), T(it[4]); ops.append(('C',) + c1 + c2 + e2); cur = e2
        else: raise ValueError(k)
    if ops: ops.append(('Z',))
    return ops

class OpsPen(BasePen):
    def __init__(self, gs, tf): super().__init__(gs); self.ops = []; self.tf = tf
    def _moveTo(self, p): self.ops.append(('M',) + self.tf(p))
    def _lineTo(self, p): self.ops.append(('L',) + self.tf(p))
    def _curveToOne(self, p1, p2, p3): self.ops.append(('C',) + self.tf(p1) + self.tf(p2) + self.tf(p3))
    def _closePath(self): self.ops.append(('Z',))
    def _endPath(self): self.ops.append(('Z',))

_fonts = {}
def font(name):
    if name not in _fonts:
        path = os.path.join(FT, name + '.ttf'); blob = hb.Blob.from_file_path(path)
        _fonts[name] = (hb.Font(hb.Face(blob)), TTFont(path))
    return _fonts[name]

def text_ops(s, fname, size, x, y, tracking=0.0, measure_only=False):
    hf, tt = font(fname); upem = tt['head'].unitsPerEm; sc = size/upem
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(hf, buf, {'kern': True, 'liga': True})
    gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); ops = []; pen_x = 0.0
    n = len(buf.glyph_infos)
    for i, (inf, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        gx = x + (pen_x + pos.x_offset)*sc; gy = y - pos.y_offset*sc
        if not measure_only:
            pen = OpsPen(gs, lambda p, gx=gx, gy=gy: (gx + p[0]*sc, gy - p[1]*sc)); gs[order[inf.codepoint]].draw(pen); ops += pen.ops
        pen_x += pos.x_advance + (tracking*upem if i < n-1 else 0)
    return ops, pen_x*sc

def bbox(ops):
    xs = []; ys = []
    for o in ops:
        if o[0] == 'Z': continue
        v = o[1:]; xs += v[0::2]; ys += v[1::2]
    return min(xs), min(ys), max(xs), max(ys)

def svg_d(ops, dx=BL, dy=BL):
    out = []
    for o in ops:
        if o[0] == 'Z': out.append('Z'); continue
        v = [f'{(c + (dx if i % 2 == 0 else dy)):.3f}' for i, c in enumerate(o[1:])]
        out.append(o[0] + ' '.join(v))
    return ''.join(out)

def flatten(ops, n=12):
    polys = []; cur = []; p = None
    for o in ops:
        if o[0] == 'M':
            if cur: polys.append(cur)
            cur = [o[1:3]]; p = o[1:3]
        elif o[0] == 'L': cur.append(o[1:3]); p = o[1:3]
        elif o[0] == 'C':
            x0, y0 = p; x1, y1, x2, y2, x3, y3 = o[1:]
            for i in range(1, n+1):
                t = i/n; mt = 1-t
                cur.append((mt**3*x0 + 3*mt*mt*t*x1 + 3*mt*t*t*x2 + t**3*x3, mt**3*y0 + 3*mt*mt*t*y1 + 3*mt*t*t*y2 + t**3*y3))
            p = (x3, y3)
        elif o[0] == 'Z':
            if cur: polys.append(cur); cur = []
    if cur: polys.append(cur)
    return polys

# ---------- artwork ----------
doc = pymupdf.open(AI)
SS_S1, SS_TX1, SS_TY1 = 1.19, -64*72/300, -22*72/300           # v01 fit to her front rendering (IoU 0.92)
_raw = [from_mupdf(dr) for dr in doc[1].get_drawings()]
_rb = bbox([o for sh in _raw for o in sh])                       # SS bbox at file scale
SS_S = float(os.environ.get('SS_S', '1.06'))
ANCHOR = os.environ.get('SS_ANCHOR', 'tl')                       # keep the top-right corner where v01 had it
# v01 placed corner
x1_v1 = SS_S1*_rb[2] + SS_TX1; y0_v1 = SS_S1*_rb[1] + SS_TY1
x0_v1 = SS_S1*_rb[0] + SS_TX1
if SS_S == SS_S1: SS_TX, SS_TY = SS_TX1, SS_TY1
elif ANCHOR == 'tl': SS_TX, SS_TY = x0_v1 - SS_S*_rb[0], y0_v1 - SS_S*_rb[1]
else: SS_TX, SS_TY = x1_v1 - SS_S*_rb[2], y0_v1 - SS_S*_rb[1]
SS_SHAPES = [from_mupdf(dr, (SS_S, 0, 0, SS_S, SS_TX, SS_TY)) for dr in doc[1].get_drawings()]
SS = [o for sh in SS_SHAPES for o in sh]
WM_DX, WM_DY = 19.8 - 17.77, 20.0 - 16.04
WM_SHAPES = [from_mupdf(dr, (1, 0, 0, 1, WM_DX, WM_DY)) for dr in doc[0].get_drawings()[90:102]]
WM = [o for sh in WM_SHAPES for o in sh]

LOC_TXT = 'KETCHUM, ID  ·  BOZEMAN, MT  ·  SINCE 2004'
LOC_SIZE, LOC_BASE, LOC_X = 6.0, 126.5, 19.8

def ss_left_in_band(y0, y1):
    from PIL import Image, ImageDraw
    s = 1200/72; W, H = int(PW*s), int(PH*s)
    im = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(im)
    for poly in flatten(SS):
        if len(poly) > 2: dd.polygon([((x+BL)*s, (y+BL)*s) for x, y in poly], fill=255)
    a = np.array(im)[int((y0+BL)*s):int((y1+BL)*s), :]
    cols = np.nonzero(a.any(0))[0]
    return (cols.min()/s - BL) if len(cols) else None

SS_LEFT_AT_LINE = ss_left_in_band(LOC_BASE - 6, LOC_BASE + 1.5)
LOC_TRACK = float(os.environ.get("LOC_TRACK0", "0.22"))
while True:
    _, w = text_ops(LOC_TXT, 'Montserrat-500', LOC_SIZE, LOC_X, LOC_BASE, LOC_TRACK, measure_only=True)
    if SS_LEFT_AT_LINE is None or LOC_X + w <= SS_LEFT_AT_LINE - 10.0 or LOC_TRACK <= 0.08: break
    LOC_TRACK -= 0.01
if os.environ.get('LOC_TRACK'): LOC_TRACK = float(os.environ['LOC_TRACK'])
LOC, LOC_W = text_ops(LOC_TXT, 'Montserrat-500', LOC_SIZE, LOC_X, LOC_BASE, LOC_TRACK)

# Christa's name by version: v02 = 2-line full name; v01 and v03+ = single line "Christa Swanson" (customer, 7 Oct, after v2)
CHRISTA_NAME = (os.environ['CHRISTA_NAME'].split('|') if os.environ.get('CHRISTA_NAME')
                else (['Christa Palecki', 'Swanson'] if V == 'v02' else ['Christa Swanson']))
PEOPLE = [
    {'key': 'KAITLYN-JUDGE', 'name': ['Kaitlyn Judge'], 'title': 'MARKETING MANAGER', 'phone': '[phone removed] x606', 'email': 'kaitlyn@suedestudio.com', 'web': 'suedestudio.com'},
    {'key': 'CHRISTA-SWANSON', 'name': CHRISTA_NAME, 'title': 'CREATIVE DIRECTOR', 'phone': '[phone removed] x602', 'email': 'christa@suedestudio.com', 'web': 'suedestudio.com'},
]
NAME_SIZE, TITLE_SIZE, CONTACT_SIZE = 13.5, 6.0, 7.8
NAME_LEAD = 14.0
DIV_X, DIV_Y0, DIV_Y1, DIV_W = 120.0, 52.0, 93.0, 0.6
def back_ops(p):
    lines = p['name']
    if len(lines) == 1: bases = [70.8]; tb = 81.6
    else: b1 = 64.1; bases = [b1 + i*NAME_LEAD for i in range(len(lines))]; tb = bases[-1] + 10.8
    n = []
    for s, yb in zip(lines, bases): o, _ = text_ops(s, 'CormorantGaramond-500', NAME_SIZE, 22.3, yb); n += o
    t, tw = text_ops(p['title'], 'Montserrat-500', TITLE_SIZE, 22.6, tb, 0.18)
    c = []
    for s, yb in ((p['phone'], 61.9), (p['email'], 74.9), (p['web'], 87.8)):
        o, _ = text_ops(s, 'Montserrat-400', CONTACT_SIZE, 127.9, yb); c += o
    div = [('M', DIV_X - DIV_W/2, DIV_Y0), ('L', DIV_X + DIV_W/2, DIV_Y0), ('L', DIV_X + DIV_W/2, DIV_Y1), ('L', DIV_X - DIV_W/2, DIV_Y1), ('Z',)]
    return {'name': n, 'title': t, 'contact': c, 'div': div}

def rl_path(cv, ops):
    p = cv.beginPath()
    for o in ops:
        if o[0] == 'M': p.moveTo(o[1]+BL, PH-(o[2]+BL))
        elif o[0] == 'L': p.lineTo(o[1]+BL, PH-(o[2]+BL))
        elif o[0] == 'C': p.curveTo(o[1]+BL, PH-(o[2]+BL), o[3]+BL, PH-(o[4]+BL), o[5]+BL, PH-(o[6]+BL))
        elif o[0] == 'Z': p.close()
    return p
def colour(name, mode):
    if mode == 'cmyk': return CMYKColor(*COL[name][0])
    h = COL[name][1]; return Color(int(h[1:3], 16)/255, int(h[3:5], 16)/255, int(h[5:7], 16)/255)
def new_pdf(path, title):
    cv = rlc.Canvas(path, pagesize=(PW, PH), pageCompression=1)
    cv.setTrimBox((BL, BL, BL+TW, BL+TH)); cv.setBleedBox((0, 0, PW, PH)); cv.setArtBox((BL, BL, BL+TW, BL+TH))
    cv.setAuthor('Peppermint · printpeppermint.com'); cv.setTitle(title); return cv
def fill(cv, ops, col):
    cv.setFillColor(col); cv.drawPath(rl_path(cv, ops), stroke=0, fill=1, fillMode=1)
def flood(cv, col): cv.setFillColor(col); cv.rect(0, 0, PW, PH, stroke=0, fill=1)

def front_pdf(path, mode='cmyk'):
    cv = new_pdf(path, os.path.basename(path)); flood(cv, colour('green', mode))
    [fill(cv, sh, colour('wordmark', mode)) for sh in WM_SHAPES]; fill(cv, LOC, colour('sage', mode))
    cv.showPage(); cv.save()
def uv_clip(cv):
    p = cv.beginPath(); p.rect(BL+UV_INSET, BL+UV_INSET, TW-2*UV_INSET, TH-2*UV_INSET); cv.clipPath(p, stroke=0, fill=0)
def uv_pdf(path):
    cv = new_pdf(path, os.path.basename(path)); cv.saveState(); uv_clip(cv); [fill(cv, sh, CMYKColor(0, 0, 0, 1)) for sh in SS_SHAPES]; cv.restoreState(); cv.showPage(); cv.save()
def back_pdf(path, p, mode='cmyk'):
    cv = new_pdf(path, os.path.basename(path)); flood(cv, colour('green', mode)); b = back_ops(p)
    for k in ('name', 'title', 'contact', 'div'): fill(cv, b[k], colour('sage', mode))
    cv.showPage(); cv.save()

def svg_doc(body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}pt" height="{PH}pt" viewBox="0 0 {PW} {PH}">'
            f'<title>{title}</title>{body}'
            f'<rect x="{BL}" y="{BL}" width="{TW}" height="{TH}" fill="none" stroke="#FF00FF" stroke-width="0.25" data-role="trim (not printed)"/></svg>')
def front_svg():
    g, w, s = COL['green'][1], COL['wordmark'][1], COL['sage'][1]
    wm = ''.join(f'<path d="{svg_d(sh)}" fill="{w}"/>' for sh in WM_SHAPES)
    uv = ''.join(f'<path d="{svg_d(sh)}" fill="#000" fill-opacity="0.35"/>' for sh in SS_SHAPES)
    body = (f'<g id="FRONT_1-CMYK"><rect width="{PW}" height="{PH}" fill="{g}"/>{wm}<path d="{svg_d(LOC)}" fill="{s}"/></g>'
            f'<clipPath id="uvc"><rect x="{BL+UV_INSET}" y="{BL+UV_INSET}" width="{TW-2*UV_INSET}" height="{TH-2*UV_INSET}"/></clipPath>'
            f'<g id="FRONT_2-RAISED-SPOT-UV" clip-path="url(#uvc)">{uv}</g>')
    return svg_doc(body, f'PP-2026-0733 FRONT master {V} (CMYK + raised UV layer)')
def back_svg(p):
    b = back_ops(p); s = COL['sage'][1]
    body = f'<rect width="{PW}" height="{PH}" fill="{COL["green"][1]}"/>' + ''.join(f'<path d="{svg_d(b[k])}" fill="{s}"/>' for k in ('name', 'title', 'contact', 'div'))
    return svg_doc(f'<g id="BACK_1-CMYK-{p["key"]}">{body}</g>', f'PP-2026-0733 BACK {" ".join(p["name"])} {V}')

def build_plates():
    files = []
    f = os.path.join(O, f'{P}FRONT_1-CMYK_{V}.pdf'); front_pdf(f); files.append(f)
    f = os.path.join(O, f'{P}FRONT_2-RAISED-SPOT-UV_{V}.pdf'); uv_pdf(f); files.append(f)
    for p in PEOPLE:
        f = os.path.join(O, f'{P}BACK_1-CMYK-{p["key"]}_{V}.pdf'); back_pdf(f, p); files.append(f)
    open(os.path.join(O, f'{P}FRONT_MASTER_{V}.svg'), 'w').write(front_svg())
    for p in PEOPLE: open(os.path.join(O, f'{P}BACK_{p["key"]}_{V}.svg'), 'w').write(back_svg(p))
    front_pdf(os.path.join(O, '_prev_front.pdf'), 'rgb')
    for p in PEOPLE: back_pdf(os.path.join(O, f'_prev_back_{p["key"]}.pdf'), p, 'rgb')
    return files

def strip_font(path):
    d = pymupdf.open(path); pg = d[0]
    for x in pg.get_contents():
        s = d.xref_stream(x).replace(b'BT /F1 12 Tf 14.4 TL ET', b'')
        d.update_stream(x, s)
    r = d.xref_get_key(pg.xref, 'Resources')
    if r[0] == 'xref': d.xref_set_key(int(r[1].split()[0]), 'Font', 'null')
    else: d.xref_set_key(pg.xref, 'Resources/Font', 'null')
    tmp = path + '.tmp'; d.save(tmp, garbage=4, deflate=True); d.close(); os.replace(tmp, path)

if __name__ == '__main__':
    files = build_plates()
    for f in files: strip_font(f)
    info = {'V': V, 'ss_scale': SS_S, 'loc_track_em': round(LOC_TRACK, 3), 'loc_end_x': round(LOC_X + LOC_W, 2), 'ss_left_at_line': SS_LEFT_AT_LINE and round(SS_LEFT_AT_LINE, 2),
            'ss_bbox': [round(v, 2) for v in bbox(SS)], 'wm_bbox': [round(v, 2) for v in bbox(WM)], 'loc_bbox': [round(v, 2) for v in bbox(LOC)]}
    for p in PEOPLE:
        b = back_ops(p); info[p['key']] = {k: [round(v, 2) for v in bbox(b[k])] for k in b}
    print(json.dumps(info))
    for f in files:
        d = pymupdf.open(f); print(os.path.basename(f), 'fonts=', d[0].get_fonts(), 'trim=', d[0].trimbox)
