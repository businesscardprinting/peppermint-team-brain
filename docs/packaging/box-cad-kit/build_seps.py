"""Separations: one 1:1 vector PDF + DXF per die / cut part. Output -> PKG/separations."""
import json, os, sys
import ezdxf
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import geom as G
from draw import View, RED, GREEN, BLUE, GREY, BLACK, wordmark_paths

PKG = sys.argv[1]
SEP = os.path.join(PKG, "separations")
os.makedirs(SEP, exist_ok=True)
ORDER = "PP-2026-1156"
VER = "v01"
WM = json.load(open("/home/claude/ivano/src/wordmark.json"))
MARGIN = 18.0
STRIP = 30.0


def bounds_of(items):
    xs, ys = [], []
    for it in items:
        kind = it[0]
        if kind == "poly":
            pts = G.bulge_poly(it[1]); xs += [p[0] for p in pts]; ys += [p[1] for p in pts]
        elif kind == "circle":
            (cx, cy), r = it[1], it[2]; xs += [cx - r, cx + r]; ys += [cy - r, cy + r]
        elif kind == "shape":
            b = it[1].bounds; xs += [b[0], b[2]]; ys += [b[1], b[3]]
        elif kind == "crease":
            xs += [it[1][0][0], it[1][1][0]]; ys += [it[1][0][1], it[1][1][1]]
        elif kind == "rectnote":
            x, y, w, h = it[1]; xs += [x, x + w]; ys += [y, y + h]
    return min(xs), min(ys), max(xs), max(ys)


def write_part(num, slug, title, items, notes, dims=None, deboss=None):
    """items: ('poly', verts) | ('circle', c, r) | ('shape', shapely) | ('crease', (a,b)) | ('rectnote', (x,y,w,h), label)"""
    x0, y0, x1, y1 = bounds_of(items)
    W = (x1 - x0) + 2 * MARGIN + 20
    H = (y1 - y0) + 2 * MARGIN + STRIP + 14
    W = max(W, 260)
    base = f"{num:02d}-{slug}"
    # ---------- PDF ----------
    c = canvas.Canvas(os.path.join(SEP, base + ".pdf"), pagesize=(W * mm, H * mm))
    c.setTitle(f"{ORDER} {base} {VER}")
    v = View(c, MARGIN + 10 - x0, MARGIN + STRIP - y0, 1.0)
    for it in items:
        if it[0] == "poly":
            v.bpoly(it[1], stroke=RED, width=0.6)
        elif it[0] == "circle":
            v.circle(it[1], it[2], stroke=RED, width=0.6)
        elif it[0] == "shape":
            v.shape(it[1], stroke=RED, width=0.6)
        elif it[0] == "crease":
            v.line(it[1][0], it[1][1], stroke=GREEN, width=0.5, dash=(4, 2))
        elif it[0] == "rectnote":
            x, y, w, h = it[1]
            v.rect(x, y, w, h, stroke=GREY, width=0.3, dash=(1, 1.5))
            v.text(x + w / 2, y + h / 2, it[2], size=7, color=GREY, anchor="c")
    if deboss:
        bx, by, bw = deboss
        wordmark_paths(c, WM, v.ox + bx, v.oy + by, bw, fill=BLACK)
    if dims:
        dims(v)
    # title strip
    from reportlab.pdfbase.pdfmetrics import stringWidth
    def wrap(txt, font, size, maxw):
        out, cur = [], ""
        for w in txt.split(" "):
            t = (cur + " " + w).strip()
            if stringWidth(t, font, size) > maxw and cur:
                out.append(cur); cur = w
            else:
                cur = t
        return out + [cur]
    maxw = (W - 85) * mm
    tl = wrap(title, "Sans", 7, maxw)
    nl = wrap("Red solid = CUT · green dashed = CREASE / FOLD · blue = dimensions (do not print) · " + notes, "Sans", 6.5, maxw)
    yy = 26
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Sans-B", 9)
    c.drawString(10 * mm, yy * mm, f"{ORDER} · {base} · {VER} · SCALE 1:1 · mm"); yy -= 4
    c.setFont("Sans", 7)
    for ln in tl:
        c.drawString(10 * mm, yy * mm, ln); yy -= 3.2
    c.setFillColorRGB(*GREY); c.setFont("Sans", 6.5)
    for ln in nl:
        c.drawString(10 * mm, yy * mm, ln); yy -= 3.0
    # 50 mm check bar
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(0.6)
    bx = (W - 70) * mm
    c.line(bx, 22 * mm, bx + 50 * mm, 22 * mm)
    for t in (0, 50):
        c.line(bx + t * mm, 20.5 * mm, bx + t * mm, 23.5 * mm)
    c.setFont("Sans", 6.5)
    c.setFillColorRGB(0, 0, 0)
    c.drawCentredString(bx + 25 * mm, 24.5 * mm, "50 mm check: print at 100%")
    c.showPage()
    c.save()
    # ---------- DXF ----------
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 4  # mm
    for name, col, lt in (("CUT", 1, "CONTINUOUS"), ("CREASE", 3, "DASHED"), ("DEBOSS", 7, "CONTINUOUS"), ("NOTE", 8, "CONTINUOUS")):
        doc.layers.add(name, color=col, linetype=lt)
    msp = doc.modelspace()
    for it in items:
        if it[0] == "poly":
            msp.add_lwpolyline([(p[0], p[1], 0, 0, p[2]) for p in it[1]], format="xyseb", close=True, dxfattribs={"layer": "CUT"})
        elif it[0] == "circle":
            msp.add_circle(it[1], it[2], dxfattribs={"layer": "CUT"})
        elif it[0] == "shape":
            polys = [it[1]] if it[1].geom_type == "Polygon" else list(it[1].geoms)
            for g in polys:
                msp.add_lwpolyline(list(g.exterior.coords)[:-1], close=True, dxfattribs={"layer": "CUT"})
                for h in g.interiors:
                    msp.add_lwpolyline(list(h.coords)[:-1], close=True, dxfattribs={"layer": "CUT"})
        elif it[0] == "crease":
            msp.add_line(it[1][0], it[1][1], dxfattribs={"layer": "CREASE"})
        elif it[0] == "rectnote":
            x, y, w, h = it[1]
            msp.add_lwpolyline([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], close=True, dxfattribs={"layer": "NOTE"})
            msp.add_text(it[2], height=4, dxfattribs={"layer": "NOTE"}).set_placement((x + 2, y + h / 2))
    if deboss:
        bx, by, bw = deboss
        X0, Y0, X1, Y1 = WM["bbox"]
        s = bw / (X1 - X0)
        from ezdxf.math import Vec2
        for cv in WM["curves"]:
            pts = []
            def T(p): return (bx + (p[0] - X0) * s, by + (Y1 - p[1]) * s)
            cur = T(cv["start"]); pts.append(cur)
            for g in cv["segs"]:
                if g[0] == "L":
                    pts += [T(g[1]), T(g[2])]
                else:
                    p0 = cur; p1, p2, p3 = T(g[1]), T(g[2]), T(g[3])
                    for k in range(1, 13):
                        t = k / 12
                        mt = 1 - t
                        pts.append((mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
                                    mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1]))
                cur = pts[-1]
            msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "DEBOSS"})
    msp.add_text(f"{ORDER} {base} {VER} 1:1 mm", height=4, dxfattribs={"layer": "NOTE"}).set_placement((x0, y0 - 12))
    doc.saveas(os.path.join(SEP, base + ".dxf"))
    return base


made = []
# 01 base board
g, cr = G.base_board()
L, Wd, Hh = G.BASE_OUT
made.append(write_part(1, "diecut-base-board-greyboard-2mm",
    f"BASE board blank · greyboard 2.0 mm · floor {L:.1f} x {Wd:.1f} · walls {Hh:.1f} high · V-groove the 4 creases, stay-tape the 4 corners",
    [("shape", g)] + [("crease", c_) for c_ in cr],
    "Factory: adjust V-groove/blank to your own board caliper and machine.",
    dims=lambda v: (v.dim_h(0, L, Wd + Hh, Wd + Hh + 8, f"{L:.1f}"), v.dim_v(0, Wd, L + Hh, L + Hh + 8, f"{Wd:.1f}"),
                    v.dim_v(-Hh, 0, -Hh, -Hh - 8, f"{Hh:.1f}"))))
# 02 base wrap
g, cr = G.base_wrap()
made.append(write_part(2, "diecut-base-wrap-exterior-black-uncoated",
    f"BASE wrap · black uncoated paper (match the client's black cotton backings) · turn-in {G.TURN_IN_BASE:.0f} mm over the rim · 15 mm corner tabs on the long walls · NO PRINT",
    [("shape", g)] + [("crease", c_) for c_ in cr],
    "Wrap is unprinted. Grain parallel to the long side.",
    dims=lambda v: (v.dim_h(-G.BASE_OUT[2] - G.TURN_IN_BASE, L + G.BASE_OUT[2] + G.TURN_IN_BASE, Wd + Hh + G.TURN_IN_BASE,
                            Wd + Hh + G.TURN_IN_BASE + 8, f"{L + 2 * (Hh + G.TURN_IN_BASE):.1f}"),
                    v.dim_v(-Hh - G.TURN_IN_BASE, Wd + Hh + G.TURN_IN_BASE, L + Hh + G.TURN_IN_BASE, L + Hh + G.TURN_IN_BASE + 8,
                            f"{Wd + 2 * (Hh + G.TURN_IN_BASE):.1f}"))))
# 03 base liners (wall strip + floor pad nested)
sw, sh = G.BASE_LINER_WALL
fw, fh = G.BASE_LINER_FLOOR
folds = []
acc = 0
for seg in (G.BASE_IN[0], G.BASE_IN[1], G.BASE_IN[0], G.BASE_IN[1]):
    acc += seg
    folds.append(("crease", ((acc, 0), (acc, sh))))
items = [("poly", G.rect(0, 0, sw, sh))] + folds[:-1] + [("poly", G.rect(0, sh + 15, fw, fh))]
made.append(write_part(3, "diecut-base-liner-interior-ivory",
    f"BASE liners · ivory uncoated paper · wall strip {sw:.1f} x {sh:.1f} (folds at the 4 inside corners, 10 mm overlap at the back-left corner, top edge 1 mm below the rim) · floor pad {fw:.1f} x {fh:.1f}",
    items, "Liners are unprinted.",
    dims=lambda v: (v.dim_h(0, sw, sh, sh + 6, f"{sw:.1f}"), v.dim_v(0, sh, sw, sw + 8, f"{sh:.1f}"),
                    v.dim_h(0, fw, sh + 15 + fh, sh + 15 + fh + 6, f"{fw:.1f}"), v.dim_v(sh + 15, sh + 15 + fh, fw, fw + 8, f"{fh:.1f}"))))
# 04 lid board
g, cr = G.lid_board()
LL, LW, LH = G.LID_OUT
made.append(write_part(4, "diecut-lid-board-greyboard-2mm",
    f"LID board blank · greyboard 2.0 mm · top {LL:.1f} x {LW:.1f} · walls {LH:.1f} high (outer) · lid inside {G.LID_IN[0]:.1f} x {G.LID_IN[1]:.1f} = base outside + {G.LID_CLEAR} mm",
    [("shape", g)] + [("crease", c_) for c_ in cr], "Lift-off lid, full depth 22 mm.",
    dims=lambda v: (v.dim_h(0, LL, LW + LH, LW + LH + 8, f"{LL:.1f}"), v.dim_v(0, LW, LL + LH, LL + LH + 8, f"{LW:.1f}"),
                    v.dim_v(-LH, 0, -LH, -LH - 8, f"{LH:.1f}"))))
# 05 lid wrap
g, cr = G.lid_wrap()
T = G.TURN_IN_LID
made.append(write_part(5, "diecut-lid-wrap-exterior-black-uncoated",
    f"LID wrap · black uncoated paper · turn-in {T:.0f} mm = covers the full inside wall of the lid · blind deboss panel = lid top (see 06)",
    [("shape", g)] + [("crease", c_) for c_ in cr] + [("rectnote", (0, 0, LL, LW), "LID TOP: blind deboss, file 06")],
    "Deboss the wrap flat BEFORE wrapping, registered to the lid top panel.",
    dims=lambda v: (v.dim_h(-LH - T, LL + LH + T, LW + LH + T, LW + LH + T + 8, f"{LL + 2 * (LH + T):.1f}"),
                    v.dim_v(-LH - T, LW + LH + T, LL + LH + T, LL + LH + T + 8, f"{LW + 2 * (LH + T):.1f}"))))
# 06 deboss (on lid wrap, same origin as 05 so it registers)
X0, Y0, X1, Y1 = WM["bbox"]
wm_h = G.WORDMARK_W * (Y1 - Y0) / (X1 - X0)
wx, wy = LL / 2 - G.WORDMARK_W / 2, LW / 2 - wm_h / 2
g05, _ = G.lid_wrap()
made.append(write_part(6, "deboss-lid-exterior-blind-wordmark-K100",
    f"LID blind deboss · wordmark {G.WORDMARK_W:.1f} x {wm_h:.1f} mm centred on the lid top · no foil, no ink · K100 = image area · red = wrap outline from 05 for registration only",
    [("shape", g05), ("rectnote", (0, 0, LL, LW), "")],
    "Fine strokes ~0.30 mm at this size: keep deboss shallow (~0.4-0.5 mm).",
    deboss=(wx, wy, G.WORDMARK_W),
    dims=lambda v: (v.dim_h(wx, wx + G.WORDMARK_W, wy + wm_h, wy + wm_h + 10, f"{G.WORDMARK_W:.1f}"),
                    v.dim_h(0, wx, wy - 4, wy - 10, f"{wx:.1f}"), v.dim_v(0, wy, wx - 4, wx - 12, f"{wy:.1f}"))))
# SVG of the deboss artwork alone (1:1 mm)
open(os.path.join(SEP, f"06-deboss-lid-exterior-blind-wordmark-K100.svg"), "w").write(
    open("/home/claude/ivano/src/wordmark.svg").read().replace(
        "<svg ", f'<svg width="{G.WORDMARK_W:.2f}mm" height="{wm_h:.2f}mm" ', 1))
# 07 lid liner
tw, th = G.LID_LINER_TOP
made.append(write_part(7, "diecut-lid-liner-interior-ivory",
    f"LID liner · ivory uncoated paper · top pad {tw:.1f} x {th:.1f}, glued inside the lid top over the turn-ins",
    [("poly", G.rect(0, 0, tw, th))], "Unprinted.",
    dims=lambda v: (v.dim_h(0, tw, th, th + 6, f"{tw:.1f}"), v.dim_v(0, th, tw, tw + 8, f"{th:.1f}"))))
# 08-11 EVA layers
desc = {n: d for n, _, d in G.LAYERS}
for i, (name, t, d) in enumerate(G.LAYERS):
    ents = G.eva_layer(name)
    items = []
    for e in ents:
        if e[0] == "poly":
            items.append(("poly", e[1]))
        else:
            items.append(("circle", e[1], e[2]))
    def dims(v, name=name):
        v.dim_h(0, G.INS_W, G.INS_D, G.INS_D + 8, f"{G.INS_W:.1f}")
        v.dim_v(0, G.INS_D, G.INS_W, G.INS_W + 8, f"{G.INS_D:.1f}")
        if name in ("A", "B", "C"):
            v.dim_h(G.STAND_X0, G.STAND_X0 + G.STAND_SLOT[0], G.STAND_Y0 + G.STAND_SLOT[1], G.STAND_Y0 + G.STAND_SLOT[1] + 6, f"{G.STAND_SLOT[0]:.1f}")
            v.dim_v(G.STAND_Y0, G.STAND_Y0 + G.STAND_SLOT[1], G.STAND_X0, G.STAND_X0 - 6, f"{G.STAND_SLOT[1]:.1f}")
            v.dim_h(0, G.STAND_X0, G.STAND_Y0 + G.STAND_SLOT[1] - 10, G.STAND_Y0 + G.STAND_SLOT[1] - 10, f"{G.STAND_X0:.1f}")
        if name == "A":
            cx, cy = G.ROUND_C
            v.leader((cx + G.ROUND_R * 0.707, cy + G.ROUND_R * 0.707), (cx + G.ROUND_R + 4, cy + G.ROUND_R + 6), f"Ø{2 * G.ROUND_R:.2f} through")
            v.dim_h(0, cx, cy, cy, "")
            v.text(cx / 2, cy + 1.5, f"centre x {cx:.2f}", size=6, color=BLUE, anchor="c")
            v.text(cx + 2, G.INS_D / 2 - 6, f"centre y {cy:.2f}", size=6, color=BLUE)
            v.leader((G.THUMB_C[0], G.THUMB_R), (G.THUMB_C[0] + 22, G.THUMB_R + 10), f"thumb notch R{G.THUMB_R:.0f}, centred at x {G.THUMB_C[0]:.1f}")
        if name == "B":
            v.dim_h(G.CARD_X0, G.CARD_X0 + G.CARD_POCKET, G.CARD_Y0 + G.CARD_POCKET, G.CARD_Y0 + G.CARD_POCKET + 6, f"{G.CARD_POCKET:.1f} sq")
            v.leader((G.ROUND_C[0], G.CARD_Y0 - G.CARD_NOTCH_R), (G.ROUND_C[0] + 18, G.CARD_Y0 - 22), f"finger notch R{G.CARD_NOTCH_R:.0f}")
            v.circle(G.ROUND_C, G.ROUND_R, stroke=GREY, width=0.3, dash=(1, 1.5))
            v.text(G.ROUND_C[0], G.ROUND_C[1] + G.ROUND_R - 8, "grey dashed = round recess above (layer A), reference only", size=5.5, color=GREY, anchor="c")
        if name == "C":
            v.rect(G.CARD_X0, G.CARD_Y0, G.CARD_POCKET, G.CARD_POCKET, stroke=GREY, width=0.3, dash=(1, 1.5))
            v.text(G.ROUND_C[0], G.ROUND_C[1], "card rests here (layer B pocket above)", size=5.5, color=GREY, anchor="c")
    made.append(write_part(8 + i, f"diecut-insert-eva-layer{name}-{t:g}mm-ivory",
        f"EVA INSERT layer {name} of A-D (top to bottom) · {t:g} mm · ivory EVA, velvet finish on the top face of layer A · {d} · all cuts are THROUGH this layer",
        items, "Laminate A+B+C+D = 37.0 mm, outer edges flush. Glue the insert to the base floor.", dims=dims))
print("\n".join(made))

# combined insert DXF with one layer per EVA sheet (for CNC houses) -> source/
os.makedirs(os.path.join(PKG, "source"), exist_ok=True)
doc = ezdxf.new("R2010", setup=True)
doc.header["$INSUNITS"] = 4
msp = doc.modelspace()
for k, (name, t, _) in enumerate(G.LAYERS):
    lay = f"EVA_{name}_{t:g}mm"
    doc.layers.add(lay, color=k + 1)
    for e in G.eva_layer(name):
        if e[0] == "poly":
            msp.add_lwpolyline([(p[0], p[1], 0, 0, p[2]) for p in e[1]], format="xyseb", close=True, dxfattribs={"layer": lay})
        else:
            msp.add_circle(e[1], e[2], dxfattribs={"layer": lay})
doc.saveas(os.path.join(PKG, "source", f"{ORDER}-insert-all-layers-{VER}.dxf"))
