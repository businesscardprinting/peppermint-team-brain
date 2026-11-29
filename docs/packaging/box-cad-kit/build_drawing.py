"""Assembly drawing (internal/vendor, vector A3, 1:1) and the customer proof (raster, inches)."""
import json, os, sys, io
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import geom as G
from draw import View, RED, GREEN, BLUE, GREY, BLACK, wordmark_paths

OUT = sys.argv[1]          # package root
PROOF_DIR = sys.argv[2]    # customer proof working dir
ORDER, VER = "PP-2026-1156", "v01"
WM = json.load(open("/home/claude/ivano/src/wordmark.json"))
IN = 25.4

IVORY = (0.95, 0.92, 0.84)
IVORY_D = (0.86, 0.82, 0.72)
BOARD_C = (0.62, 0.6, 0.56)
WRAP_C = (0.08, 0.08, 0.08)
STAND_C = (0.42, 0.33, 0.25)
CARD_C = (0.1, 0.1, 0.1)
BEAD_C = (0.55, 0.45, 0.35)
PORT_C = (0.15, 0.15, 0.15)
BOOK_C = (0.78, 0.76, 0.72)

# insert sits centred in the lined base interior
IX = (G.BASE_IN[0] - G.INS_W) / 2
IY = (G.BASE_IN[1] - G.INS_D) / 2
Z_INS0 = G.FLOOR_PAD
Z_INS1 = G.FLOOR_PAD + G.INS_H
Z_PORT1 = Z_INS1 + G.PORTRAIT[2]
Z_BOOK1 = Z_PORT1 + G.BOOKLET[2]


def fin(v_mm, customer):
    """Label in mm (vendor) or inches with mm (customer)."""
    if customer:
        return f'{v_mm / IN:.2f} in'
    return f"{v_mm:.1f}"


def top_view(v, customer=False, items=True):
    """Base (board + interior) with the insert and cavities; v origin = base interior front-left."""
    B = G.BOARD
    v.rect(-B, -B, G.BASE_OUT[0], G.BASE_OUT[1], stroke=BLACK, width=0.6, fill=WRAP_C if customer else (0.88, 0.88, 0.88))
    v.rect(0, 0, G.BASE_IN[0], G.BASE_IN[1], stroke=BLACK, width=0.4, fill=IVORY if customer else (1, 1, 1))
    iv = View(v.c, v.ox + IX * v.s, v.oy + IY * v.s, v.s)
    fillA = IVORY if customer else None
    for e in G.eva_layer("A"):
        if e[0] == "poly":
            iv.bpoly(e[1], stroke=BLACK, width=0.6, fill=fillA)
    # cavity floors (shaded deeper = darker in customer mode)
    cx, cy = G.ROUND_C
    iv.circle((cx, cy), G.ROUND_R, stroke=BLACK, width=0.6, fill=IVORY_D if customer else None)
    for e in G.eva_layer("B"):
        if e[0] == "poly" and abs(e[1][0][0] - G.CARD_X0) < 1e-6:
            iv.bpoly(e[1], stroke=BLACK, width=0.5, fill=(0.8, 0.76, 0.66) if customer else None)
    iv.bpoly(G.eva_layer("A")[2][1], stroke=BLACK, width=0.6, fill=(0.8, 0.76, 0.66) if customer else None)
    if items:
        # stand (lying flat, long axis front-to-back)
        sx = G.STAND_X0 + G.CAV_PLAY
        sy = G.STAND_Y0 + G.CAV_PLAY
        iv.rect(sx, sy, G.STAND[1], G.STAND[0], stroke=(0.3, 0.2, 0.1), width=0.4, fill=STAND_C if customer else None,
                dash=None if customer else (2, 1.5))
        # card
        kx, ky = cx - G.CARD[0] / 2, cy - G.CARD[1] / 2
        iv.rect(kx, ky, G.CARD[0], G.CARD[1], stroke=BLACK, width=0.4, fill=CARD_C if customer else None,
                dash=None if customer else (2, 1.5))
        if customer:
            import math
            for ring_r in (G.ROUND_R - 6.5, G.ROUND_R - 15.5):
                n = int(2 * math.pi * ring_r / 8.6)
                for k in range(n):
                    a = 2 * math.pi * k / n
                    iv.circle((cx + ring_r * math.cos(a), cy + ring_r * math.sin(a)), 4.0, stroke=(0.35, 0.28, 0.2), width=0.2, fill=BEAD_C)
        # portrait ghost
        v.rect((G.BASE_IN[0] - G.PORTRAIT[0]) / 2, (G.BASE_IN[1] - G.PORTRAIT[1]) / 2, G.PORTRAIT[0], G.PORTRAIT[1],
               stroke=(0.2, 0.4, 0.8) if not customer else (0.9, 0.9, 0.9), width=0.5, dash=(4, 2))
    return iv


def section(v, customer=False):
    """Section A-A at insert y = round centre. x = base interior, z up. Lid seated."""
    B = G.BOARD
    H = G.BASE_IN[2]
    fb = WRAP_C if customer else BOARD_C
    # base board
    v.rect(-B, -B, G.BASE_OUT[0], B, stroke=BLACK, width=0.3, fill=fb)
    v.rect(-B, 0, B, H, stroke=BLACK, width=0.3, fill=fb)
    v.rect(G.BASE_IN[0], 0, B, H, stroke=BLACK, width=0.3, fill=fb)
    # lid seated (inner top on the rim)
    lt0 = H
    v.rect(-B - (G.LID_IN[0] - G.BASE_WRAPPED[0]) / 2 - B - G.WRAP_T, lt0, G.LID_OUT[0], B, stroke=BLACK, width=0.3, fill=fb)
    lx0 = -(G.LID_IN[0] - G.BASE_IN[0]) / 2 - B
    lx1 = G.BASE_IN[0] + (G.LID_IN[0] - G.BASE_IN[0]) / 2
    v.rect(lx0, lt0 + B - G.LID_DEPTH, B, G.LID_DEPTH - B, stroke=BLACK, width=0.3, fill=fb)
    v.rect(lx1, lt0 + B - G.LID_DEPTH, B, G.LID_DEPTH - B, stroke=BLACK, width=0.3, fill=fb)
    # insert layers with cavity gaps along the cut line
    x0 = IX
    cx = G.ROUND_C[0]
    rx0, rx1 = IX + cx - G.ROUND_R, IX + cx + G.ROUND_R
    sx0, sx1 = IX + G.STAND_X0, IX + G.STAND_X0 + G.STAND_SLOT[0]
    kx0, kx1 = IX + G.CARD_X0, IX + G.CARD_X0 + G.CARD_POCKET
    z = Z_INS1
    for name, t, _ in G.LAYERS:
        z0 = z - t
        if name == "A":
            spans = [(x0, sx0), (sx1, rx0), (rx1, x0 + G.INS_W)]
        elif name in ("B", "C"):
            spans = [(x0, sx0), (sx1, kx0), (kx1, x0 + G.INS_W)] if name == "B" else [(x0, sx0), (sx1, x0 + G.INS_W)]
        else:
            spans = [(x0, x0 + G.INS_W)]
        for a, b in spans:
            v.rect(a, z0, b - a, t, stroke=BLACK, width=0.3, fill=IVORY if customer else (0.97, 0.95, 0.88))
        z = z0
    # contents
    v.rect(sx0 + G.CAV_PLAY, Z_INS1 - G.STAND_DEPTH, G.STAND[1], G.STAND[2], stroke=BLACK, width=0.3, fill=STAND_C)
    card_z = Z_INS1 - G.CARD_DEPTH
    v.rect(IX + cx - G.CARD[0] / 2, card_z, G.CARD[0], G.CARD[2], stroke=BLACK, width=0.3, fill=CARD_C)
    floor_z = Z_INS1 - G.MALA_RECESS_DEPTH
    for bx in (rx0 + 6.5, rx1 - 6.5, rx0 + 15.5, rx1 - 15.5):
        v.circle((bx, floor_z + 4.0), 4.0, stroke=BLACK, width=0.25, fill=BEAD_C)
    v.rect((G.BASE_IN[0] - G.PORTRAIT[0]) / 2, Z_INS1, G.PORTRAIT[0], G.PORTRAIT[2], stroke=BLACK, width=0.3, fill=PORT_C)
    v.rect((G.BASE_IN[0] - G.BOOKLET[0]) / 2, Z_PORT1, G.BOOKLET[0], G.BOOKLET[2], stroke=BLACK, width=0.3, fill=BOOK_C)
    return dict(sx0=sx0, sx1=sx1, rx0=rx0, rx1=rx1, kx0=kx0, kx1=kx1)


# =====================================================================
#  ASSEMBLY DRAWING  (A3 landscape, vector, 1:1)
# =====================================================================
def assembly(path):
    W, H = 420, 297
    c = canvas.Canvas(path, pagesize=(W * mm, H * mm))
    c.setTitle(f"{ORDER} assembly drawing {VER}")
    # frame
    c.setLineWidth(0.8); c.rect(8 * mm, 8 * mm, (W - 16) * mm, (H - 16) * mm)
    # ---- top view 1:1 ----
    v = View(c, 34, 100, 1.0)
    iv = top_view(v, customer=False)
    v.text(0, G.BASE_IN[1] + 15, "TOP VIEW · base with EVA insert, lid off, portrait lifted · 1:1", size=9, font="Sans-B")
    v.dim_h(-G.BOARD, G.BASE_OUT[0] - G.BOARD, G.BASE_IN[1] + G.BOARD, G.BASE_IN[1] + 9, f"base outside {G.BASE_OUT[0]:.1f} (board)")
    v.dim_v(-G.BOARD, G.BASE_OUT[1] - G.BOARD, -G.BOARD, -11, f"{G.BASE_OUT[1]:.1f}")
    v.dim_h(0, G.BASE_IN[0], -G.BOARD, -8, f"inside {G.BASE_IN[0]:.1f} · insert {G.INS_W:.1f}")
    v.dim_v(0, G.BASE_IN[1], G.BASE_IN[0] + G.BOARD, G.BASE_IN[0] + 10, f"inside {G.BASE_IN[1]:.1f} · insert {G.INS_D:.1f}")
    cx, cy = G.ROUND_C
    iv.leader((cx + G.ROUND_R * 0.6, cy + G.ROUND_R * 0.8), (cx + 30, G.INS_D + 4), f"mala recess Ø{2 * G.ROUND_R:.2f} · depth {G.MALA_RECESS_DEPTH:.1f}")
    iv.leader((G.CARD_X0 + G.CARD_POCKET - 4, G.CARD_Y0 + G.CARD_POCKET - 4), (cx + 34, cy + 22),
              f"card pocket {G.CARD_POCKET:.1f} sq · depth {G.CARD_DEPTH:.1f}")
    iv.leader((cx, G.CARD_Y0 - G.CARD_NOTCH_R + 1), (cx + 22, G.CARD_Y0 - 22), f"card finger notch R{G.CARD_NOTCH_R:.0f} · depth {G.NOTCH_DEPTH_CARD:.1f}")
    iv.leader((G.STAND_X0 + G.STAND_SLOT[0] / 2, G.STAND_Y0 + G.STAND_SLOT[1] - 8), (G.STAND_X0 + 46, G.STAND_Y0 + G.STAND_SLOT[1] + 12),
              f"stand slot {G.STAND_SLOT[0]:.1f} x {G.STAND_SLOT[1]:.1f} · depth {G.STAND_DEPTH:.1f}")
    iv.leader((G.STAND_X0 + G.STAND_SLOT[0] / 2, G.STAND_Y0 - G.STAND_NOTCH_R + 2), (G.STAND_X0 + 46, G.STAND_Y0 - 14),
              f"finger notch R{G.STAND_NOTCH_R} · depth {G.STAND_DEPTH:.1f}")
    iv.leader((G.THUMB_C[0] + 6, G.THUMB_R - 4), (G.THUMB_C[0] + 50, 6), f"portrait thumb notch R{G.THUMB_R:.0f} · depth {G.THUMB_DEPTH:.0f}")
    iv.dim_h(0, G.STAND_X0, G.STAND_Y0 + G.STAND_SLOT[1] + 3, G.STAND_Y0 + G.STAND_SLOT[1] + 3, f"{G.STAND_X0:.0f}")
    iv.dim_h(cx + G.ROUND_R, G.INS_W, cy, cy, f"{G.INS_W - cx - G.ROUND_R:.0f}")
    iv.text(cx, cy - 3, f"centre {cx:.2f}, {cy:.2f}", size=5.5, color=BLUE, anchor="c")
    iv.text(cx, cy - 7.5, "(from insert front-left)", size=5, color=BLUE, anchor="c")
    v.text(G.BASE_IN[0] / 2, G.BASE_IN[1] - 2.2, "blue dashed = portrait 203.2 x 152.4 resting on the insert top (= the ledge)", size=5.5, color=(0.2, 0.4, 0.8), anchor="c")
    # section marker
    yA = IY + cy
    v.line((-14, yA), (-4, yA), stroke=RED, width=0.8); v.line((G.BASE_IN[0] + 4, yA), (G.BASE_IN[0] + 6, yA), stroke=RED, width=0.8)
    v.text(-16, yA - 1, "A", size=9, font="Sans-B", color=RED, anchor="r"); v.text(G.BASE_IN[0] + 8, yA - 1, "A", size=9, font="Sans-B", color=RED)
    # ---- section A-A 1:1 ----
    s = View(c, 34, 22, 1.0)
    xs = section(s, customer=False)
    s.text(0, G.BASE_IN[2] + 11, "SECTION A-A · lid seated · 1:1", size=9, font="Sans-B")
    s.dim_v(0, G.BASE_IN[2], G.BASE_IN[0] + G.BOARD, G.BASE_IN[0] + 12, f"inside {G.BASE_IN[2]:.1f}")
    s.dim_v(-G.BOARD, G.BASE_IN[2], -G.BOARD - 5.2, -16, f"base {G.BASE_OUT[2]:.1f}")
    s.dim_v(Z_INS0, Z_INS1, IX + G.INS_W, G.BASE_IN[0] + 22, f"insert {G.INS_H:.0f}")
    s.dim_v(G.BASE_IN[2] + G.BOARD - G.LID_DEPTH, G.BASE_IN[2] + G.BOARD, G.BASE_IN[0] + 8, G.BASE_IN[0] + 32, f"lid {G.LID_DEPTH:.0f}")
    s.dim_v(Z_INS1 - G.STAND_DEPTH, Z_INS1, xs["sx0"], xs["sx0"] - 4, f"{G.STAND_DEPTH:.0f}")
    s.dim_v(Z_INS1 - G.MALA_RECESS_DEPTH, Z_INS1, xs["rx0"] + 2, xs["rx0"] + 2, f"{G.MALA_RECESS_DEPTH:.0f}")
    s.dim_v(Z_INS1 - G.CARD_DEPTH, Z_INS1, xs["kx1"] - 2, xs["kx1"] - 2, f"{G.CARD_DEPTH:.1f}")
    z = Z_INS1
    for name, t, _ in G.LAYERS:
        s.text(IX + 2, z - t / 2 - 1.2, f"{name} {t:g}", size=5.5, color=GREY)
        z -= t
    s.leader((G.BASE_IN[0] / 2 + 70, Z_PORT1 - 1), (G.BASE_IN[0] / 2 + 80, Z_BOOK1 + 14), f"portrait {G.PORTRAIT[2]:.2f} on insert top; booklet {G.BOOKLET[2]} on portrait; {G.BASE_IN[2] - (Z_BOOK1):.1f} headroom")
    # ---- right column: lid 1:2 ----
    lv = View(c, 272, 186, 0.5)
    LL, LW = G.LID_OUT[0], G.LID_OUT[1]
    lv.rect(0, 0, LL, LW, stroke=BLACK, width=0.6)
    X0, Y0, X1, Y1 = WM["bbox"]
    wm_h = G.WORDMARK_W * (Y1 - Y0) / (X1 - X0)
    wordmark_paths(c, WM, lv.ox + (LL / 2 - G.WORDMARK_W / 2) * 0.5, lv.oy + (LW / 2 - wm_h / 2) * 0.5, G.WORDMARK_W * 0.5)
    lv.text(0, LW + 8, "LID TOP · 1:2", size=9, font="Sans-B")
    lv.dim_h(0, LL, 0, -10, f"{LL:.1f}")
    lv.dim_v(0, LW, LL, LL + 14, f"{LW:.1f}")
    lv.text(LL / 2, LW / 2 - 16, f"blind deboss {G.WORDMARK_W:.1f} x {wm_h:.1f}, centred (file 06)", size=6, color=BLUE, anchor="c")
    lv.text(LL / 2, LW / 2 - 26, "position TBC: client's hand-made belly band", size=6, color=RED, anchor="c")
    # ---- spec table ----
    c.setFont("Sans-B", 9); c.setFillColorRGB(0, 0, 0)
    tx, ty = 262 * mm, 168 * mm
    c.drawString(tx, ty, "PARTS AND MATERIALS")
    rows = [
        ("01 base board", f"greyboard 2.0 mm · outside {G.BASE_OUT[0]:.0f} x {G.BASE_OUT[1]:.0f} x {G.BASE_OUT[2]:.1f}"),
        ("02 base wrap", f"black uncoated, no print · turn-in {G.TURN_IN_BASE:.0f}"),
        ("03 base liners", "ivory uncoated · wall strip + floor pad"),
        ("04 lid board", f"greyboard 2.0 mm · outside {G.LID_OUT[0]:.0f} x {G.LID_OUT[1]:.0f} x {G.LID_OUT[2]:.0f}"),
        ("05 lid wrap", f"black uncoated · turn-in {G.TURN_IN_LID:.0f} (full inner wall)"),
        ("06 lid deboss", "blind, wrap debossed flat before wrapping"),
        ("07 lid liner", "ivory uncoated · top pad"),
        ("08-11 insert", f"ivory EVA, velvet top · A13 + B3.5 + C3.5 + D17 = {G.INS_H:.0f}"),
    ]
    c.setFont("Sans", 7)
    for i, (a, b) in enumerate(rows):
        c.drawString(tx, ty - (7 + i * 4.6) * mm, a)
        c.drawString(tx + 26 * mm, ty - (7 + i * 4.6) * mm, b)
    ty2 = ty - 48 * mm
    c.setFont("Sans-B", 9); c.drawString(tx, ty2, "FIT AND TOLERANCES")
    fits = [
        f"Lid inside = wrapped base outside + {G.LID_CLEAR} mm ({G.LID_CLEAR / 2} per side). Lid lifts off with slight air drag.",
        f"Insert = lined interior - 0.2 per side. Glue insert to floor.",
        f"Portrait 203.2 x 152.4 has ~3 mm play per side to the lined wall.",
        f"Cavities +{G.CAV_PLAY} per side over the part. Cut tolerance +/-0.3, depths +/-0.3.",
        "Round recess: mala lies free (no channel). Size = client spec.",
        "Inside corners of pockets may have R1 from the cutter.",
        "All EVA cuts are THROUGH each layer; depth comes from lamination.",
        "Ivory EVA: cut walls must stay ivory (no black/grey core).",
    ]
    c.setFont("Sans", 6.8)
    for i, t in enumerate(fits):
        c.drawString(tx, ty2 - (6 + i * 4.2) * mm, t)
    # title block
    c.setLineWidth(0.6)
    c.rect(292 * mm, 12 * mm, 120 * mm, 34 * mm)
    c.setFont("Sans-B", 9.5); c.drawString(295 * mm, 39 * mm, f"{ORDER} · two-piece rigid box + EVA insert")
    c.setFont("Sans", 6.3)
    c.drawString(295 * mm, 33 * mm, f"Assembly drawing {VER} · 20 Nov 2026 · mm · print A3 at 100%: views 1:1")
    c.drawString(295 * mm, 28.5 * mm, "Sample (prototype) first. Separations 01-11 in /separations (PDF + DXF, 1:1).")
    c.drawString(295 * mm, 24 * mm, "TBC by client: mala bead size, card 2.25 vs 2.5 in, belly band position.")
    c.drawString(295 * mm, 19.5 * mm, "Print Peppermint Production")
    c.showPage(); c.save()


# =====================================================================
#  CUSTOMER PROOF (vector draft -> rasterised by the caller)
# =====================================================================
def proof(path):
    W, H = 279.4, 215.9   # US letter landscape
    c = canvas.Canvas(path, pagesize=(W * mm, H * mm))
    c.setTitle("evanima box proof v1")
    # ---------- page 1: actual-size top view ----------
    c.setFont("Sans-B", 13); c.drawString(14 * mm, (H - 16) * mm, "Your box from above · lid off, portrait lifted out · ACTUAL SIZE")
    c.setFont("Sans", 8.5)
    c.drawString(14 * mm, (H - 22) * mm, "Print this page at 100% (no 'fit to page') and lay your stand, card and mala on it to check the fit.")
    v = View(c, (W - G.BASE_OUT[0]) / 2 + G.BOARD, 26, 1.0)
    iv = top_view(v, customer=True)
    cx, cy = G.ROUND_C
    def marker(x, y, n):
        px, py = iv.P(x, y)
        c.saveState(); c.setFillColorRGB(0.75, 0.1, 0.15); c.circle(px, py, 2.6 * mm, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); c.setFont("Sans-B", 8); c.drawCentredString(px, py - 1.0 * mm, str(n)); c.restoreState()
    marker(G.STAND_X0 + G.STAND_SLOT[0] / 2, G.STAND_Y0 + G.STAND_SLOT[1] / 2, 1)
    marker(cx, cy + G.ROUND_R - 6.5, 2)
    marker(cx, cy, 3)
    marker(G.THUMB_C[0], 7.5, 4)
    v.text(G.BASE_IN[0] / 2, G.BASE_IN[1] - 3.5, "dashed line = your 8 x 6 in portrait resting on top", size=6.5, color=(0.35, 0.35, 0.35), anchor="c", font="Cond")
    c.setFont("Sans", 7.5); c.setFillColorRGB(0, 0, 0)
    c.drawString(14 * mm, 19.5 * mm, "1  Portrait stand lying flat, 4 x 1.5 x 0.75 in, finger notch at the front     2  Mala lies free in one round recess, 4.75 in across, 1/2 in deep")
    c.drawString(14 * mm, 15.5 * mm, "3  Card in a shallow square pocket (2.25 in, 1/8 in thick), finger notch     4  Thumb notch: the portrait rests on the insert top, lift it here")
    c.setFont("Sans", 7.5); c.setFillColorRGB(0.35, 0.35, 0.35)
    c.drawString(14 * mm, 9 * mm, f"Box inside {G.BASE_IN[0] / IN:.2f} x {G.BASE_IN[1] / IN:.2f} in · black outside, ivory inside · ivory velvet-finish EVA insert · proof v1 · 20 Nov 2026")
    c.drawRightString((W - 14) * mm, 9 * mm, f"{ORDER}")
    c.showPage()
    # ---------- page 2: side cut + lid + materials ----------
    c.setFont("Sans-B", 13); c.setFillColorRGB(0, 0, 0)
    c.drawString(14 * mm, (H - 16) * mm, "Cut through the middle · lid on")
    s = View(c, (W - G.LID_OUT[0]) / 2 + 3, 142, 1.0)
    section(s, customer=True)
    c.setFont("Sans", 7.5); c.setFillColorRGB(0, 0, 0)
    c.drawCentredString(W / 2 * mm, 132 * mm, f"Booklet on the portrait · portrait on the insert top (the ledge) · insert {G.INS_H / IN:.2f} in tall · box {G.BASE_OUT[2] / IN:.2f} in tall, lid {G.LID_DEPTH / IN:.2f} in deep")
    lv = View(c, 18, 30, 0.5)
    LL, LW = G.LID_OUT[0], G.LID_OUT[1]
    lv.rect(0, 0, LL, LW, stroke=BLACK, width=0.6, fill=WRAP_C)
    X0, Y0, X1, Y1 = WM["bbox"]
    wm_h = G.WORDMARK_W * (Y1 - Y0) / (X1 - X0)
    bx_, by_ = lv.ox + (LL / 2 - G.WORDMARK_W / 2) * 0.5, lv.oy + (LW / 2 - wm_h / 2) * 0.5
    wordmark_paths(c, WM, bx_ + 0.12, by_ - 0.12, G.WORDMARK_W * 0.5, fill=(0.38, 0.38, 0.38))
    wordmark_paths(c, WM, bx_, by_, G.WORDMARK_W * 0.5, fill=(0.03, 0.03, 0.03))
    c.setFont("Sans-B", 9); c.setFillColorRGB(0, 0, 0)
    c.drawString(18 * mm, (30 + LW * 0.5 + 4) * mm, "Lid from above (half size)")
    c.setFont("Sans", 7)
    c.drawString(18 * mm, 24 * mm, f"Lid {LL / IN:.2f} x {LW / IN:.2f} in · evanima blind debossed, {G.WORDMARK_W / IN:.0f} in wide, centred")
    c.drawString(18 * mm, 20.5 * mm, "We'll move it clear of your belly band once we know where the band sits.")
    ph = ImageReader("/mnt/user-data/uploads/3aa1194d-image.jpg")
    pw, phh = ph.getSize()
    tw = 46
    th = tw * phh / pw
    c.drawImage(ph, 140 * mm, 30 * mm, tw * mm, th * mm)
    c.setFont("Sans-B", 9); c.drawString(140 * mm, (30 + th + 4) * mm, "Insert material")
    c.setFont("Sans", 7); c.drawString(140 * mm, 24 * mm, "Ivory EVA, soft velvet finish.")
    c.drawString(140 * mm, 20.5 * mm, "Cut walls stay ivory.")
    # questions
    qx = 198
    c.setFont("Sans-B", 9); c.drawString(qx * mm, 112 * mm, "Please confirm")
    qs = ["1. Mala: largest bead size and", "    height when coiled (we've", "    planned 1/2 in deep)",
          "2. Card: 2.25 x 2.25 in, 1/8 in", "    thick? (sketch says 2.5 in)",
          "3. Portrait: 1/8 in including", "    the mounted print?",
          "4. Belly band: width and where", "    it sits on the lid",
          "5. Ivory EVA OK for the sample?"]
    c.setFont("Sans", 7.5)
    for i, t in enumerate(qs):
        c.drawString(qx * mm, (105 - i * 5.2) * mm, t)
    c.setFont("Sans", 7.5); c.setFillColorRGB(0.35, 0.35, 0.35)
    c.drawString(14 * mm, 9 * mm, "Structure proof v1 · nothing is cut until you approve · 20 Nov 2026")
    c.drawRightString((W - 14) * mm, 9 * mm, f"{ORDER}")
    c.showPage(); c.save()


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "previews"), exist_ok=True)
    assembly(os.path.join(OUT, "previews", f"{ORDER}-assembly-drawing-{VER}.pdf"))
    os.makedirs(PROOF_DIR, exist_ok=True)
    proof(os.path.join(PROOF_DIR, "proof_vector.pdf"))
    print("ok")
