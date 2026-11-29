#!/usr/bin/env python3
"""
Print Peppermint — local vectorizer (potrace) for clean black-on-white rasters.

Used when (a) we only hold a raster preview of a Recraft/Nano Banana output, or
(b) as the open-source contender in the vectorizer shoot-out.

  python3 pp_trace.py in.webp -o out.svg [--upscale 2] [--alphamax 1.0] [--corner]

--corner lowers alphamax so geometric marks keep sharp corners.
"""
import argparse
import numpy as np, cv2, potrace

def load_mask(path, upscale=2, invert=False):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.ndim == 3 and im.shape[2] == 4:
        a = im[:, :, 3:4] / 255.0
        rgb = im[:, :, :3] * a + 255 * (1 - a)
        g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_BGR2GRAY)
    elif im.ndim == 3:
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    else:
        g = im
    if upscale and upscale != 1:
        g = cv2.resize(g, None, fx=upscale, fy=upscale, interpolation=cv2.INTER_CUBIC)
        g = cv2.GaussianBlur(g, (3, 3), 0)
    _, bw = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    ink = bw < 128
    if invert: ink = ~ink
    return ink, g.shape

def symmetrize(ink, mode="auto", threshold=0.95):
    """Detect near-symmetry (mirror V, mirror H, 180-degree rotation) about the ink bbox
    centre and make it exact. Returns (ink, report)."""
    ys, xs = np.where(ink)
    if xs.size == 0: return ink, {}
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    crop = ink[y0:y1 + 1, x0:x1 + 1].astype(np.float32)
    cands = {"mirror_v": crop[:, ::-1], "mirror_h": crop[::-1, :], "rot180": crop[::-1, ::-1]}
    def iou(a, b):
        inter = np.logical_and(a > .5, b > .5).sum(); uni = np.logical_or(a > .5, b > .5).sum()
        return inter / uni if uni else 0
    scores = {k: round(float(iou(crop, v)), 4) for k, v in cands.items()}
    applied = []
    for k in (["mirror_v", "mirror_h", "rot180"] if mode == "auto" else [mode]):
        if scores.get(k, 0) >= threshold and scores[k] < 0.9999:
            f = {"mirror_v": lambda c: c[:, ::-1], "mirror_h": lambda c: c[::-1, :], "rot180": lambda c: c[::-1, ::-1]}[k]
            crop = (crop + f(crop)) / 2.0
            crop = (cv2.GaussianBlur(crop, (3, 3), 0) > 0.5).astype(np.float32)
            applied.append(k)
    out = np.zeros_like(ink); out[y0:y1 + 1, x0:x1 + 1] = crop > 0.5
    return out, {"scores": scores, "applied": applied}

def trace(ink, turdsize=8, alphamax=1.0, opttolerance=0.2):
    bm = potrace.Bitmap(~ink)  # potracer fills the False pixels
    plist = bm.trace(turdsize=turdsize, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                     alphamax=alphamax, opticurve=True, opttolerance=opttolerance)
    parts = []
    for curve in plist:
        fs = curve.start_point
        d = [f"M{fs.x:.2f},{fs.y:.2f}"]
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.2f},{seg.c.y:.2f}L{seg.end_point.x:.2f},{seg.end_point.y:.2f}")
            else:
                d.append(f"C{seg.c1.x:.2f},{seg.c1.y:.2f} {seg.c2.x:.2f},{seg.c2.y:.2f} {seg.end_point.x:.2f},{seg.end_point.y:.2f}")
        d.append("Z")
        parts.append("".join(d))
    return parts

def to_svg(parts, shape):
    h, w = shape
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">\n'
            f'  <path fill="#000000" fill-rule="evenodd" d="{"".join(parts)}"/>\n</svg>\n')

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("img"); ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--upscale", type=float, default=2); ap.add_argument("--alphamax", type=float, default=1.0)
    ap.add_argument("--corner", action="store_true"); ap.add_argument("--turdsize", type=int, default=8)
    ap.add_argument("--invert", action="store_true")
    ap.add_argument("--symmetry", default="auto", help="auto | off | mirror_v | mirror_h | rot180")
    a = ap.parse_args()
    ink, shape = load_mask(a.img, a.upscale, a.invert)
    rep = {}
    if a.symmetry != "off":
        ink, rep = symmetrize(ink, a.symmetry)
    parts = trace(ink, a.turdsize, 0.55 if a.corner else a.alphamax)
    open(a.out, "w").write(to_svg(parts, shape))
    print(f"{len(parts)} contours -> {a.out}  symmetry={rep}")
