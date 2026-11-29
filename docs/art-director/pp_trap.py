#!/usr/bin/env python3
"""
Print Peppermint — foil-to-foil trapping.

Two hot foils that touch must overlap slightly (house rule ~0.3mm) so press registration
(foil-to-foil ±0.25mm) never opens a paper-white gap between them. The FIRST-stamped foil
stays as drawn; the SECOND-stamped foil is spread by the trap amount, but only where it
borders the first foil — never outward into bare paper.

  python3 pp_trap.py --first mask_copper.svg --second mask_gold.svg --width-mm 30 \
      --trap-mm 0.3 -o outdir/

Stamping order convention: the larger / background foil first, the detail foil second.
Outputs: first.svg (unchanged), second_trapped.svg, trap_zone.svg, and a proof PNG.
"""
import argparse, json
from pathlib import Path
import numpy as np, cv2, cairosvg
import pp_trace
from pp_preflight import disk

def raster(svg, W, H):
    png = cairosvg.svg2png(url=str(svg), output_width=W, output_height=H, background_color=None)
    im = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_UNCHANGED)
    a = im[:, :, 3] / 255.0; lum = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2GRAY) / 255.0
    return (a * (1 - lum)) > 0.5

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", required=True); ap.add_argument("--second", required=True)
    ap.add_argument("--width-mm", type=float, required=True); ap.add_argument("--trap-mm", type=float, default=0.3)
    ap.add_argument("--px-per-mm", type=float, default=40); ap.add_argument("-o", required=True)
    ap.add_argument("--first-rgb", default="184,84,30"); ap.add_argument("--second-rgb", default="212,165,42")
    a = ap.parse_args()
    import re
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', Path(a.first).read_text()).group(1).split()]
    W = int(a.width_mm * a.px_per_mm); H = int(W * vb[3] / vb[2])
    f1, f2 = raster(a.first, W, H), raster(a.second, W, H)
    r = a.trap_mm * a.px_per_mm
    near_first = cv2.dilate(f1.astype(np.uint8), disk(2 * r + 3)).astype(bool)
    spread = cv2.dilate(f2.astype(np.uint8), disk(2 * r)).astype(bool)
    trap = spread & f1 & near_first & ~f2          # only onto the first foil, never onto paper
    f2t = f2 | trap
    out = Path(a.o); out.mkdir(parents=True, exist_ok=True)
    for name, m in (("first", f1), ("second_trapped", f2t), ("trap_zone", trap)):
        (out / f"{name}.svg").write_text(pp_trace.to_svg(pp_trace.trace(m, 4, 1.0), m.shape))
    # touching boundary length, for the report
    border = (cv2.dilate(f1.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & f2)
    c1 = np.array([int(x) for x in a.first_rgb.split(",")][::-1], np.float32)
    c2 = np.array([int(x) for x in a.second_rgb.split(",")][::-1], np.float32)
    proof = np.full((H, W, 3), 250, np.float32)
    proof[f1] = c1; proof[f2t] = c2; proof[trap] = (c1 + c2) / 2 * 0.6
    cv2.imwrite(str(out / "trap_proof.png"), proof.astype(np.uint8))
    rep = dict(width_mm=a.width_mm, trap_mm=a.trap_mm, touching_edge_mm=round(border.sum() / a.px_per_mm, 1),
               trap_area_mm2=round(trap.sum() / a.px_per_mm ** 2, 3), note="second foil overlaps first by trap_mm along every shared edge")
    (out / "trap_report.json").write_text(json.dumps(rep, indent=1)); print(json.dumps(rep))

if __name__ == "__main__":
    main()
