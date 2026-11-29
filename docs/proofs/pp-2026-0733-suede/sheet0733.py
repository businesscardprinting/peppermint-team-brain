# PP-2026-0733 proof sheet (customer p1) + Production Key (internal p2). Built from the plates in out/ (build0733.py). Version from env V.
# v03: labels/change list follow Christa's name from build0733.PEOPLE (v03 = one line "Christa Swanson"; v02 = 2-line full name).
import os, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); FT = '/home/claude/fonts'
import build0733 as B
P = B.P; V = B.V; N = V.lstrip('v').lstrip('0') or '1'; DPI = 600
CN = ' '.join(B.PEOPLE[1]['name']); CN_LINES = len(B.PEOPLE[1]['name'])

def rast(pdf, dpi=DPI, gray=False):
    d = pymupdf.open(pdf); pix = d[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY if gray else pymupdf.csRGB)
    return Image.frombytes('L' if gray else 'RGB', (pix.width, pix.height), pix.samples)
def trim(im, dpi=DPI):
    b = int(round(B.BL*dpi/72)); return im.crop((b, b, im.width-b, im.height-b))
def logo(h):
    d = pymupdf.open(os.path.join(D, 'brand', 'logo_dark.svg')); r = d[0].rect; z = h/r.height
    pix = d[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True); return Image.frombytes('RGBA', (pix.width, pix.height), pix.samples)
def F(sz, wt=400):
    return ImageFont.truetype(f'{FT}/Montserrat-{500 if wt >= 500 else 400}.ttf', sz)

def gloss_front():
    base = trim(rast(os.path.join(O, '_prev_front.pdf'))).convert('RGB')
    m = trim(rast(os.path.join(O, f'{P}FRONT_2-RAISED-SPOT-UV_{V}.pdf'), gray=True)); m = np.array(m) < 128
    a = np.array(base).astype(np.float32); h, w = m.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    sheen = 0.5 + 0.5*np.cos(((xx/w)*1.1 + (yy/h)*0.9 - 0.95)*3.2)
    mf = np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
    gl = a*0.80 + np.array([30, 60, 54], np.float32)*sheen[..., None]*0.55
    edge = np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)/255
    out = a*(1-mf[..., None]) + gl*mf[..., None] + edge[..., None]*np.array([40, 70, 62], np.float32)*0.6
    g = np.random.default_rng(3).normal(0, 1.3, (h, w)).astype(np.float32)[..., None]*(1-mf[..., None])
    return Image.fromarray((out + g).clip(0, 255).astype(np.uint8)), m

def back_img(key):
    im = trim(rast(os.path.join(O, f'_prev_back_{key}.pdf'))).convert('RGB'); a = np.array(im).astype(np.float32)
    g = np.random.default_rng(5).normal(0, 1.3, a.shape[:2]).astype(np.float32)[..., None]
    return Image.fromarray((a + g).clip(0, 255).astype(np.uint8))

def card(sh, im, xy, w):
    im = im.resize((w, int(round(w*B.TH/B.TW))), Image.LANCZOS)
    s = Image.new('RGBA', (im.width+80, im.height+80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40+im.width, 50+im.height), fill=(0, 0, 0, 90))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0]-40, xy[1]-40), s); sh.paste(im, xy); return im.height

if V == 'v02':
    CHANGES = [('Name', 'Christa Palecki Swanson, stacked on two lines at the same size as Kaitlyn\'s name'),
               ('SS', 'About 11% smaller, top-left kept in place, so the full bottom curve now shows'),
               ('', 'Location line tightened a hair to keep its breathing room from the SS'),
               ('Same', 'Everything else exactly as v1')]
else:
    CHANGES = [('Name', f'Back to one line: {CN}, the same size as Kaitlyn\'s name'),
               ('SS', 'Kept from v2: the smaller SS placement you liked, full bottom curve showing'),
               ('Same', 'Front, Kaitlyn\'s card and everything else exactly as v2')]

INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
def sheet():
    W, H = 2400, 1420; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W-90, 70), f'PROOF v{N}  ·  PP-2026-0733', font=F(40, 600), fill=INK, anchor='ra')
    d.text((W-90, 128), f'Suede Studio  ·  business cards  ·  100 Kaitlyn Judge + 100 {CN}', font=F(26), fill=MUTE, anchor='ra')
    d.line((90, 180, W-90, 180), fill=LINE, width=2)
    fr, uvm = gloss_front(); cw = 690
    cols = [('FRONT  ·  both cards', 'raised gloss on the SS', fr), ('BACK  ·  Kaitlyn Judge', '100 cards', back_img('KAITLYN-JUDGE')), (f'BACK  ·  {CN}', '100' if len(CN) > 18 else '100 cards', back_img('CHRISTA-SWANSON'))]
    for i, (t, sub, im) in enumerate(cols):
        x = 90 + i*(cw+75); d.text((x, 212), t, font=F(28, 600), fill=INK); d.text((x+cw, 216), sub, font=F(22), fill=MUTE, anchor='ra')
        ch = card(sh, im, (x, 266), cw)
    y = 266 + ch + 90
    d.text((90, y), 'RAISED GLOSS MAP  ·  FRONT', font=F(28, 600), fill=INK)
    mp = np.array(trim(rast(os.path.join(O, '_prev_front.pdf'))).convert('RGB')).astype(np.float32)*0.45 + 140
    mp[uvm] = [246, 206, 70]
    mpi = Image.fromarray(mp.clip(0, 255).astype(np.uint8)).resize((560, int(560*B.TH/B.TW)), Image.LANCZOS)
    sh.paste(mpi, (90, y+54)); ImageDraw.Draw(sh).rectangle((90, y+54, 90+mpi.width, y+54+mpi.height), outline=(180, 172, 164), width=2)
    d.text((90, y+54+mpi.height+14), 'Yellow = clear raised gloss. It stops 1/16 in shy of the', font=F(21), fill=MUTE)
    d.text((90, y+54+mpi.height+44), 'trimmed edge, so a raised coat never gets cut.', font=F(21), fill=MUTE)
    x = 760; d.text((x, y), f'WHAT CHANGED IN v{N}', font=F(28, 600), fill=INK); yy = y + 54
    spec = CHANGES + [('Paper', '20pt soft touch (velvety matte laminate), 3.5 × 2 in, square corners'),
            ('Finish', 'Your green #083630 edge to edge, SS in clear raised gloss, front only'),
            ('Quantity', f'100 Kaitlyn Judge  +  100 {CN}')]
    for k, v in spec:
        d.text((x, yy), k, font=F(23, 600), fill=INK); d.text((x+190, yy), v, font=F(23), fill=INK); yy += 46
    d.line((90, H-110, W-90, H-110), fill=LINE, width=2)
    d.text((90, H-158), 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.', font=F(23), fill=INK)
    mk = logo(30).crop((0, 0, 32, 30)); sh.paste(mk, (90, H-84), mk)
    d.text((132, H-69), 'Peppermint  ·  printpeppermint.com', font=F(22), fill=MUTE, anchor='lm')
    d.text((W-90, H-69), 'Screen colours are approximate. Soft touch reads a touch deeper and softer than a backlit screen.', font=F(22), fill=MUTE, anchor='rm')
    sh.save(os.path.join(O, P + f'proof_{V}_p1.jpg'), quality=92); return sh

def key_page():
    W, H = 2400, 1900; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg); lg = logo(52); pg.paste(lg, (90, 66), lg)
    d.text((W-90, 70), f'PRODUCTION KEY  ·  PP-2026-0733  ·  proof v{N}  ·  files {V}', font=F(38, 600), fill=INK, anchor='ra'); d.line((90, 180, W-90, 180), fill=LINE, width=2)
    g, w_, s = (B.COL[k][0] for k in ('green', 'wordmark', 'sage'))
    c = lambda t: 'C%d M%d Y%d K%d' % tuple(round(v*100) for v in t)
    nm = 'Christa name on 2 lines 13.5 pt' if CN_LINES > 1 else 'Christa name ONE line 13.5 pt (same as Kaitlyn)'
    rows = [('Order', f'PP-2026-0733 · 2 sets × 100 = 200 cards: KAITLYN-JUDGE 100, CHRISTA-SWANSON ({CN}) 100 · shared front')]
    if V != 'v02':
        rows += [(f'{V} change', f'Christa back name back to ONE line "{CN}" 13.5 pt, v01 name/title positions (customer, after v2).'),
                 ('', f'Front + UV identical to v02: SS scale {B.SS_S} top-left anchored, location line tracking {round(B.LOC_TRACK, 2)} em. Kaitlyn back unchanged.')]
    rows += [('In-hand', 'Customer target was Wed Oct 14 (no longer promised); ship ASAP, fastest turnaround + upgraded shipping'),
            ('Stock', '20pt soft touch laminate both sides, 3.5 × 2 in, square corners, 4/4 CMYK'),
            ('Front', f'FRONT_1-CMYK: flood {c(g)} (brand #083630 tuned for soft touch) · wordmark {c(w_)} · location line {c(s)}'),
            ('', f'FRONT_2-RAISED-SPOT-UV: K100 mask = SS monogram only (scale {B.SS_S} vs 1.19 in v01), clipped 1/16 in inside trim. SS has NO separate ink.'),
            ('Backs', f'BACK_1-CMYK-<NAME>: flood {c(g)} · all type + divider {c(s)} · {nm} · no UV on backs'),
            ('Bleed', '1/16 in all sides (page 3.625 × 2.125 in, TrimBox 3.5 × 2). All type outlined, 0 images, 0 fonts.'),
            ('Pay attention', 'Sage 6 pt caps + 7.8 pt contact knocked out of a 4-colour flood: hold register tight (no fringing).'),
            ('', 'Raised UV must not cross the trim. If the line needs 1/8 in clearance, pull the mask back to 1/8 in.'),
            ('', 'First run = colour reference for the team reorder: record the exact builds (AS-BUILT).'),
            ('Files', f'FRONT_1-CMYK, FRONT_2-RAISED-SPOT-UV, BACK_1-CMYK-KAITLYN-JUDGE, BACK_1-CMYK-CHRISTA-SWANSON ({V} PDF, vendor) + SVG masters')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=F(27, 600), fill=INK); d.text((420, y), v, font=F(23), fill=INK); y += 56
    y += 30
    ims = [('Front CMYK', trim(rast(os.path.join(O, f'{P}FRONT_1-CMYK_{V}.pdf'), 200), 200)),
           ('Front raised UV (K100)', trim(rast(os.path.join(O, f'{P}FRONT_2-RAISED-SPOT-UV_{V}.pdf'), 200), 200)),
           ('Back Kaitlyn Judge', trim(rast(os.path.join(O, f'{P}BACK_1-CMYK-KAITLYN-JUDGE_{V}.pdf'), 200), 200)),
           (f'Back {CN}', trim(rast(os.path.join(O, f'{P}BACK_1-CMYK-CHRISTA-SWANSON_{V}.pdf'), 200), 200))]
    for i, (t, im) in enumerate(ims):
        im = im.resize((520, int(520*B.TH/B.TW))); x = 90 + i*560; pg.paste(im, (x, y)); ImageDraw.Draw(pg).rectangle((x, y, x+im.width, y+im.height), outline=(200, 0, 200), width=2)
        d.text((x, y+im.height+10), t, font=F(22), fill=MUTE)
    pg.save(os.path.join(O, P + f'proof_{V}_p2.jpg'), quality=90); return pg

if __name__ == '__main__':
    a = sheet(); b = key_page()
    a.save(os.path.join(O, P + f'proof_{V}.pdf'), save_all=True, append_images=[b], resolution=200)
    a.save(os.path.join(O, P + f'proof_{V}_customer.pdf'), resolution=200); print('ok')
