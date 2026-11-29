#!/usr/bin/env python3
"""
Print Peppermint — lockup builder: real type (any script, RTL included) + vector symbol,
composed with true vector booleans into one clean compound path.

Python API (used by job scripts):
  text_path("DAR NOOR", "Alexandria", 500, size=1000, tracking=80, subset="latin")
  svg_path("symbol.svg")                         -> pathops.Path of a cleaned single-path SVG
  place(path, scale, dx, dy); fit_height(path, h); bounds(path)
  write_svg(paths, out)
Arabic/Hebrew shape correctly via HarfBuzz (joining, ligatures, RTL order). Arabic text must
still be proofed by a native reader before anything prints.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pathops, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.transformPen import TransformPen
from svgelements import Path as SPath
import pp_type as t
from pp_clean import skia_to_d, to_skia

def text_path(text, family, weight=400, size=1000, tracking=0, subset="latin", features=None):
    fp = t.local_or_fetch(family, weight, subset=subset)
    font = hb.Font(hb.Face(hb.Blob.from_file_path(fp)))
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, features or {"kern": True, "liga": True})
    tt = TTFont(fp); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt["head"].unitsPerEm; s = size / upm
    p = pathops.Path(); x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gs[order[info.codepoint]].draw(TransformPen(p.getPen(glyphSet=gs), (s, 0, 0, -s, (x + pos.x_offset) * s, -pos.y_offset * s)))
        x += pos.x_advance + tracking * upm / 1000
    p.simplify(); return p

def svg_path(svg_file):
    d = " ".join(re.findall(r' d="([^"]+)"', Path(svg_file).read_text()))
    p = to_skia(SPath(d)); p.simplify(); return p

def place(p, sc, dx, dy):
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (sc, 0, 0, sc, dx, dy))); return q

def bounds(p): return p.bounds

def move_to(p, x0=None, y0=None, cx=None, cy=None, sc=1.0):
    b = p.bounds
    q = place(p, sc, 0, 0); b = q.bounds
    dx = (x0 - b[0]) if x0 is not None else ((cx - (b[0] + b[2]) / 2) if cx is not None else 0)
    dy = (y0 - b[1]) if y0 is not None else ((cy - (b[1] + b[3]) / 2) if cy is not None else 0)
    return place(q, 1, dx, dy)

def union(paths):
    u = pathops.Path()
    for p in paths: u = pathops.op(u, p, pathops.PathOp.UNION)
    return u

def write_svg(paths, out, pad_frac=0.04):
    u = union(paths); b = u.bounds; pad = pad_frac * max(b[2] - b[0], b[3] - b[1])
    Path(out).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-pad:.2f} {b[1]-pad:.2f} {b[2]-b[0]+2*pad:.2f} {b[3]-b[1]+2*pad:.2f}"><path d="{skia_to_d(u)}" fill="#000000"/></svg>')
    return out
