#!/usr/bin/env python3
"""
Print Peppermint — geometric auto-fix (the "thicken / open" half of the auto-fix loop).

Works at final printed size: renders the SVG at 40 px/mm, thickens ink features that
are below the finish's floor (only where they are thin — the rest of the drawing is
untouched), opens knockouts that would plug, drops specks, then re-traces to vector.

  python3 pp_fix.py mark.svg --width-mm 16 --process emboss -o mark_fixed.svg

Design-level fixes (too much detail, wrong construction) are NOT this script's job —
Claude regenerates with a revised prompt instead. This fixes execution, not ideas.
"""
import argparse, json
import numpy as np, cv2
from pp_preflight import PROCESS_RULES, rasterize, disk
import pp_trace

def thin_mask(ink, d_px):
    return ink & ~cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_OPEN, disk(d_px)).astype(bool)

def plug_mask(ink, d_px):
    return cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, disk(d_px)).astype(bool) & ~ink

def fix(ink, rules, ppm, margin=1.15, rounds=4):
    pos = rules["pos_fail"] * margin * ppm
    gap = rules["gap_fail"] * margin * ppm
    log = []
    for r in range(rounds):
        t = thin_mask(ink, pos); p = plug_mask(ink, gap)
        # ignore corner slivers: keep components with real extent
        def real(m, d):
            n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
            keep = np.zeros_like(m)
            for i in range(1, n):
                if max(st[i][2], st[i][3]) >= 1.5 * d or st[i][4] >= 0.35 * d * d: keep[lab == i] = True
            return keep
        t, p = real(t, pos), real(p, gap)
        log.append(dict(round=r, thin_px=int(t.sum()), plug_px=int(p.sum())))
        if not t.any() and not p.any(): break
        step = max(2, int(pos * 0.25))
        if t.any():   # grow ink only around thin parts
            zone = cv2.dilate(t.astype(np.uint8), disk(pos * 1.5)).astype(bool)
            ink = ink | (cv2.dilate(ink.astype(np.uint8), disk(step)).astype(bool) & zone)
        if p.any():   # shave ink only around plugging gaps
            zone = cv2.dilate(p.astype(np.uint8), disk(gap * 1.5)).astype(bool)
            ink = ink & ~(cv2.dilate((~ink).astype(np.uint8), disk(max(2, int(gap * 0.25)))).astype(bool) & zone)
    # specks
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    for i in range(1, n):
        if st[i][4] / ppm ** 2 < rules["speck_mm2"]: ink[lab == i] = False
    return ink, log

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("svg"); ap.add_argument("--width-mm", type=float, required=True)
    ap.add_argument("--process", required=True); ap.add_argument("-o", required=True)
    ap.add_argument("--px-per-mm", type=float, default=40)
    ap.add_argument("--weight-up-mm", type=float, default=0, help="uniform, even offset of every edge (a type-weight move, not a local patch)")
    ap.add_argument("--no-local", action="store_true")
    ap.add_argument("--close-gaps", action="store_true", help="merge elements across gaps below the floor instead of opening them (right when both sides are the same foil)")
    a = ap.parse_args()
    ink, _ = rasterize(open(a.svg, "rb").read(), a.width_mm, a.px_per_mm)
    ink = np.pad(ink, 20)
    log = []
    if a.weight_up_mm:
        r = a.weight_up_mm * a.px_per_mm
        ink = cv2.dilate(ink.astype(np.uint8), disk(2 * r)).astype(bool)
        log.append({"weight_up_mm": a.weight_up_mm})
    if a.close_gaps:
        d = PROCESS_RULES[a.process]["gap_fail"] * 1.2 * a.px_per_mm
        ink = ink | cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, disk(d)).astype(bool)
        log.append({"close_gaps_mm": round(d / a.px_per_mm, 2)})
    if not a.no_local:
        ink, l2 = fix(ink, PROCESS_RULES[a.process], a.px_per_mm); log += l2
    parts = pp_trace.trace(ink, turdsize=4, alphamax=1.0)
    open(a.o, "w").write(pp_trace.to_svg(parts, ink.shape))
    print(json.dumps(log))
