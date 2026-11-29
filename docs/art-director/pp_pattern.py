#!/usr/bin/env python3
"""
Print Peppermint — seamless repeat builder. AI draws the motif; code builds the repeat,
so the tile is seamless by construction (every motif copy that crosses an edge is
wrapped to the opposite edge before clipping).

  python3 pp_pattern.py motif.svg -o tile.svg --layout half-drop --tile 1000x1000 --scale 0.42 \
      [--rotate2 180] [--preview preview.png --repeat 3]

Layouts: block (1 motif), half-drop (2 motifs, second offset half a tile down),
         brick (second offset half a tile across), diamond (4 motifs, alternating rotation).
"""
import argparse, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pathops
from fontTools.pens.transformPen import TransformPen
from pp_lockup import svg_path, union
from pp_clean import skia_to_d

def xform(p, a, b, c, d, e, f):
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (a, b, c, d, e, f))); return q

def place_motif(m, cx, cy, scale, rot_deg):
    bx = m.bounds; mx, my = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    r = math.radians(rot_deg); co, si = math.cos(r) * scale, math.sin(r) * scale
    # translate motif centre to origin, rotate+scale, move to (cx, cy)
    return xform(m, co, si, -si, co, cx - (co * mx - si * my), cy - (si * mx + co * my))

def build(motif, W, H, layout, scale, rot2):
    slots = {"block": [(W / 2, H / 2, 0)],
             "half-drop": [(W / 4, H / 4, 0), (3 * W / 4, 3 * H / 4, rot2)],
             "brick": [(W / 4, H / 4, 0), (3 * W / 4, 3 * H / 4, rot2)],
             "diamond": [(W / 4, H / 4, 0), (3 * W / 4, H / 4, rot2), (W / 4, 3 * H / 4, rot2), (3 * W / 4, 3 * H / 4, 0)]}[layout]
    if layout == "brick": slots = [(W / 4, H / 4, 0), (3 * W / 4, 3 * H / 4, rot2)]
    copies = []
    for (x, y, r) in slots:
        base = place_motif(motif, x, y, scale, r)
        for dx in (-W, 0, W):
            for dy in (-H, 0, H):
                copies.append(xform(base, 1, 0, 0, 1, dx, dy))
    u = union(copies)
    rect = pathops.Path(); pen = rect.getPen()
    pen.moveTo((0, 0)); pen.lineTo((W, 0)); pen.lineTo((W, H)); pen.lineTo((0, H)); pen.closePath()
    return pathops.op(u, rect, pathops.PathOp.INTERSECTION)

def write(tile, W, H, out):
    Path(out).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><path d="{skia_to_d(tile)}" fill="#000000"/></svg>')

def preview(svg, out, n=3, px=600, ink=(0, 0, 0), paper=(255, 255, 255)):
    import cairosvg, cv2, numpy as np
    im = cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=str(svg), output_width=px, background_color="white"), np.uint8), 1)
    big = np.tile(im, (n, n, 1))
    a = (255 - cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)).astype(np.float32)[..., None] / 255
    col = (np.array(paper, np.float32) * (1 - a) + np.array(ink, np.float32) * a).astype(np.uint8)
    cv2.imwrite(out, col)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("motif"); ap.add_argument("-o", required=True)
    ap.add_argument("--layout", default="half-drop"); ap.add_argument("--tile", default="1000x1000")
    ap.add_argument("--scale", type=float, default=0.4); ap.add_argument("--rotate2", type=float, default=180)
    ap.add_argument("--preview"); ap.add_argument("--repeat", type=int, default=3)
    a = ap.parse_args()
    W, H = map(float, a.tile.split("x"))
    m = svg_path(a.motif)
    tile = build(m, W, H, a.layout, a.scale * W / max(m.bounds[2] - m.bounds[0], m.bounds[3] - m.bounds[1]), a.rotate2)
    write(tile, W, H, a.o)
    if a.preview: preview(a.o, a.preview, a.repeat)
    print("tile ->", a.o)
