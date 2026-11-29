#!/usr/bin/env python3
"""
Print Peppermint — colour separation: flat-colour raster -> one vector layer per ink.

  python3 pp_separate.py art.webp --width-mm 60 -o outdir/ [--max-colors 8]

Outputs:
  outdir/color.svg          layered full-colour master (flat fills, no overlaps hidden)
  outdir/mask_<hex>.svg     one black mask per colour (spot ink / foil / plate file)
  outdir/one_color.svg      union of all ink (for foil, emboss, blind deboss versions)
  outdir/palette.json       the inks found, with coverage
Antialias fringes are absorbed: every pixel is assigned to its nearest real ink.
"""
import argparse, json
from pathlib import Path
import numpy as np, cv2
import pp_trace

def lab(bgr):  # bgr uint8 Nx3 -> Lab float
    return cv2.cvtColor(bgr.reshape(-1, 1, 3).astype(np.uint8), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)

def find_inks(img, max_colors=8, white_L=235, min_share=0.004, merge_de=14):
    px = img.reshape(-1, 3)
    L = lab(px)
    # core pixels only: far from edges (low local gradient) and not paper white
    g = cv2.Laplacian(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.CV_32F, ksize=3)
    core = (np.abs(g).reshape(-1) < 6) & (L[:, 0] * 100 / 255 < white_L * 100 / 255)
    core &= ~((px.min(1) > white_L))
    sample = L[core]
    if len(sample) > 200000: sample = sample[np.random.default_rng(0).choice(len(sample), 200000, replace=False)]
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.5)
    _, labels, centers = cv2.kmeans(sample, max_colors, None, crit, 4, cv2.KMEANS_PP_CENTERS)
    shares = np.bincount(labels.ravel(), minlength=max_colors) / len(labels)
    inks = [c for c, s in sorted(zip(centers, shares), key=lambda t: -t[1]) if s >= min_share]
    merged = []
    for c in inks:
        if all(np.linalg.norm(c - m) > merge_de for m in merged): merged.append(c)
    return np.array(merged)

def lab_to_hex(c):
    bgr = cv2.cvtColor(np.array(c, np.float32).reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_LAB2BGR)[0, 0]
    return "#%02x%02x%02x" % (bgr[2], bgr[1], bgr[0])

def separate(path, outdir, width_mm=None, max_colors=8, upscale=1.0):
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if upscale != 1: img = cv2.resize(img, None, fx=upscale, fy=upscale, interpolation=cv2.INTER_CUBIC)
    inks = find_inks(img, max_colors)
    paper = np.array([[255, 128, 128]], np.float32)
    allc = np.vstack([paper, inks])
    L = lab(img.reshape(-1, 3))
    d = ((L[:, None, :] - allc[None, :, :]) ** 2).sum(-1)
    assign = d.argmin(1).reshape(img.shape[:2])
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    layers, palette = [], []
    union = np.zeros(img.shape[:2], bool)
    for i, c in enumerate(inks, start=1):
        m = assign == i
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
        if m.sum() < 50: continue
        hx = lab_to_hex(c); union |= m
        parts = pp_trace.trace(m, turdsize=6, alphamax=1.0)
        (outdir / f"mask_{hx[1:]}.svg").write_text(pp_trace.to_svg(parts, m.shape))
        layers.append(f'<path fill="{hx}" fill-rule="evenodd" d="{"".join(parts)}"/>')
        entry = dict(hex=hx, coverage=round(float(m.mean()), 4))
        try:
            import pp_color
            entry["pantone"] = [f"{x['name']} (dE{x['dE']}, {x['verdict']})" for x in pp_color.nearest(hx, "pantone", 2)]
            entry["chenhui_foil"] = [f"{x['name']} (dE{x['dE']}, {x['verdict']})" for x in pp_color.nearest(hx, "foil", 2)]
        except Exception as e:
            entry["match_error"] = str(e)
        palette.append(entry)
    h, w = img.shape[:2]
    (outdir / "color.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">\n' + "\n".join(layers) + "\n</svg>\n")
    (outdir / "one_color.svg").write_text(pp_trace.to_svg(pp_trace.trace(union, 6), union.shape))
    json.dump(palette, open(outdir / "palette.json", "w"), indent=1)
    return palette

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("img"); ap.add_argument("-o", required=True)
    ap.add_argument("--width-mm", type=float); ap.add_argument("--max-colors", type=int, default=8)
    ap.add_argument("--upscale", type=float, default=1.0)
    a = ap.parse_args()
    print(json.dumps(separate(a.img, a.o, a.width_mm, a.max_colors, a.upscale), indent=1))
