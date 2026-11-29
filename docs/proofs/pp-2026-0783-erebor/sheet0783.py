# PP-2026-0783 proof v1 sheets: p1 overview (front + 5 backs), p2..p6 one page per name, key page (internal).
# Real Peppermint logo: cropped 1:1 from a published proof header (pp_brand LOGO_DARK render), background keyed out.
import os, sys, json, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); sys.path.insert(0, D)
import build0783 as B
P = B.P; V = B.V; PN = 'v1'; DPI = 600
FT = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
def F(sz, wt=400): return ImageFont.truetype(FT % {400: 'Regular', 500: 'Medium', 600: 'SemiBold'}[wt], sz)
INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
SOFT_BLACK = np.array([30, 30, 32], np.float32); PAPER = np.array([249, 248, 245], np.float32)
LOGO_SRC = os.path.join(D, 'logo_crop.png')   # 540x120 crop of the real logo at 56 px height on BG (245,242,238)

def logo(h=56):
    im = np.array(Image.open(LOGO_SRC).convert('RGB')).astype(np.float32)
    dist = np.abs(im - np.array(BG, np.float32)).max(-1)
    a = np.clip(dist / 60.0, 0, 1)
    ys, xs = np.nonzero(a > 0.05); im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    # un-premultiply against BG so edges stay clean on any background
    col = (im - (1 - a[..., None]) * np.array(BG)) / np.maximum(a[..., None], 1e-3)
    rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    L = Image.fromarray(rgba, 'RGBA'); z = h / L.height
    return L.resize((int(L.width * z), h), Image.LANCZOS)

def mark(h=30):
    L = logo(56); m = L.crop((0, 0, int(L.height * 1.18), L.height)); z = h / m.height
    return m.resize((int(m.width * z), h), Image.LANCZOS)

def rast(pdf, dpi=DPI, gray=True):
    d = pymupdf.open(pdf); pix = d[0].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY if gray else pymupdf.csRGB)
    return Image.frombytes('L' if gray else 'RGB', (pix.width, pix.height), pix.samples)
def trim(im, dpi=DPI):
    b = int(round(B.BL * dpi / 72)); return im.crop((b, b, im.width - b, im.height - b))

def grain(a, seed, s=1.3):
    return a + np.random.default_rng(seed).normal(0, s, a.shape[:2]).astype(np.float32)[..., None]

def front_img():
    m8 = trim(rast(os.path.join(O, f'{P}FRONT_2-RAISED-UV_{V}.pdf')))
    m = (255 - np.array(m8)).astype(np.float32) / 255; h, w = m.shape
    mi = Image.fromarray((m * 255).astype(np.uint8))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w) * 0.85 + (yy / h) * 0.55
    sheen = np.clip(0.5 + 0.5 * np.cos((t - 0.55) * 6.0), 0, 1) ** 2
    hm = np.array(mi.filter(ImageFilter.GaussianBlur(3.0))).astype(np.float32) / 255
    gy, gx = np.gradient(hm); bev = (-(gx + gy)) * 220
    gloss = SOFT_BLACK + 10 + 34 * sheen[..., None] + bev[..., None]
    shadow = np.roll(np.roll(np.array(mi.filter(ImageFilter.GaussianBlur(4))).astype(np.float32) / 255, 3, 0), 3, 1)
    base = np.broadcast_to(SOFT_BLACK, (h, w, 3)) * (1 - 0.35 * shadow[..., None])
    out = base * (1 - m[..., None]) + gloss * m[..., None]
    return Image.fromarray(grain(out, 3).clip(0, 255).astype(np.uint8))

def back_img(nm):
    g = np.array(trim(rast(os.path.join(O, f'{P}BACK_1-CMYK_{nm.replace("_", "-")}_{V}.pdf')))).astype(np.float32)
    k = 1 - g / 255.0                       # ink coverage (K100 -> 1, K65 -> ~0.6)
    inkc = np.array([33, 30, 31], np.float32)
    out = PAPER * (1 - k[..., None]) + inkc * k[..., None]
    im = Image.fromarray(grain(out, 5, 1.0).clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im); e = max(4, im.width // 260)
    d.rectangle((0, 0, im.width - 1, im.height - 1), outline=(24, 24, 26), width=e)   # painted black edges
    return im

def card(sh, im, xy, w):
    im = im.resize((w, int(round(w * B.TH / B.TW))), Image.LANCZOS)
    s = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, 40 + im.width, 50 + im.height), fill=(0, 0, 0, 90))
    s = s.filter(ImageFilter.GaussianBlur(14)); sh.paste(s, (xy[0] - 40, xy[1] - 40), s); sh.paste(im, xy); return im.height

APPROVE = 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.'
SPEC = [('Paper', '32pt two-layer card, soft-touch laminated both sides'),
        ('Size', '3.5 × 2 in, square corners'),
        ('Front', 'Black flood, EREBOR in raised clear gloss (tone on tone)'),
        ('Back', 'White, your black and grey type, no finish'),
        ('Edges', 'Painted solid black, all four'),
        ('Quantity', '5 names × 200 = 1,000'),
        ('Your art', 'Printed exactly as you designed it. We only add the 1/16 in bleed.')]
LABEL = lambda nm: nm.replace('_', ' ')

def header(sh, title, sub):
    d = ImageDraw.Draw(sh); W = sh.width; lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W - 90, 64), title, font=F(40, 600), fill=INK, anchor='ra'); d.text((W - 90, 124), sub, font=F(26), fill=MUTE, anchor='ra')
    d.line((90, 180, W - 90, 180), fill=LINE, width=2); return d

def footer(sh, note):
    d = ImageDraw.Draw(sh); W, H = sh.size
    d.line((90, H - 110, W - 90, H - 110), fill=LINE, width=2)
    d.text((90, H - 160), APPROVE, font=F(22), fill=INK)
    mk = mark(30); sh.paste(mk, (90, H - 84), mk)
    d.text((90 + mk.width + 12, H - 69), 'Peppermint  ·  printpeppermint.com', font=F(22), fill=MUTE, anchor='lm')
    d.text((W - 90, H - 69), note, font=F(21), fill=MUTE, anchor='rm')

NOTE = 'Screen colours are approximate. The raised gloss catches the light as you tilt the card.'

def overview(fr):
    W, H = 2400, 1760; sh = Image.new('RGB', (W, H), BG)
    d = header(sh, f'PROOF {PN}  ·  PP-2026-0783', 'Erebor  ·  business cards  ·  5 names × 200')
    d.text((90, 212), 'FRONT  (all 5 names)', font=F(28, 600), fill=INK); d.text((90 + 900, 216), 'raised clear gloss on black', font=F(21), fill=MUTE, anchor='ra')
    ch = card(sh, fr, (90, 262), 900)
    y = 262 + ch + 70; d.text((90, y), 'SPECS', font=F(28, 600), fill=INK); y += 52
    for k, v in SPEC:
        d.text((90, y), k, font=F(22, 600), fill=INK); d.text((270, y), v, font=F(22), fill=INK); y += 42
    x0, cw, gx, gy = 1110, 560, 70, 64
    for i, nm in enumerate(B.NAMES):
        x = x0 + (i % 2) * (cw + gx); yy = 212 + (i // 2) * (int(cw * B.TH / B.TW) + 52 + gy)
        d.text((x, yy), f'BACK  ·  {LABEL(nm)}', font=F(24, 600), fill=INK)
        card(sh, back_img(nm), (x, yy + 44), cw)
    x = x0 + (cw + gx); yy = 212 + 2 * (int(cw * B.TH / B.TW) + 52 + gy)
    d.text((x, yy + 44), 'One page per name follows', font=F(22, 600), fill=INK)
    d.text((x, yy + 82), 'in the PDF, each shown large.', font=F(22), fill=MUTE)
    d.text((x, yy + 130), 'Edges are painted black', font=F(22, 600), fill=INK)
    d.text((x, yy + 168), '(the thin black rim around', font=F(22), fill=MUTE)
    d.text((x, yy + 202), 'each back in this proof).', font=F(22), fill=MUTE)
    footer(sh, NOTE); return sh

def name_page(fr, nm, n):
    W, H = 2400, 1300; sh = Image.new('RGB', (W, H), BG)
    d = header(sh, f'PROOF {PN}  ·  PP-2026-0783  ·  {n}/5', f'Erebor  ·  {LABEL(nm)}  ·  200 cards')
    cw = 1050
    for i, (t, sub, im) in enumerate([('FRONT', 'raised clear gloss on black', fr), ('BACK', 'black + grey type on white, black edges', back_img(nm))]):
        x = 90 + i * (cw + 120); d.text((x, 212), t, font=F(28, 600), fill=INK); d.text((x + cw, 216), sub, font=F(21), fill=MUTE, anchor='ra')
        card(sh, im, (x, 266), cw)
    footer(sh, NOTE); return sh

def key_page(sc):
    W, H = 2400, 1950; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg); lg = logo(52); pg.paste(lg, (90, 66), lg)
    d.text((W - 90, 70), f'PRODUCTION KEY  ·  PP-2026-0783  ·  proof {PN}  ·  files {V}', font=F(38, 600), fill=INK, anchor='ra'); d.line((90, 180, W - 90, 180), fill=LINE, width=2)
    rows = [('Order', 'PP-2026-0783 · 1-Week Rush · 32pt Soft Touch, Raised Gloss Mark, Black Edges · 5 names × 200 = 1,000 · Erebor'),
            ('In-hand', 'Wed 14 Oct 2026, New York (UPS Next Day Air) · PRIORITY · proofs approved by Thu 8 Oct 12:00 ET'),
            ('Size / stock', '3.5 × 2 in trim, square corners · 32pt two-layer card, soft-touch laminated both sides'),
            ('Front (shared)', 'FRONT_1-CMYK: rich black flood C60 M40 Y40 K100, full bleed (TAC 240%) · same for all 5 names'),
            ('', 'FRONT_2-RAISED-UV: raised clear gloss UV, K100 mask = EREBOR wordmark (customer mask, 1:1), on top, no knockout'),
            ('Backs (×5)', 'BACK_1-CMYK_<name>: white, no flood · mark/name/email K100 (their #1A1104) · title K65 (their #696762) · no finish'),
            ('Edges', 'Painted solid black, all four edges, every card'),
            ('Bleed', 'Customer files were trim-only; front flood extended to house 1/16 in (page 3.625 × 2.125 in). 0 fonts, 0 images, DeviceCMYK only.'),
            ('Pay attention', f'EREBOR sits {sc["front_uv"]["nearest_ink_to_trim_in"]} in (2.8 mm) from left, right and bottom trim: inside 1/8 in safe by design. Cut square and tight.'),
            ('', 'Raised UV letters: thinnest strokes ~2.7 pt (E arms, 0.97 mm). Cap height 19.3 mm. Fine for raised UV.'),
            ('', 'Back type: name ~9.5 pt, title ~7.5 pt (K65), email ~8.5 pt. Single-plate K only: no CMY on small type.'),
            ('', 'Designer files (Lane 1): reproduce exactly. No text, colour or position changes. 5 different backs: keep names sorted, 200 each.'),
            ('Files', f'{P}FRONT_1-CMYK_{V}.pdf, {P}FRONT_2-RAISED-UV_{V}.pdf'),
            ('', f'{P}BACK_1-CMYK_<Ann-Kim | Fernando-Iribarren | Jacob-Hirshman | Naim-Askar | Suzanne-Miller>_{V}.pdf'),
            ('', f'SVG masters (viewing): {P}FRONT_master_{V}.svg, {P}BACK_master_<name>_{V}.svg')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=F(26, 600), fill=INK); d.text((430, y), v, font=F(22), fill=INK); y += 54
    y += 30
    ims = [('Front CMYK', trim(rast(os.path.join(O, f'{P}FRONT_1-CMYK_{V}.pdf'), 150, False), 150)),
           ('Front RAISED-UV (K100 mask)', trim(rast(os.path.join(O, f'{P}FRONT_2-RAISED-UV_{V}.pdf'), 150, False), 150)),
           ('Back CMYK · Ann Kim (1 of 5)', trim(rast(os.path.join(O, f'{P}BACK_1-CMYK_Ann-Kim_{V}.pdf'), 150, False), 150))]
    for i, (t, im) in enumerate(ims):
        im = im.resize((700, int(700 * B.TH / B.TW))); x = 90 + i * 750; pg.paste(im, (x, y)); ImageDraw.Draw(pg).rectangle((x, y, x + im.width, y + im.height), outline=(200, 0, 200), width=2)
        d.text((x, y + im.height + 10), t, font=F(22), fill=MUTE)
    return pg

if __name__ == '__main__':
    sc = json.load(open(os.path.join(O, '_selfcheck.json')))
    fr = front_img()
    p1 = overview(fr); p1.save(os.path.join(O, P + f'proof_{V}_p1.jpg'), quality=92)
    pages = []
    for i, nm in enumerate(B.NAMES, 1):
        pgi = name_page(fr, nm, i); pgi.save(os.path.join(O, P + f'proof_{V}_{nm.replace("_", "-")}.jpg'), quality=90); pages.append(pgi)
    k = key_page(sc); k.save(os.path.join(O, P + f'proof_{V}_key.jpg'), quality=90)
    p1.save(os.path.join(O, P + f'proof_{V}_customer.pdf'), save_all=True, append_images=pages, resolution=200)
    p1.save(os.path.join(O, P + f'proof_{V}.pdf'), save_all=True, append_images=pages + [k], resolution=200)
    print('ok')
