"""QR-2026-1596 Calla Notte: plates, as-built flats and 2D proof sheet (v1)."""
import sys, os
import numpy as np, cv2
from scipy import ndimage as nd
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from pp_brand import proof_header, proof_footer

D = sys.argv[1]  # job dir
OUT = os.path.join(D, 'out'); os.makedirs(OUT + '/plates', exist_ok=True)
PX = 600 / 25.4  # px per mm at 600 ppi
NAVY = (16, 42, 67); AQUA = (34, 225, 227); BRONZE = (197, 164, 109); CREAM = (244, 239, 230)
PMS_NAVY = (0, 38, 62)   # PMS 2965 C screen
PMS_AQUA = (45, 204, 211)  # PMS 3115 C screen
PMS_BRONZE = (198, 170, 118)  # PMS 466 C screen

def near(im, rgb, tol=120):
    return np.abs(im.astype(int) - rgb).sum(2) < tol

fr = cv2.imread(D + '/in/img3407.png')[:, :, ::-1]
bk = cv2.imread(D + '/in/back.png')[:, :, ::-1]
H, W = fr.shape[:2]
aq = near(fr, AQUA); mo = near(fr, BRONZE)
win_aq = nd.binary_fill_holes(aq); win_mo = nd.binary_fill_holes(mo)
win = win_aq | win_mo
counters = win_aq & ~aq

# back masks
aqb = near(bk, AQUA); wt = near(bk, CREAM, 90)
lab, n = nd.label(aqb); sizes = nd.sum(aqb, lab, range(1, n + 1)); objs = nd.find_objects(lab)
big = int(np.argmax([(o[0].stop - o[0].start) * (o[1].stop - o[1].start) for o in objs])) + 1
qs = objs[big - 1]
qr_panel = np.zeros_like(aqb); qr_panel[qs] = True
qr_ink = aqb & qr_panel
script_b = aqb & ~qr_panel
print('QR panel px', qs, 'mm', (qs[1].stop - qs[1].start) / PX)

def save_mask(m, name):
    Image.fromarray(np.where(m, 0, 255).astype(np.uint8)).save(f'{OUT}/plates/{name}.png', dpi=(600, 600))
save_mask(win, 'F0_TOPPLY_LASERCUT_window_keep-white')
save_mask(aq, 'F1_UNDERPLY_FOIL_AQUA_letters')
save_mask(mo, 'F2_UNDERPLY_FOIL_BRONZE_moon')
save_mask(script_b, 'B1_FOIL_AQUA_script')
save_mask(qr_ink, 'B2_INK_PMS3115C_QRpanel')
save_mask(~(wt), 'B3_INK_PMS2965C_flood_whiteKO')

# ---------- as-built flats (screen preview, 600 ppi) ----------
def foil_fill(mask, base, hi, lo, angle=25):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = (np.cos(np.radians(angle)) * xx + np.sin(np.radians(angle)) * yy)
    t = (np.sin(t / 260.0) * 0.5 + 0.5)
    t = cv2.GaussianBlur(t, (0, 0), 40)
    col = np.array(lo)[None, None, :] * (1 - t[..., None]) + np.array(hi)[None, None, :] * t[..., None]
    col = 0.35 * col + 0.65 * np.array(base)[None, None, :]
    return col

def soft(m, s=1.2):
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)

img = np.zeros((H, W, 3), np.float32); img[:] = NAVY
# lower ply (seen through windows): navy, a touch darker (recessed)
under = np.zeros((H, W, 3), np.float32); under[:] = np.array(NAVY) * 0.82
af = foil_fill(aq, AQUA, (150, 255, 252), (10, 150, 160))
bf = foil_fill(mo, BRONZE, (240, 214, 160), (120, 92, 50), 60)
a = soft(aq, 0.7)[..., None]; b = soft(mo, 0.7)[..., None]
under = under * (1 - a) + af * a
under = under * (1 - b) + bf * b
# cast shadow of the top ply onto the lower ply inside windows (light from top-left)
top = (~win).astype(np.float32)
sh = np.roll(np.roll(top, int(0.35 * PX), 0), int(0.25 * PX), 1)
sh = cv2.GaussianBlur(sh, (0, 0), 1.6) * win
under = under * (1 - 0.62 * sh[..., None])
w = soft(win, 0.8)[..., None]
img = img * (1 - w) + under * w
front = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
front.save(f'{OUT}/front_asbuilt.png')

bimg = np.zeros((H, W, 3), np.float32); bimg[:] = NAVY
s = soft(script_b)[..., None]; q = soft(qr_ink)[..., None]; t_ = soft(wt, 0.8)[..., None]
bimg = bimg * (1 - s) + foil_fill(script_b, AQUA, (150, 255, 252), (10, 150, 160)) * s
bimg = bimg * (1 - q) + np.array(PMS_AQUA) * q
bimg = bimg * (1 - t_) + np.array((248, 247, 243)) * t_
back = Image.fromarray(np.clip(bimg, 0, 255).astype(np.uint8))
back.save(f'{OUT}/back_asbuilt.png')

# plain flats (exact art, for render warping)
Image.fromarray(fr).save(f'{OUT}/front_flat.png'); Image.fromarray(bk).save(f'{OUT}/back_flat.png')

# ---------- proof sheet ----------
FB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
def f(sz, b=False): return ImageFont.truetype(FB if b else FR, sz)
INK = (32, 30, 30); MUTE = (110, 104, 98); LINE = (225, 220, 214); PAPER = (250, 248, 244); CORAL = (255, 77, 94); AMB = (196, 120, 20)
SW = 3000; P = Image.new('RGB', (SW, 6200), PAPER); d = ImageDraw.Draw(P)
y = proof_header(P, 100, 70, SW - 100, 'DESIGN PROOF v1  ·  QR-2026-1596',
                 'Calla Notte  ·  Don Becker  ·  dual-layer laser-cut card, aqua + bronze foil', f(44, True), f(28))
d.line([100, y - 20, SW - 100, y - 20], fill=LINE, width=2); y += 10
CW = 1350; CH = int(CW * 2 / 3.5)
def card(im, x, yy, label, sub):
    d.text((x, yy), label, font=f(32, True), fill=INK); d.text((x, yy + 44), sub, font=f(24), fill=MUTE)
    c = im.resize((CW, CH), Image.LANCZOS)
    shadow = Image.new('RGBA', (CW + 80, CH + 80), (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    sd.rectangle([40, 48, CW + 40, CH + 48], fill=(0, 0, 0, 70)); shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    P.paste(shadow, (x - 40, yy + 90 - 40), shadow); P.paste(c, (x, yy + 90))
    s_ = int(3.175 * PX * CW / W)
    for xx in range(x + s_, x + CW - s_, 26):
        d.line((xx, yy + 90 + s_, xx + 12, yy + 90 + s_), fill=(120, 180, 240), width=2)
        d.line((xx, yy + 90 + CH - s_, xx + 12, yy + 90 + CH - s_), fill=(120, 180, 240), width=2)
    return yy + 90 + CH
x1 = 100; x2 = SW - 100 - CW
yb = card(front, x1, y, 'FRONT  ·  3.5 × 2 in, square corners', 'Script + moon cut through the top sheet; foil sits on the sheet below')
card(back, x2, y, 'BACK', 'Script in aqua foil · QR panel printed aqua · white type = paper showing through')
y = yb + 30
d.text((x1, y), 'Blue dashes = safe area, 1/8 in inside the trim. Screen colours are a guide; foil and ink are matched on press.', font=f(22), fill=MUTE)
y += 80

# construction cross-section diagram
d.text((100, y), 'How it is built', font=f(34, True), fill=INK); y += 60
cx0 = 100; cw = 1100; ply = 46
labels = [('Top sheet · navy soft touch · laser cut', NAVY), ('Bottom sheet · navy soft touch · foiled', NAVY)]
yy = y + 40
# top ply with a window gap
d.rectangle([cx0, yy, cx0 + 480, yy + ply], fill=NAVY); d.rectangle([cx0 + 640, yy, cx0 + cw, yy + ply], fill=NAVY)
d.rectangle([cx0, yy + ply + 4, cx0 + cw, yy + 2 * ply + 4], fill=tuple(int(c * 0.9) for c in NAVY))
d.rectangle([cx0 + 480, yy + ply - 2, cx0 + 640, yy + ply + 6], fill=AQUA)
for i in (0, 1):
    d.line([cx0 - 6, yy + i * (ply + 4), cx0 - 6, yy + i * (ply + 4) + ply], fill=(0, 140, 150), width=8)
    d.line([cx0 + cw + 6, yy + i * (ply + 4), cx0 + cw + 6, yy + i * (ply + 4) + ply], fill=(0, 140, 150), width=8)
ann = [(cx0 + 560, yy - 14, 'laser-cut window (letters + moon)'), (cx0 + 560, yy + ply + 30, 'aqua / bronze foil on the bottom sheet, seen through the window')]
d.text((cx0 + 560, yy - 22), 'laser-cut window: letters + moon', font=f(22, True), fill=INK, anchor='ms')
d.text((cx0 + cw + 30, yy + ply // 2), 'top sheet', font=f(22), fill=MUTE, anchor='lm')
d.text((cx0 + cw + 30, yy + ply + 4 + ply // 2), 'bottom sheet', font=f(22), fill=MUTE, anchor='lm')
d.text((cx0, yy + 2 * ply + 40), 'Edges: foil on all four sides (your aqua), covers both sheets in one pass.', font=f(22), fill=MUTE)
# notes column
nx = 1550; ny = y
notes = [
 ('Letter centres', 'Cut as open windows, nothing holds them in. The centres of a, o, e, l and the loops of the tt show the navy bottom sheet because we leave those spots unfoiled. No bridges, no ties.'),
 ('Smallest centres', 'The tiny loops at the top of the tt are about 1.2 mm. We hold them open on the foil plate.'),
 ('QR panel', 'Printed in aqua ink (matched to the foil), not foiled. Foil is a mirror and phones misread it at some angles; ink scans every time. It decodes to callanotte.com (checked).'),
 ('White type', 'Knocked out of the navy, so it is the paper itself: crisp at small sizes, nothing to peel. It reads a touch brighter than the cream on your file.'),
]
for k, v in notes:
    d.text((nx, ny), k, font=f(26, True), fill=INK); ny += 38
    words = v.split(); line = ''
    for wd in words:
        t = (line + ' ' + wd).strip()
        if d.textlength(t, font=f(24)) > SW - 100 - nx: d.text((nx, ny), line, font=f(24), fill=INK); ny += 34; line = wd
        else: line = t
    d.text((nx, ny), line, font=f(24), fill=INK); ny += 50
y = max(ny, yy + 2 * ply + 90) + 30
d.line([100, y, SW - 100, y], fill=LINE, width=2); y += 40

# plates row
d.text((100, y), 'Production layers (black = where the cut, foil or ink goes)', font=f(34, True), fill=INK); y += 64
plates = [('F0', 'Top sheet · laser cut', win), ('F1', 'Bottom sheet · aqua foil', aq), ('F2', 'Bottom sheet · bronze foil', mo),
          ('B1', 'Back · aqua foil', script_b), ('B2', 'Back · aqua ink (QR)', qr_ink), ('B3', 'Back · navy ink, white knocked out', ~wt)]
pw = 880; ph = int(pw * 2 / 3.5); gx = (SW - 200 - 3 * pw) // 2
for i, (code, lab_, m) in enumerate(plates):
    px_ = 100 + (i % 3) * (pw + gx); py_ = y + (i // 3) * (ph + 120)
    im = Image.fromarray(np.where(m, 30, 255).astype(np.uint8)).convert('RGB').resize((pw, ph), Image.LANCZOS)
    P.paste(im, (px_, py_ + 44)); d.rectangle([px_ - 1, py_ + 43, px_ + pw, py_ + 44 + ph], outline=(180, 175, 170))
    d.text((px_, py_), f'{code}  ·  {lab_}', font=f(24, True), fill=INK)
y += 2 * (ph + 120) + 10
d.line([100, y, SW - 100, y], fill=LINE, width=2); y += 40

# colour key
d.text((100, y), 'Colour key (curated for your file)', font=f(34, True), fill=INK); y += 64
keys = [(NAVY, PMS_NAVY, 'Navy', 'PANTONE 2965 C, printed solid on both sheets under the soft-touch film. Closest match to your navy (#102A43); the film deepens it slightly, which suits the "after dark" mood.'),
        (AQUA, PMS_AQUA, 'Aqua', 'Metallic aqua foil on the script and the edges. QR panel in PANTONE 3115 C ink, the nearest printable match to your aqua. Your aqua is brighter than any ink, which is why the script is foil.'),
        (BRONZE, PMS_BRONZE, 'Moon', 'Matte dusty bronze foil, matched to PANTONE 466 C. Copper is the warmer alternative if you want it to glow more.')]
for yours, pms, nm, txt in keys:
    d.rounded_rectangle([100, y, 220, y + 120], 12, fill=yours); d.rounded_rectangle([240, y, 360, y + 120], 12, fill=pms)
    d.text((160, y + 136), 'your file', font=f(18), fill=MUTE, anchor='ma'); d.text((300, y + 136), 'press target', font=f(18), fill=MUTE, anchor='ma')
    d.text((400, y + 4), nm, font=f(28, True), fill=INK)
    words = txt.split(); line = ''; ly = y + 46
    for wd in words:
        t = (line + ' ' + wd).strip()
        if d.textlength(t, font=f(24)) > SW - 520: d.text((400, ly), line, font=f(24), fill=INK); ly += 34; line = wd
        else: line = t
    d.text((400, ly), line, font=f(24), fill=INK)
    y += 200
d.line([100, y, SW - 100, y], fill=LINE, width=2); y += 40
specs = [('Size', '3.5 × 2 in landscape, square corners'),
         ('Paper', 'Navy soft touch, two sheets mounted (32pt) or three (48pt); the top sheet carries the cut'),
         ('Front', 'Calla Notte script + moon laser cut through the top sheet; aqua metallic foil and dusty bronze foil on the sheet below'),
         ('Back', 'Script in aqua metallic foil · QR panel PANTONE 3115 C · tagline, phone, email = white paper'),
         ('Edges', 'Aqua metallic foil, all four edges (bronze foil or navy paint also possible)'),
         ('Text check', 'Familiar Songs, After Dark.  ·  [phone removed]  ·  booking@callanotte.com  ·  QR → callanotte.com')]
for k, v in specs:
    d.text((100, y), k, font=f(26, True), fill=INK); d.text((420, y), v, font=f(26), fill=INK); y += 50
y += 20
d.text((100, y), 'This is a design proof for quoting. Final cut and foil files are drawn as clean vectors from your art and come back to you as proof v2 before anything is made.', font=f(22), fill=MUTE); y += 60
proof_footer(P, 100, y, f(20)); y += 60
P = P.crop((0, 0, SW, y))
P.save(f'{OUT}/QR-2026-1596_design-proof_v1.jpg', quality=90)
P.save(f'{OUT}/QR-2026-1596_design-proof_v1.pdf', resolution=200)
print('sheet', P.size)
