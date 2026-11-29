"""Peppermint Studio test bench: collector.
Input: out/urls.json = {"<tag>": {"session": "<uuid>", "brief": "...", "urls": ["signed render.final url", ...]}}
Output, per tag:
  out/<tag>/photo-N.jpg   every shipped photo (long side 1400px)
  out/<tag>/flat.jpg      the Flat proof tab (from the driver's screenshot, if any)
  out/<tag>/studio.txt    what the Studio said (concept, spec chips, price)
  out/<tag>-sheet.jpg     one contact sheet for Austin
"""
import json, os, subprocess, re
from PIL import Image, ImageDraw, ImageFont

OUT = "out"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
G = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def crop_viewer(png):
    """Crop the concept viewer out of a full-page screenshot (the dark/photo block)."""
    im = Image.open(png).convert("RGB")
    w, h = im.size
    # the viewer sits in the central column; find the tallest block of non-page-background rows
    bg = im.getpixel((20, h - 5))
    col = im.crop((w // 2 - 5, 0, w // 2 + 5, h)).convert("L")
    rows = [abs(col.getpixel((5, y)) - sum(bg) / 3) > 18 for y in range(h)]
    best, cur, start = (0, 0, 0), 0, 0
    for y, r in enumerate(rows):
        if r:
            if cur == 0:
                start = y
            cur += 1
            if cur > best[0]:
                best = (cur, start, y)
        else:
            cur = 0
    _, y0, y1 = best
    if y1 - y0 < 300:
        return im.crop((240, 600, w - 240, min(h, 1400)))
    return im.crop((240, max(0, y0 - 10), w - 240, min(h, y1 + 10)))


def studio_text(tag):
    p = f"{OUT}/{tag}-text.txt"
    if not os.path.exists(p):
        return ""
    t = open(p).read()
    # keep from the first assistant line to the price block; trim chrome
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t[:6000]


def main():
    data = json.load(open(f"{OUT}/urls.json"))
    for tag, d in data.items():
        os.makedirs(f"{OUT}/{tag}", exist_ok=True)
        files = []
        for i, u in enumerate(d["urls"], 1):
            raw = f"{OUT}/{tag}/raw-{i}.png"
            subprocess.run(["curl", "-sL", "-o", raw, u], check=False)
            try:
                im = Image.open(raw).convert("RGB")
            except Exception:
                continue
            im.thumbnail((1400, 1400))
            fn = f"{OUT}/{tag}/photo-{i}.jpg"
            im.save(fn, quality=88)
            files.append(fn)
            os.remove(raw)
        flat = f"{OUT}/{tag}-page-flat.png"
        if os.path.exists(flat):
            crop_viewer(flat).save(f"{OUT}/{tag}/flat.jpg", quality=88)
            files.append(f"{OUT}/{tag}/flat.jpg")
        open(f"{OUT}/{tag}/studio.txt", "w").write(
            f"SESSION {d['session']}\nBRIEF: {d['brief']}\n\n--- WHAT THE STUDIO SHOWED ---\n{studio_text(tag)}")
        # contact sheet
        H = 560
        ims = []
        for f in files:
            im = Image.open(f)
            r = H / im.height
            ims.append((os.path.basename(f), im.resize((int(im.width * r), H))))
        if not ims:
            continue
        per = 4
        rows = [ims[i:i + per] for i in range(0, len(ims), per)]
        W = max(sum(i.width for _, i in r) + 20 * (len(r) + 1) for r in rows)
        c = Image.new("RGB", (W, 70 + len(rows) * (H + 50)), (20, 19, 17))
        d2 = ImageDraw.Draw(c)
        d2.text((20, 18), f"{tag}: {d['brief'][:110]}", fill=(240, 235, 225), font=ImageFont.truetype(F, 24))
        y = 70
        for r in rows:
            x = 20
            for name, im in r:
                c.paste(im, (x, y))
                d2.text((x, y + H + 8), name, fill=(170, 165, 155), font=ImageFont.truetype(G, 20))
                x += im.width + 20
            y += H + 50
        c.save(f"{OUT}/{tag}-sheet.jpg", quality=85)
        print(tag, len(files), "files")


if __name__ == "__main__":
    main()
