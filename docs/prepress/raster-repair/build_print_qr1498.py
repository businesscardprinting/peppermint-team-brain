"""QR-2026-1498 Vatican Realty: print-ready raster files from the NB Pro 4K restoration.
Page 3.75 x 2.25 in (1/8 in bleed), trim 3.5 x 2, 1200 ppi, CMYK (FOGRA39 coated, TAC 300%)."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageCms
import pikepdf
DPI = 1200
PW, PH = int(3.75 * DPI), int(2.25 * DPI)           # 4500 x 2700
BLEED = int(0.125 * DPI)
SAFE = BLEED + int(0.125 * DPI)                       # 300 px from page edge
F = '../fonts/'
rng = np.random.default_rng(7)
FRONT_BG = np.array([19, 19, 21], np.float32)
BACK_BG = np.array([10, 10, 11], np.float32)

def grain_bg(color, amp=3.0):
    base = np.ones((PH, PW, 3), np.float32) * color
    n = cv2.resize(rng.normal(0, 1, (PH // 6, PW // 6)).astype(np.float32), (PW, PH), interpolation=cv2.INTER_CUBIC)
    base += (n * amp + rng.normal(0, 0.6, (PH, PW)).astype(np.float32))[..., None]
    return np.clip(base, 0, 255)

def flatten_bg(art, target, dark_thr=45, k=151):
    """Replace the art's uneven background with the page tone; gold stays untouched."""
    lum = art.mean(2)
    dark = (lum < dark_thr).astype(np.float32)
    num = cv2.GaussianBlur(art * dark[..., None], (k, k), 0)
    den = cv2.GaussianBlur(dark, (k, k), 0)[..., None]
    B = num / np.maximum(den, 1e-3)
    w = np.clip((lum - 25) / 60, 0, 1)[..., None]
    return np.clip(art + (target - B) * (1 - w), 0, 255)

def edge_ramp(h, w, e=80):
    xr = np.minimum(np.arange(w), np.arange(w)[::-1])[None, :]
    yr = np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]
    return np.clip(np.minimum(xr, yr) / e, 0, 1)[..., None]

def paste(page, art, x, y):
    h, w = art.shape[:2]; m = edge_ramp(h, w)
    page[y:y + h, x:x + w] = art * m + page[y:y + h, x:x + w] * (1 - m)

# ---------------- FRONT ----------------
n0 = np.array(Image.open('nb/n0.img').convert('RGB')).astype(np.float32)
cx0, cy0, cx1, cy1 = 600, 520, 5180, 2540           # crest + text block in the restored band
art = n0[cy0:cy1, cx0:cx1]
s = (PW - 2 * SAFE - 120) / art.shape[1]
art = cv2.resize(art, (int(art.shape[1] * s), int(art.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
art = flatten_bg(art, FRONT_BG)
page = grain_bg(FRONT_BG)
x = (PW - art.shape[1]) // 2
y = (PH - art.shape[0]) // 2 - 20
paste(page, art, x, y)
# DRE line under the website: same left edge, size and leading as the contact lines (source px in n0)
src_left, src_web_base, src_lead, src_cap = 3388, 2235, 193, 78
dre_x = x + int((src_left - cx0) * s)
dre_base = y + int((src_web_base - cy0) * s) + int(src_lead * s)
size = int(round(src_cap * s / 0.65))
font = ImageFont.truetype(F + 'eb-garamond-500.ttf', size)
txt = n0[2140:2260, 3380:4800]
gold = txt[txt.mean(2) > 150].reshape(-1, 3)
g_hi = np.percentile(gold, 85, 0); g_lo = np.percentile(gold, 35, 0)
tm = Image.new('L', (PW, PH), 0)
ImageDraw.Draw(tm).text((dre_x, dre_base), 'DRE 01814014', font=font, fill=255, anchor='ls')
tmask = np.array(tm).astype(np.float32)[..., None] / 255
ys = np.arange(PH, dtype=np.float32)[:, None, None]
grad = np.clip((ys - (dre_base - size * 0.7)) / (size * 0.75), 0, 1)
gcol = g_hi * (1 - grad) + g_lo * grad
shadow = cv2.GaussianBlur(np.roll(np.roll(tmask[..., 0], 4, 0), 3, 1), (9, 9), 0)[..., None]
page = page * (1 - shadow * 0.55)
page = page * (1 - tmask) + gcol * tmask
front_rgb = Image.fromarray(np.clip(page, 0, 255).astype(np.uint8))

# ---------------- BACK ----------------
n2 = np.array(Image.open('nb/n2.img').convert('RGB')).astype(np.float32)
ys_, xs_ = np.where(n2.mean(2) > 40)
art2 = n2[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1]
s2 = 0.95 * min((PW - 2 * SAFE) / art2.shape[1], (PH - 2 * SAFE) / art2.shape[0])
art2 = cv2.resize(art2, (int(art2.shape[1] * s2), int(art2.shape[0] * s2)), interpolation=cv2.INTER_LANCZOS4)
art2 = flatten_bg(art2, BACK_BG, dark_thr=30)
page2 = grain_bg(BACK_BG, amp=1.2)
paste(page2, art2, (PW - art2.shape[1]) // 2, (PH - art2.shape[0]) // 2)
back_rgb = Image.fromarray(np.clip(page2, 0, 255).astype(np.uint8))

# ---------------- CMYK export ----------------
srgb = ImageCms.createProfile('sRGB')
fogra = ImageCms.getOpenProfile('/usr/share/texlive/texmf-dist/tex/generic/colorprofiles/FOGRA39L_coated.icc')
xf = ImageCms.buildTransform(srgb, fogra, 'RGB', 'CMYK', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                             flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
for name, im in (('FRONT', front_rgb), ('BACK', back_rgb)):
    im.save(f'out_{name}_RGB_preview.png')
    a = np.array(ImageCms.applyTransform(im, xf)).astype(np.float32)
    cap = 300 * 2.55
    over = a.sum(2) > cap
    if over.any():                                        # TAC 300%: pull CMY, keep K
        room = np.maximum(cap - a[..., 3], 0)
        f = np.where(over, room / np.maximum(a[..., :3].sum(2), 1), 1)[..., None]
        a[..., :3] *= np.minimum(f, 1)
    cm = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'CMYK')
    fn = f'QR-2026-1498_{name}_CMYK-4-4_32PT-GLOSS-LAM_v01'
    cm.save(fn + '.tif', compression='tiff_lzw', dpi=(DPI, DPI), icc_profile=fogra.tobytes())
    cm.save(fn + '.pdf', resolution=DPI)
    pdf = pikepdf.open(fn + '.pdf', allow_overwriting_input=True)
    pg = pdf.pages[0]; W, H = float(pg.MediaBox[2]), float(pg.MediaBox[3]); b = W * 0.125 / 3.75
    pg.TrimBox = pikepdf.Array([b, b, W - b, H - b]); pg.BleedBox = pikepdf.Array([0, 0, W, H])
    pdf.save(fn + '.pdf')
    print(name, 'TAC max %', round(float(np.array(cm).astype(np.float32).sum(2).max() / 2.55)), 'page pt', W, H)
print('front scale', round(s, 3), 'DRE px', size)
