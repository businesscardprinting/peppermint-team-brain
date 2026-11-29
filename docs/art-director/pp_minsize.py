#!/usr/bin/env python3
"""Smallest printed width (mm) at which an SVG passes preflight for a process (no FAILs)."""
import sys, io, contextlib, json, tempfile
from pp_preflight import analyse, PROCESS_RULES
def passes(svg, w, proc):
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        R = PROCESS_RULES[proc]; ppm = min(max(14, 6 / min(R['pos_fail'], R['gap_fail'])), 7000 / w)
        r = analyse(svg, w, proc, ppm, d)
    return r["fails"] == 0, r
def min_size(svg, proc, lo=5, hi=400):
    ok, _ = passes(svg, hi, proc)
    if not ok: return None
    while hi - lo > 1:
        mid = (lo + hi) / 2
        if passes(svg, mid, proc)[0]: hi = mid
        else: lo = mid
    return round(hi)
if __name__ == "__main__":
    svg = sys.argv[1]
    print(json.dumps({p: min_size(svg, p) for p in sys.argv[2:]}))
