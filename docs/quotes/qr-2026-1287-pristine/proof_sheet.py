"""Digital proof sheets v1 for QR-2026-1287 (rasters only, real Peppermint logo)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from flats import rounded_mask, gold_mask, TW, TH, R
from pp_brand import proof_header, proof_footer

GF = "/usr/share/fonts/truetype/google-fonts/"
fb = lambda s: ImageFont.truetype(GF + "Poppins-Bold.ttf", s)
fm = lambda s: ImageFont.truetype(GF + "Poppins-Medium.ttf", s)
fr = lambda s: ImageFont.truetype(GF + "Poppins-Regular.ttf", s)
INK, MUTE, LINE = (32, 30, 30), (110, 104, 98), (220, 214, 206)
PAPER = (247, 245, 241)
GOLD = (196, 154, 72)
GLOSS = (126, 96, 200)
CW = 1000
CH = int(CW * TH / TW)


def purple_mask(im):
    a = np.asarray(im.convert("HSV")).astype(np.float32)
    h, s, v = a[..., 0] * 360 / 255, a[..., 1] / 255, a[..., 2] / 255
    m = (h >= 240) & (h <= 320) & (s >= 0.22) & (v >= 0.35)
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))


def card_img(path, rounded):
    im = Image.open(path).convert("RGB").resize((CW, CH), Image.LANCZOS)
    mask = rounded_mask(CW, CH, int(R * CW / TW)) if rounded else Image.new("L", (CW, CH), 255)
    return im, mask


def map_img(src_path, kind, rounded):
    full = Image.open(src_path).convert("RGB")
    m = gold_mask(full)
    if kind == "gloss":
        m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(purple_mask(full))))
    m = m.resize((CW, CH), Image.LANCZOS)
    base = Image.new("RGB", (CW, CH), (255, 255, 255))
    ghost = Image.open(src_path).convert("L").resize((CW, CH)).point(lambda p: 200 + p // 5)
    base = Image.merge("RGB", [ghost] * 3)
    col = Image.new("RGB", (CW, CH), GOLD if kind == "foil" else GLOSS)
    base.paste(col, (0, 0), m)
    mask = rounded_mask(CW, CH, int(R * CW / TW)) if rounded else Image.new("L", (CW, CH), 255)
    return base, mask


def drop(sheet, im, mask, x, y):
    sh = Image.new("L", sheet.size, 0)
    sh.paste(mask, (x + 6, y + 12))
    sh = sh.filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.35))
    sheet.paste((60, 50, 40), (0, 0), sh)
    sheet.paste(im, (x, y), mask)


def build(out, title, subtitle, rounded, kind, map_title, map_note, spec_lines):
    W = 2400
    H = 2010
    s = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(s)
    y = proof_header(s, 120, 80, W - 120, title, subtitle, fb(40), fr(26), logo_h=52)
    d.line((120, y, W - 120, y), fill=LINE, width=2)
    y += 50
    xs = (120 + 40, W - 120 - 40 - CW)
    for i, side in enumerate(("front", "back")):
        d.text((xs[i], y), side.upper(), font=fm(26), fill=MUTE)
    y += 50
    for i, side in enumerate(("front", "back")):
        im, m = card_img(f"out/{side}_trim.png", rounded)
        drop(s, im, m, xs[i], y)
    y += CH + 70
    d.text((xs[0], y), map_title, font=fm(26), fill=MUTE)
    y += 50
    sides = ("front", "back") if kind == "foil" else ("front",)
    for i, side in enumerate(sides):
        im, m = map_img(f"out/{side}_trim.png", kind, rounded)
        drop(s, im, m, xs[i], y)
    if kind == "gloss":
        d.multiline_text((xs[1], y + 10), "Back: full colour only\n(no raised gloss on the back)", font=fr(28), fill=MUTE, spacing=10)
    y += CH + 40
    d.text((xs[0], y), map_note, font=fr(24), fill=MUTE)
    y += 70
    d.line((120, y, W - 120, y), fill=LINE, width=2)
    y += 40
    col_x = (160, 1260)
    half = (len(spec_lines) + 1) // 2
    for c, chunk in enumerate((spec_lines[:half], spec_lines[half:])):
        yy = y
        for k, v in chunk:
            d.text((col_x[c], yy), k, font=fm(24), fill=INK)
            d.text((col_x[c] + 260, yy), v, font=fr(24), fill=INK)
            yy += 44
    proof_footer(s, 120, H - 70, fr(22))
    d.text((W - 120, H - 59), "Digital proof · colours on screen are approximate · nothing prints until you approve", font=fr(22), fill=MUTE, anchor="rm")
    s.save(out, quality=90)
    s.resize((1200, H // 2)).save(out.replace(".jpg", "_small.jpg"), quality=85)


if __name__ == "__main__":
    build("out/QR-2026-1287_proof_rounded-gold-foil_v1.jpg",
          "DIGITAL PROOF v1  ·  QR-2026-1287",
          "Pristine Housekeeping  ·  rounded corners  ·  gold foil front & back",
          True, "foil", "WHERE THE GOLD FOIL GOES (shown in gold)",
          "Gold foil: the scrollwork, the gold outlines, HOUSEKEEPING, the fleurs-de-lis, the rules and the icon rings. Lavender, purple and the pearls print in full colour.",
          [("Size", "3.5 × 2 in, rounded corners"), ("Paper", "18pt silk matte"), ("Print", "Full colour both sides"),
           ("Foil", "Warm gold, front and back"), ("Quantity", "500 (smallest run)"), ("Text check", "Phone, email, Facebook, city"),
           ("Turnaround", "~4 business days after approval"), ("Approve", "Reply \"approved\" or tell us what to change")])
    build("out/QR-2026-1287_proof_softtouch-raised-gloss_v1.jpg",
          "DIGITAL PROOF v1  ·  QR-2026-1287",
          "Pristine Housekeeping  ·  square corners  ·  raised gloss on the front",
          False, "gloss", "WHERE THE RAISED GLOSS GOES (shown in violet)",
          "Raised gloss: the P, PRISTINE, the lavender leaves and the gold ornaments on the front. Everything prints in full colour underneath.",
          [("Size", "3.5 × 2 in, square corners"), ("Paper", "20pt soft touch"), ("Print", "Full colour both sides"),
           ("Finish", "Raised gloss, front only"), ("Quantity", "100 (smallest run)"), ("Text check", "Phone, email, Facebook, city"),
           ("Turnaround", "~4 business days after approval"), ("Approve", "Reply \"approved\" or tell us what to change")])
    print("ok")
