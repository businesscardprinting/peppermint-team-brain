#!/usr/bin/env python3
"""
clean_mask_perimeter.py · Peppermint prepress (Austin rule 2026-11-05, override-2026-11-05-clean-mask-perimeters.md)

Turns a jagged traced mask (foil, raised foil, emboss/deboss, letterpress, spot, UV, die) into a
clean, intentional perimeter while keeping registration:
  1. rasterise at high resolution (default 12000 px on the long side)
  2. close small bites + open small burrs  (radius ~0.5-1% of mark height)
  3. straighten long near-vertical / near-horizontal runs (stems, crossbars, serif bases)
  4. smooth remaining curves, tick cleanup
  5. potrace curve-fit (corners kept) -> SVG + K100 vector PDF, same page box as the input
Prints IoU vs the input; keep >= 0.95 unless the change is intended.

First used: PP-2026-0860 raised gold H&H (v02 -> v04, IoU 0.975).

Usage:
  pip install --break-system-packages potracer opencv-python-headless scipy pikepdf
  python3 clean_mask_perimeter.py in.svg out_basename [--page-pt 189] [--close 26] [--open 12] [--smooth 18]
Input may be .svg (rendered with rsvg-convert) or a 1-bit-ish .png. Intentional texture
(distressed / hand-drawn art) should NOT be run through this.
"""
import argparse, math, subprocess, sys
import numpy as np, cv2, potrace, pikepdf
from scipy.ndimage import gaussian_filter1d

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--page-pt', type=float, default=189.0, help='square page size in pt (viewBox of the mask)')
ap.add_argument('--res', type=int, default=12000)
ap.add_argument('--close', type=int, default=26); ap.add_argument('--open', type=int, default=12)
ap.add_argument('--smooth', type=float, default=18)
a = ap.parse_args()
N, P = a.res, a.page_pt
el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))

if a.src.endswith('.svg'):
    subprocess.run(['rsvg-convert', '-w', str(N), '-h', str(N), '-b', 'white', a.src, '-o', '/tmp/_cmp_src.png'], check=True)
    M = cv2.imread('/tmp/_cmp_src.png', 0) < 128
else:
    M = cv2.resize(cv2.imread(a.src, 0), (N, N), interpolation=cv2.INTER_CUBIC) < 128
M8 = M.astype(np.uint8) * 255

# 1-2: bites and burrs
S = cv2.morphologyEx(cv2.morphologyEx(M8, cv2.MORPH_CLOSE, el(a.close)), cv2.MORPH_OPEN, el(a.open))
S = (cv2.GaussianBlur(S.astype(np.float32), (0, 0), 5) > 127).astype(np.uint8) * 255

# 3-4: straighten long axis-aligned runs, smooth the rest
def straighten(c):
    p = c.reshape(-1, 2).astype(float); n = len(p)
    apx = cv2.approxPolyDP(c, 22, True).reshape(-1, 2)
    idx = [int(np.argmin(((p - v) ** 2).sum(1))) for v in apx]
    fixed = np.zeros(n, bool)
    for k in range(len(idx)):
        i, j = idx[k], idx[(k + 1) % len(idx)]
        seg = np.arange(i, j + 1) if j > i else np.r_[np.arange(i, n), np.arange(0, j + 1)]
        if len(seg) < 200: continue
        A, B = p[seg[0]], p[seg[-1]]; dx, dy = B - A
        ang = math.degrees(math.atan2(abs(dy), abs(dx) + 1e-9)); pts = p[seg]
        if ang > 85.5:
            x = np.median(pts[:, 0])
            if np.abs(pts[:, 0] - x).max() < 55: p[seg, 0] = x; fixed[seg] = True
        elif ang < 4.5:
            y = np.median(pts[:, 1])
            if np.abs(pts[:, 1] - y).max() < 55: p[seg, 1] = y; fixed[seg] = True
    sm = np.c_[gaussian_filter1d(p[:, 0], a.smooth, mode='wrap'), gaussian_filter1d(p[:, 1], a.smooth, mode='wrap')]
    return np.where(fixed[:, None], p, sm)

cnts, hier = cv2.findContours(S, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
out = np.zeros_like(S); polys = []
for i, c in enumerate(cnts):
    if cv2.contourArea(c) < 3000: continue
    polys.append((np.round(straighten(c) * 4).astype(np.int32).reshape(-1, 1, 2), hier[0][i][3] != -1))
for q, hole in sorted(polys, key=lambda t: t[1]):
    cv2.fillPoly(out, [q], 0 if hole else 255, lineType=cv2.LINE_AA, shift=2)
o8 = (out > 127).astype(np.uint8) * 255
o8 = cv2.morphologyEx(cv2.morphologyEx(o8, cv2.MORPH_OPEN, el(9)), cv2.MORPH_CLOSE, el(9))
final = cv2.GaussianBlur(o8.astype(np.float32), (0, 0), 2.5) > 127
print('IoU vs input: %.4f' % ((final & M).sum() / (final | M).sum()))

# 5: curve fit (potracer: pass the inverse; it treats False as ink)
half = N // 2
S6 = cv2.resize(final.astype(np.uint8) * 255, (half, half), interpolation=cv2.INTER_AREA) > 127
path = potrace.Bitmap(~S6).trace(turdsize=200, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                                 alphamax=1.0, opticurve=True, opttolerance=0.2)
sc = P / half; svg_d = []; pdf_ops = []
f = lambda x, y: (x * sc, y * sc)
for curve in path:
    x, y = f(curve.start_point.x, curve.start_point.y)
    svg_d.append(f'M {x:.4f},{y:.4f}'); pdf_ops.append(f'{x:.4f} {P - y:.4f} m')
    for seg in curve.segments:
        if seg.is_corner:
            for pt in (seg.c, seg.end_point):
                x, y = f(pt.x, pt.y); svg_d.append(f'L {x:.4f},{y:.4f}'); pdf_ops.append(f'{x:.4f} {P - y:.4f} l')
        else:
            pts = [f(q.x, q.y) for q in (seg.c1, seg.c2, seg.end_point)]
            svg_d.append('C ' + ' '.join(f'{x:.4f},{y:.4f}' for x, y in pts))
            pdf_ops.append(' '.join(f'{x:.4f} {P - y:.4f}' for x, y in pts) + ' c')
    svg_d.append('Z'); pdf_ops.append('h')
open(a.out + '.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{P/72:.4f}in" height="{P/72:.4f}in" viewBox="0 0 {P} {P}">'
    f'<path fill="#000000" fill-rule="evenodd" d="{" ".join(svg_d)}"/></svg>')
pdf = pikepdf.new(); pg = pdf.add_blank_page(page_size=(P, P))
pg.Contents = pdf.make_stream(('0 0 0 1 k\n' + '\n'.join(pdf_ops) + '\nf*\n').encode())
pdf.save(a.out + '.pdf')
print('wrote', a.out + '.svg/.pdf', 'curves', len(path))
