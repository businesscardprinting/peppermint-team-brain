"""QR-2026-1287 Pristine Housekeeping: flats at print size + foil / raised-gloss maps.
Trim 3.5x2 in @600 dpi = 2100x1200; bleed 1/8 in -> 2250x1350. Her art (1619x971) is exactly the
bleed ratio (1.667), so it scales straight onto the bleed canvas: her drawn outer border line falls in
the bleed and the card edge takes its place."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

DPI = 600
TW, TH, B = 2100, 1200, 75
BW, BH = TW + 2 * B, TH + 2 * B
R = 75  # 1/8 in corner radius


def bleed_canvas(path):
    im = Image.open(path).convert("RGB")
    return im.resize((BW, BH), Image.LANCZOS)


def trim(im):
    return im.crop((B, B, B + TW, B + TH))


def rounded_mask(w, h, r):
    m = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def gold_mask(im):
    a = np.asarray(im.convert("HSV")).astype(np.float32)
    h, s, v = a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255
    rgb = np.asarray(im).astype(np.float32)
    m = (h >= 22) & (h <= 52) & (s >= 0.30) & (v >= 0.30)
    m |= (h >= 18) & (h <= 52) & (s >= 0.45) & (v >= 0.20)
    mk = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))
    return mk


def tint_overlay(base, mask, color, alpha=0.8):
    ov = Image.new("RGB", base.size, color)
    m = mask.point(lambda p: int(p * alpha))
    out = base.copy()
    out.paste(ov, (0, 0), m)
    return out


if __name__ == "__main__":
    import sys
    for side in ("front", "back"):
        bl = bleed_canvas(f"in/{side}.png")
        bl.save(f"out/{side}_bleed.png")
        t = trim(bl)
        t.save(f"out/{side}_trim.png")
        gm = gold_mask(t)
        gm.save(f"out/{side}_goldmask.png")
        print(side, "gold px %", round(np.asarray(gm).mean() / 2.55, 2))
