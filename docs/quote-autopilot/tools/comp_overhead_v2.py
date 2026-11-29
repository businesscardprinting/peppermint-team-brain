# Overhead local composite on an empty AI stone plate (no customer data leaves us).
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from pp_brand import paste_logo, FOOTER

def load_plate(p, W, H, crop=None):
    im = Image.open(p).convert('RGB')
    if crop: im = im.crop(crop)
    a = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    r = np.random.default_rng(7)
    n = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8)
    return np.clip(a * (1 + 0.035 * n[..., None]), 0, 1)

def rounded_alpha(w, h, rad):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], rad, fill=255)
    return np.array(m).astype(np.float32) / 255

def paper(rgb, amp=0.02, seed=3, blur=1.0):
    h, w = rgb.shape[:2]; r = np.random.default_rng(seed)
    n = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), blur)
    n2 = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 5)
    return np.clip(rgb * (1 + amp * (0.7 * n + 0.6 * n2))[..., None], 0, 1)

def relief(mask, depth, sigma=2.5):
    """+depth raised, -depth pressed in. Light from upper left (art space)."""
    bl = cv2.GaussianBlur(mask, (0, 0), sigma); gy, gx = np.gradient(bl)
    return np.clip((gx + gy) * depth, -0.6, 0.6)

def foil(rgb, mask, base, hi, sweep=0.0, grain=0.04, seed=5):
    """Replace masked area with metallic foil: base colour -> highlight streak."""
    h, w = mask.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w * 0.8 + yy / h * 0.6 + sweep)
    s = 0.5 + 0.5 * np.cos(t * 2 * np.pi * 1.1)
    col = np.array(base, np.float32)[None, None] / 255 * (1 - s[..., None]) + np.array(hi, np.float32)[None, None] / 255 * s[..., None]
    r = np.random.default_rng(seed)
    n = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 0.7)
    col = np.clip(col * (1 + grain * n[..., None]), 0, 1)
    return rgb * (1 - mask[..., None]) + col * mask[..., None]

def shade(rgb, sh):
    return np.clip(rgb * (1 + sh[..., None]), 0, 1)

def place(scene, rgb, al, cx, cy, ang, scale=1.0, edge=(0.9, 0.9, 0.88), thick=4, seam=None, sheen=0.05, shadow=0.72):
    Hs, Ws = scene.shape[:2]; h, w = al.shape
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, scale); M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    warp = lambda x: cv2.warpAffine(x, M, (Ws, Hs), flags=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR, borderValue=0)
    A = warp(al)
    for off, blur, dark in [((30, 36), 34, shadow), ((6, 8), 6, 0.55)]:
        Ms = M.copy(); Ms[0, 2] += off[0]; Ms[1, 2] += off[1]
        s = cv2.GaussianBlur(cv2.warpAffine(al, Ms, (Ws, Hs)), (0, 0), blur)
        scene = scene * (1 - dark * s[..., None])
    for t in range(thick, 0, -1):
        Me = M.copy(); Me[0, 2] += t * 0.6; Me[1, 2] += t
        e = cv2.warpAffine(al, Me, (Ws, Hs))
        col = np.array(edge, np.float32) * (0.62 + 0.25 * (1 - t / thick))
        if seam is not None and abs(t - thick / 2) < 0.6: col = col * 0.55
        scene = scene * (1 - e[..., None]) + e[..., None] * col
    face = warp(rgb)
    yy, xx = np.mgrid[0:Hs, 0:Ws].astype(np.float32)
    fall = 1.05 - 0.22 * ((xx / Ws) * 0.55 + (yy / Hs) * 0.75)
    streak = np.clip(1 - np.abs((xx / Ws - yy / Hs * 0.8) - 0.05) / 0.28, 0, 1) ** 2
    out = np.clip(face * fall[..., None] + sheen * streak[..., None], 0, 1)
    return scene * (1 - A[..., None]) + out * A[..., None]

def save(scene, out, maxw=1600):
    im = Image.fromarray((np.clip(scene, 0, 1) * 255).astype(np.uint8))
    if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(out, quality=86, optimize=True); return im.size

F = '/usr/share/fonts/opentype/inter/'
def font(sz, w='Regular'): return ImageFont.truetype(F + f'Inter-{w}.otf', sz)

def layer_sheet(out, title, sub, flats, legend, caption, fh0=520, gap=40):
    """flats: list of (label, RGB uint8 PIL image). legend: list of (swatch rgb, name, desc)."""
    W = 2000; pad = 80
    fh = fh0; imgs = []
    tw = sum(im.width / im.height * fh for _, im in flats) + gap * (len(flats) - 1)
    if len(flats) <= 3 and tw > W - 2 * pad: fh = int(fh * (W - 2 * pad) / tw) - 2
    for lab, im in flats:
        r = fh / im.height; imgs.append((lab, im.resize((int(im.width * r), fh), Image.LANCZOS)))
    rows = []; row = []; rw = 0
    for it in imgs:
        if rw + it[1].width + (40 if row else 0) > W - 2 * pad and row: rows.append(row); row = []; rw = 0
        row.append(it); rw += it[1].width + (40 if len(row) > 1 else 0)
    if row: rows.append(row)
    H = 200 + len(rows) * (fh + 90) + len(legend) * 64 + 60 + 40 * len(caption) + 120
    s = Image.new('RGB', (W, H), (246, 244, 240)); d = ImageDraw.Draw(s)
    paste_logo(s, (pad, 60), 46)
    d.text((W - pad, 58), title, font=font(34, 'SemiBold'), fill=(32, 30, 30), anchor='ra')
    d.text((W - pad, 104), sub, font=font(24), fill=(110, 104, 98), anchor='ra')
    y = 190
    for row in rows:
        x = pad + (W - 2 * pad - (sum(i.width for _, i in row) + gap * (len(row) - 1))) // 2
        for lab, im in row:
            sh = Image.new('RGBA', (im.width + 30, im.height + 30), (0, 0, 0, 0))
            s.paste((215, 211, 205), (x + 8, y + 10, x + im.width + 8, y + im.height + 10))
            s.paste(im, (x, y)); d.text((x, y + fh + 16), lab, font=font(24, 'Medium'), fill=(60, 56, 52))
            x += im.width + gap
        y += fh + 90
    d.text((pad, y), 'LAYERS', font=font(22, 'SemiBold'), fill=(110, 104, 98)); y += 44
    for sw, name, desc in legend:
        d.rounded_rectangle([pad, y, pad + 40, y + 40], 6, fill=sw, outline=(180, 175, 170))
        d.text((pad + 60, y + 4), name, font=font(26, 'SemiBold'), fill=(32, 30, 30))
        d.text((pad + 60 + d.textlength(name, font=font(26, 'SemiBold')) + 16, y + 6), desc, font=font(24), fill=(90, 86, 80))
        y += 64
    y += 20
    for line in caption:
        d.text((pad, y), line, font=font(22), fill=(110, 104, 98)); y += 36
    y += 30
    paste_logo(s, (pad, y), 24, 'mark'); d.text((pad + 40, y + 12), FOOTER, font=font(20), fill=(110, 104, 98), anchor='lm')
    s = s.crop((0, 0, W, y + 60))
    s.save(out, quality=88, optimize=True); return s.size
