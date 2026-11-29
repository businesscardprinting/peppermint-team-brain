#!/usr/bin/env python3
"""
Print Peppermint — Vector Clean (Phase 1 prototype)

Turns a raw auto-trace (Recraft / Vectorizer.AI output) into a production mask:
  * resolves paint order with TRUE vector booleans: black shapes add ink,
    white shapes cut real holes (no white islands sitting on top)
  * drops the background (any light shape, or a dark full-frame rect with --invert)
  * flattens every transform, outputs ONE compound path, fill #000000
  * optional: removes islands / holes smaller than --min-area-mm2 at final size
  * optional: --invert produces the knockout (reverse) version for foil-merge fixes

  python3 pp_clean.py traced.svg --width-mm 22 -o clean.svg [--min-area-mm2 0.2] [--invert]
"""
import argparse, re
from pathlib import Path
import pathops
from svgelements import SVG, Path as SPath, Shape, Move, Line, CubicBezier, QuadraticBezier, Arc, Close, Color

def to_skia(sp: SPath) -> pathops.Path:
    p = pathops.Path(); pen = p.getPen()
    open_ = False
    for seg in sp:
        if isinstance(seg, Move):
            if open_: pen.closePath()
            pen.moveTo((seg.end.x, seg.end.y)); open_ = True
        elif isinstance(seg, Line):
            pen.lineTo((seg.end.x, seg.end.y))
        elif isinstance(seg, CubicBezier):
            pen.curveTo((seg.control1.x, seg.control1.y), (seg.control2.x, seg.control2.y), (seg.end.x, seg.end.y))
        elif isinstance(seg, QuadraticBezier):
            pen.qCurveTo((seg.control.x, seg.control.y), (seg.end.x, seg.end.y))
        elif isinstance(seg, Arc):
            for c in seg.as_cubic_curves():
                pen.curveTo((c.control1.x, c.control1.y), (c.control2.x, c.control2.y), (c.end.x, c.end.y))
        elif isinstance(seg, Close):
            pen.closePath(); open_ = False
    if open_: pen.closePath()   # auto-close: masks need closed paths
    return p

def lum(c: Color):
    if c is None or c.value is None: return None
    return (0.2126 * c.red + 0.7152 * c.green + 0.0722 * c.blue) / 255

def contour_area(contour_segments):
    """Shoelace on on-curve + control points — fine for small-island filtering."""
    pts = []
    for verb, p in contour_segments:
        pts.extend(p)
    if len(pts) < 3: return 0.0
    return 0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))

def skia_to_d(p: pathops.Path):
    # BasePen-backed serializer: handles TrueType implied on-curve points, incl. all-off-curve
    # closed contours (qCurveTo ending in None, e.g. 'o' in Jost), which the old loop crashed on.
    from fontTools.pens.svgPathPen import SVGPathPen
    pen = SVGPathPen(None, ntos=lambda v: "%.3f" % v)
    p.draw(pen)
    return pen.getCommands()

def split_contours(p: pathops.Path):
    contours, cur = [], []
    for verb, pts in p.segments:
        if verb == "moveTo" and cur:
            contours.append(cur); cur = []
        cur.append((verb, pts))
        if verb == "closePath":
            contours.append(cur); cur = []
    if cur: contours.append(cur)
    return contours

def clean(svg_path, out_path, width_mm=None, min_area_mm2=0.0, invert=False, light_threshold=0.5):
    doc = SVG.parse(str(svg_path), reify=True)
    vb = doc.viewbox
    W = vb.width if vb else doc.width; H = vb.height if vb else doc.height
    ink = pathops.Path()
    stats = dict(shapes=0, added=0, subtracted=0, background_dropped=0, stroked_ignored=0)
    for el in doc.elements():
        if not isinstance(el, Shape): continue
        sp = SPath(el); sp.reify()
        if len(sp) == 0: continue
        stats["shapes"] += 1
        fill = el.fill if el.fill is not None and el.fill.value is not None else None
        if fill is None or (el.values.get("fill") == "none"):
            stats["stroked_ignored"] += 1; continue
        L = lum(fill)
        if hasattr(fill, "opacity") and fill.opacity is not None and fill.opacity < 0.5:
            continue
        bb = sp.bbox()
        full_frame = bb and (bb[2] - bb[0]) >= 0.98 * W and (bb[3] - bb[1]) >= 0.98 * H
        sk = to_skia(sp)
        if L is not None and L >= light_threshold:
            if full_frame and ink.area == 0:
                stats["background_dropped"] += 1; continue
            ink = pathops.op(ink, sk, pathops.PathOp.DIFFERENCE); stats["subtracted"] += 1
        else:
            if full_frame and ink.area == 0 and len(list(doc.elements())) > 3 and invert:
                stats["background_dropped"] += 1; continue
            ink = pathops.op(ink, sk, pathops.PathOp.UNION); stats["added"] += 1
    ink.simplify()
    if invert:
        frame = pathops.Path(); pen = frame.getPen()
        b = ink.bounds; m = 0.04 * max(b[2] - b[0], b[3] - b[1])
        pen.moveTo((b[0] - m, b[1] - m)); pen.lineTo((b[2] + m, b[1] - m)); pen.lineTo((b[2] + m, b[3] + m)); pen.lineTo((b[0] - m, b[3] + m)); pen.closePath()
        ink = pathops.op(frame, ink, pathops.PathOp.DIFFERENCE)
    removed = 0
    if min_area_mm2 and width_mm:
        scale = width_mm / (ink.bounds[2] - ink.bounds[0])   # mm per user unit, measured on ink bbox
        kept = pathops.Path(); pen = kept.getPen()
        for c in split_contours(ink):
            if abs(contour_area(c)) * scale * scale < min_area_mm2:
                removed += 1; continue
            for verb, pts in c:
                getattr(pen, verb)(*pts) if pts else getattr(pen, verb)()
        ink = kept; ink.simplify()
    stats["tiny_contours_removed"] = removed
    b = ink.bounds; pad = 0.02 * max(b[2] - b[0], b[3] - b[1])
    x0, y0, w, h = b[0] - pad, b[1] - pad, (b[2] - b[0]) + 2 * pad, (b[3] - b[1]) + 2 * pad
    size = f' width="{width_mm * w / (b[2]-b[0]):.3f}mm" height="{width_mm * h / (b[2]-b[0]):.3f}mm"' if width_mm else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.3f} {y0:.3f} {w:.3f} {h:.3f}"{size}>\n'
           f'  <path d="{skia_to_d(ink)}" fill="#000000" fill-rule="nonzero"/>\n</svg>\n')
    Path(out_path).write_text(svg)
    stats["contours_out"] = len(split_contours(ink))
    return stats

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("svg"); ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--width-mm", type=float); ap.add_argument("--min-area-mm2", type=float, default=0.0)
    ap.add_argument("--invert", action="store_true")
    a = ap.parse_args()
    print(clean(a.svg, a.out, a.width_mm, a.min_area_mm2, a.invert))
