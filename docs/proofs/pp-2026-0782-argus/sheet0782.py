# PP-2026-0782 proof sheet (v1 / v2, V from build0782: PP_V env): customer p1 + Production Key p2 (internal). Built from the plates in out/ (build0782.py).
# Layout mimics claude/proofs/pp-2026-0733-suede/sheet0733.py. Real Peppermint logo from brand/logo_dark.svg (pp_brand LOGO_DARK).
import os, sys, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); FT = '/home/claude/fonts'
sys.path.insert(0, D); import build0782 as B
P = B.P; V = B.V; DPI = 600
PN = 'v' + str(int(V[1:]))            # 'v02' -> 'v2' (customer-facing proof number)
SOFT_BLACK = np.array([30, 30, 32], np.float32)   # soft-touch rich black reads as a velvety near-black (front AND back)

def rast(pdf, dpi=DPI, gray=False):
    d = pymupdf.open(pdf); pix = d[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY if gray else pymupdf.csRGB)
    return Image.frombytes('L' if gray else 'RGB', (pix.width, pix.height), pix.samples)
def trim(im, dpi=DPI):
    b = int(round(B.BL * dpi / 72)); return im.crop((b, b, im.width - b, im.height - b))
def logo(h):
    d = pymupdf.open(os.path.join(D, 'brand', 'logo_dark.svg')); r = d[0].rect; z = h / r.height
    pix = d[0].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True); return Image.frombytes('RGBA', (pix.width, pix.height), pix.samples)
def F(sz, wt=400):
    return ImageFont.truetype(f'{FT}/Montserrat-{600 if wt >= 600 else 500 if wt >= 500 else 400}.ttf', sz)

def foil_mask():
    return np.array(trim(rast(os.path.join(O, B.FILES['front_foil']), gray=True))) < 128

def soft(a, seed):
    g = np.random.default_rng(seed).normal(0, 1.4, a.shape[:2]).astype(np.float32)[..., None]
    return a + g

def front_img():
    """Rich-black soft-touch flood + raised silver foil: brushed light-grey metal, diagonal highlight, bevel, soft drop shadow."""
    base = np.array(trim(rast(os.path.join(O, B.FILES['front_cmyk'])))).astype(np.float32)
    base = base * 0.0 + SOFT_BLACK
    m = foil_mask(); h, w = m.shape; mf8 = Image.fromarray((m * 255).astype(np.uint8))
    mf = np.array(mf8.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w) * 0.9 + (yy / h) * 0.6
    sheen = 0.5 + 0.5 * np.cos((t - 0.62) * 7.0)                   # broad diagonal light band
    brush = np.random.default_rng(7).normal(0, 1, (1, w)).astype(np.float32); brush = np.repeat(brush, h, 0)
    brush = np.array(Image.fromarray(((brush * 20) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
    metal = 150 + 85 * sheen + brush * 0.35
    metal = np.stack([metal * 0.985, metal * 0.995, metal * 1.02], -1)
    # bevel: light from top-left -> highlight on top-left edges, shade bottom-right (raised look)
    hm = np.array(mf8.filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32) / 255
    gy, gx = np.gradient(hm); bev = (-(gx + gy)) * 260
    metal = metal + bev[..., None]
    sh = np.array(mf8.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
    sh = np.roll(np.roll(sh, 4, 0), 4, 1)
    out = base * (1 - 0.45 * sh[..., None])
    out = out * (1 - mf[..., None]) + metal * mf[..., None]
    out = soft(out, 3) * 1.0
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), m

def back_img():
    """Back plate rendered, then the black lifted to the SAME soft-touch rich black as the front (v2: flood is C60 M40 Y40 K100 like the front).
    v1 drew the K100-only flood as pure 0,0,0 (a flatter/charcoal-looking black next to the front); a naive RGB render of rich black is also 0,0,0,
    so both are mapped through out = base + g*(255-base)/255 with the front's base colour."""
    g = np.array(trim(rast(os.path.join(O, B.FILES['back_cmyk'])))).astype(np.float32)
    if B.BACK_RICH: a = SOFT_BLACK + g * (255.0 - SOFT_BLACK) / 255.0
    else: a = g
    return Image.fromarray(soft(a, 5).clip(0, 255).astype(np.uint8))

def card(sh, im, xy, w):
    im = im.resize((w, int(round(w * B.TH / B.TW))), Image.LANCZOS)
    s = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40 + im.width, 50 + im.height), fill=(0, 0, 0, 95))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0] - 40, xy[1] - 40), s); sh.paste(im, xy); return im.height

INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
APPROVE = 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.'
SPEC = [('Paper', '20pt soft touch (velvety matte laminate), both sides'),
        ('Size', '3.5 × 2 in, square corners'),
        ('Front', 'Full colour + Raised Scodix Silver Foil (raised silver foil)'),
        ('Back', 'Full colour, your black and grey artwork, no foil'),
        ('Quantity', '100'),
        ('Your art', 'Printed exactly as you designed it. We only set the bleed to our 1/16 in.')]
CHANGES = 'v2: back flood now rich black, same as the front, as you asked'

def sheet():
    W, H = 2400, 1650; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PROOF {PN}  ·  PP-2026-0782', font=F(40, 600), fill=INK, anchor='ra')
    d.text((W - 90, 128), 'Argus Digital  ·  business cards  ·  100', font=F(26), fill=MUTE, anchor='ra')
    d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    fr, m = front_img(); cw = 1050
    for i, (t, sub, im) in enumerate([('FRONT', 'raised silver foil', fr), ('BACK', 'full colour', back_img())]):
        x = 90 + i * (cw + 120); d.text((x, 212), t, font=F(28, 600), fill=INK); d.text((x + cw, 216), sub, font=F(22), fill=MUTE, anchor='ra')
        ch = card(sh, im, (x, 266), cw)
    y = 266 + ch + 80
    d.text((90, y), 'FOIL MAP  ·  FRONT', font=F(28, 600), fill=INK)
    mp = np.array(trim(rast(os.path.join(O, B.FILES['front_cmyk'])))).astype(np.float32) * 0.0 + 120
    mp[m] = [246, 206, 70]
    mpi = Image.fromarray(mp.clip(0, 255).astype(np.uint8)).resize((600, int(600 * B.TH / B.TW)), Image.LANCZOS)
    sh.paste(mpi, (90, y + 54)); ImageDraw.Draw(sh).rectangle((90, y + 54, 90 + mpi.width, y + 54 + mpi.height), outline=(180, 172, 164), width=2)
    d.text((90, y + 54 + mpi.height + 14), 'Yellow = raised silver foil: the A mark,', font=F(21), fill=MUTE)
    d.text((90, y + 54 + mpi.height + 44), 'ARGUS DIGITAL and the tagline line.', font=F(21), fill=MUTE)
    x = 800; d.text((x, y), 'SPECS', font=F(28, 600), fill=INK); yy = y + 54
    for k, v in SPEC:
        d.text((x, yy), k, font=F(23, 600), fill=INK); d.text((x + 190, yy), v, font=F(23), fill=INK); yy += 46
    if B.BACK_RICH:
        d.text((x, yy + 8), 'Changes', font=F(23, 600), fill=INK); d.text((x + 190, yy + 8), CHANGES, font=F(23), fill=INK)
    d.line((90, H - 110, W - 90, H - 110), fill=LINE, width=2)
    d.text((90, H - 158), APPROVE, font=F(23), fill=INK)
    mk = logo(30).crop((0, 0, 32, 30)); sh.paste(mk, (90, H - 84), mk)
    d.text((132, H - 69), 'Peppermint  ·  printpeppermint.com', font=F(22), fill=MUTE, anchor='lm')
    d.text((W - 90, H - 69), 'Screen colours are approximate. Real raised foil catches the light and changes as you tilt the card.', font=F(22), fill=MUTE, anchor='rm')
    sh.save(os.path.join(O, P + f'proof_{V}_p1.jpg'), quality=92); return sh

def key_page(selfcheck):
    W, H = 2400, 1900; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg); lg = logo(52); pg.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PRODUCTION KEY  ·  PP-2026-0782  ·  proof {PN}  ·  files {V}', font=F(38, 600), fill=INK, anchor='ra'); d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    sc = selfcheck
    if B.BACK_RICH:
        back_rows = [('Back', 'BACK_1-CMYK: rich black flood C60 M40 Y40 K100 (matches front, per customer 7 Oct), K20 type/icons/rules, K gradients + 60% K texture on the A mark. No finish.'),
                     ('', 'Only change vs v01: flood K100 -> C60 M40 Y40 K100 (TAC 240%). Everything on top is opaque and knocks the flood out as designed (no overprint).')]
        attn = [('', 'Back: small K20 type/icons (cap ~4 pt, strokes ~0.6 pt) knock out of the 4-colour flood: keep register tight, no CMY fringe.')]
    else:
        back_rows = [('Back', 'BACK_1-CMYK: K-only art: K100 flood, K20 type/icons/rules, K gradients + 60% K texture on the A mark. No finish.')]
        attn = [('', 'Back flood is K100 only; front flood is rich black. Back will read slightly more charcoal (customer design, printed as sent).')]
    rows = [('Order', 'PP-2026-0782 · Raised Foil on Soft Touch Business Cards · 100 · Argus Digital (designer: Rigney Design)'),
            ('In-hand', 'No hard date · normal priority'),
            ('Size / stock', '3.5 × 2 in trim, square corners · 20pt Soft Touch Matte, laminated both sides'),
            ('Front', 'FRONT_1-CMYK: rich black flood C60 M40 Y40 K100, full bleed, uncut (TAC 240%)'),
            ('', 'FRONT_2-RF-SCX-SILVER: Raised Scodix Silver Foil, K100 mask = A mark + ARGUS DIGITAL + tagline (all front art)'),
            ('', f'Foil on top of the flood, NO knockout · coverage {sc["foil_coverage_pct_of_trim"]}% of trim · largest element {sc["foil_largest_component_in"][0]} × {sc["foil_largest_component_in"][1]} in')] + back_rows + [
            ('Bleed', 'Customer 3 mm cut to house 1/16 in (page 3.625 × 2.125 in, TrimBox 3.5 × 2). 0 fonts, 0 images, DeviceCMYK only.'),
            ('Pay attention', 'Tagline "WEB • SOFTWARE • APP DEVELOPMENT" is raised foil at ~6.5 pt (cap 4.6 pt, stroke ~0.6 pt): under D1 10 pt. Keep crisp.'),
            ('', 'Swoosh tail and serif tips of ARGUS DIGITAL taper below 0.5 pt (1.7% of foil area): tips may round off. Normal.')] + attn + [
            ('', 'Designer file (Lane 1): reproduce exactly. No text, colour or position changes.'),
            ('Files', f'{B.FILES["front_cmyk"]}, {B.FILES["front_foil"]}, {B.FILES["back_cmyk"]}'),
            ('', f'SVG masters: {P}FRONT_master_{V}.svg, {P}BACK_master_{V}.svg (viewing)')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=F(27, 600), fill=INK); d.text((420, y), v, font=F(23), fill=INK); y += 56
    y += 30
    ims = [('Front CMYK', trim(rast(os.path.join(O, B.FILES['front_cmyk']), 200), 200)),
           ('Front RF-SCX-SILVER (K100 mask)', trim(rast(os.path.join(O, B.FILES['front_foil']), 200), 200)),
           ('Back CMYK', trim(rast(os.path.join(O, B.FILES['back_cmyk']), 200), 200))]
    for i, (t, im) in enumerate(ims):
        im = im.resize((700, int(700 * B.TH / B.TW))); x = 90 + i * 750; pg.paste(im, (x, y)); ImageDraw.Draw(pg).rectangle((x, y, x + im.width, y + im.height), outline=(200, 0, 200), width=2)
        d.text((x, y + im.height + 10), t, font=F(22), fill=MUTE)
    pg.save(os.path.join(O, P + f'proof_{V}_p2.jpg'), quality=90); return pg

if __name__ == '__main__':
    import json
    sc = json.load(open(os.path.join(O, '_selfcheck.json')))
    a = sheet(); b = key_page(sc)
    a.save(os.path.join(O, P + f'proof_{V}.pdf'), save_all=True, append_images=[b], resolution=200)
    a.save(os.path.join(O, P + f'proof_{V}_customer.pdf'), resolution=200); print('ok')
