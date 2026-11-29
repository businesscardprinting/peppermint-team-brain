"""PP-2026-1156 · two-piece rigid box + ivory EVA insert · single source of geometry (mm).

Coordinate convention: x to the right (box length), y away from the viewer (box depth),
origin at the front-left corner of the part. Front = the long side facing the user.
All values in millimetres. Change a number here and every file regenerates.
"""
import math
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union

IN = 25.4

# ---------------- contents (customer pieces) ----------------
PORTRAIT = (8 * IN, 6 * IN, 0.125 * IN)        # 203.2 x 152.4 x 3.175 (backing + mounted print)
BOOKLET = (5.5 * IN, 5.5 * IN, 2.5)             # loose on top of the portrait
STAND = (4 * IN, 1.5 * IN, 0.75 * IN)           # lying flat: 101.6 x 38.1 x 19.05
CARD = (2.25 * IN, 2.25 * IN, 0.125 * IN)       # 57.15 sq x 3.175 (TBC: sketch says 2.5 in)
MALA_RECESS_D = 4.75 * IN                       # 120.65 round recess, mala lies free
MALA_RECESS_DEPTH = 13.0                        # ~1/2 in (TBC: bead size)

# ---------------- materials ----------------
BOARD = 2.0          # greyboard caliper (~1200 gsm)
WRAP_T = 0.2         # wrap paper + glue allowance per side
TURN_IN_BASE = 15.0
TURN_IN_LID = 20.0   # = full inner lid wall, so no raw board shows inside the lid
LID_CLEAR = 1.6      # total clearance lid inner vs wrapped base outer (0.8 per side)

# ---------------- base ----------------
PORTRAIT_PLAY = 0.125 * IN                      # 1/8 in wiggle per side around the portrait
BASE_IN = (210.0, 159.0, 44.5)                  # inside, board to board
BASE_OUT = (BASE_IN[0] + 2 * BOARD, BASE_IN[1] + 2 * BOARD, BASE_IN[2] + BOARD)   # 214 x 163 x 46.5
BASE_WRAPPED = (BASE_OUT[0] + 2 * WRAP_T, BASE_OUT[1] + 2 * WRAP_T)               # 214.4 x 163.4

# ---------------- lid ----------------
LID_DEPTH = 22.0                                # outer, including top board
LID_IN = (BASE_WRAPPED[0] + LID_CLEAR, BASE_WRAPPED[1] + LID_CLEAR)              # 216.0 x 165.0
LID_OUT = (LID_IN[0] + 2 * BOARD, LID_IN[1] + 2 * BOARD, LID_DEPTH)              # 220 x 169 x 22

# ---------------- liners (ivory) ----------------
LINER_T = 0.3
BASE_LINER_WALL = (2 * (BASE_IN[0] + BASE_IN[1]) + 10.0, BASE_IN[2] - 1.0)     # strip, 10 mm overlap, stops 1 mm below rim
BASE_LINER_FLOOR = (BASE_IN[0] - 1.0, BASE_IN[1] - 1.0)
LID_LINER_TOP = (LID_IN[0] - 1.0, LID_IN[1] - 1.0)

# ---------------- EVA insert ----------------
INS_CLEAR = 0.3                                 # per side, insert to lined wall
INS_W = BASE_IN[0] - 2 * LINER_T - 2 * INS_CLEAR   # ~208.8 -> round to 209.0 below
INS_W = 209.0
INS_D = 158.0
FLOOR_PAD = LINER_T
STACK_ABOVE = PORTRAIT[2] + BOOKLET[2]          # 5.675
HEADROOM = 1.5
INS_H = 37.0                                    # = 44.5 - 0.3 - 5.675 - 1.5 (rounded)

LAYERS = [  # top to bottom
    ("A", 13.0, "top layer, velvet face up: round mala recess, stand slot, portrait thumb notch"),
    ("B", 3.5, "card pocket floor level, stand slot, card finger notch"),
    ("C", 3.5, "stand slot, card finger notch"),
    ("D", 17.0, "solid base"),
]
assert abs(sum(t for _, t, _ in LAYERS) - INS_H) < 1e-6

CAV_PLAY = 0.5      # per side for stand slot and card pocket (EVA hugs slightly)
STAND_SLOT = (STAND[1] + 2 * CAV_PLAY, STAND[0] + 2 * CAV_PLAY)     # x-size 39.1, y-size 102.6 (stand long axis front-to-back)
STAND_X0 = 14.0
STAND_Y0 = (INS_D - STAND_SLOT[1]) / 2
STAND_NOTCH_R = 12.5
STAND_DEPTH = 20.0

ROUND_R = MALA_RECESS_D / 2
ROUND_C = (INS_W - 14.0 - ROUND_R, INS_D / 2)

CARD_POCKET = CARD[0] + 2 * CAV_PLAY - 0.1      # 58.2 (TBC card size)
CARD_POCKET = 58.2
CARD_X0 = ROUND_C[0] - CARD_POCKET / 2
CARD_Y0 = ROUND_C[1] - CARD_POCKET / 2
CARD_NOTCH_R = 10.0
CARD_DEPTH = MALA_RECESS_DEPTH + 3.5             # 16.5 from top: card sits ~0.3 below the round floor
NOTCH_DEPTH_CARD = MALA_RECESS_DEPTH + 7.0      # 20.0

THUMB_R = 15.0
THUMB_C = (INS_W / 2, 0.0)
THUMB_DEPTH = 13.0


def bulge_poly(verts):
    """verts: list of (x, y, bulge). Returns dense point list for drawing (arcs sampled)."""
    pts = []
    n = len(verts)
    for i in range(n):
        x0, y0, b = verts[i]
        x1, y1, _ = verts[(i + 1) % n]
        pts.append((x0, y0))
        if abs(b) > 1e-9:
            theta = 4 * math.atan(b)
            chord = math.hypot(x1 - x0, y1 - y0)
            r = chord / (2 * math.sin(theta / 2))
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            d = math.sqrt(max(r * r - (chord / 2) ** 2, 0))
            ux, uy = (x1 - x0) / chord, (y1 - y0) / chord
            # centre lies to the left of travel for positive bulge
            sgn = 1 if b > 0 else -1
            cx, cy = mx - sgn * uy * d, my + sgn * ux * d
            if abs(theta) > math.pi:
                cx, cy = mx + sgn * uy * d, my - sgn * ux * d
            a0 = math.atan2(y0 - cy, x0 - cx)
            steps = 48
            for k in range(1, steps):
                a = a0 + theta * k / steps
                pts.append((cx + abs(r) * math.cos(a), cy + abs(r) * math.sin(a)))
    return pts


def rect(x0, y0, w, h):
    return [(x0, y0, 0), (x0 + w, y0, 0), (x0 + w, y0 + h, 0), (x0, y0 + h, 0)]


def rect_notch_bottom(x0, y0, w, h, nx, r, inward):
    """Rectangle with a semicircle notch on its bottom edge centred at x=nx.
    inward=True: notch bites into the rectangle (outline of a solid part).
    inward=False: notch bulges out of the rectangle (outline of a cut-out pocket)."""
    b = -1.0 if inward else 1.0
    return [(x0, y0, 0), (nx - r, y0, b), (nx + r, y0, 0), (x0 + w, y0, 0), (x0 + w, y0 + h, 0), (x0, y0 + h, 0)]


def d_shape_down(cx, y, r):
    """Closed half-disc hanging below the line y (for a notch cut in a lower layer)."""
    return [(cx - r, y, 1.0), (cx + r, y, 0)]


# ---- EVA layer entity lists: each entity = ('poly', verts_with_bulge, layer) | ('circle', (cx,cy), r, layer)
def stand_cut():
    return ("poly", rect_notch_bottom(STAND_X0, STAND_Y0, STAND_SLOT[0], STAND_SLOT[1],
                                      STAND_X0 + STAND_SLOT[0] / 2, STAND_NOTCH_R, inward=False), "CUT")


def eva_layer(name):
    ents = []
    if name == "A":
        ents.append(("poly", rect_notch_bottom(0, 0, INS_W, INS_D, THUMB_C[0], THUMB_R, inward=True), "CUT"))
        ents.append(("circle", ROUND_C, ROUND_R, "CUT"))
        ents.append(stand_cut())
    else:
        ents.append(("poly", rect(0, 0, INS_W, INS_D), "CUT"))
        if name in ("B", "C"):
            ents.append(stand_cut())
        if name == "B":
            ents.append(("poly", rect_notch_bottom(CARD_X0, CARD_Y0, CARD_POCKET, CARD_POCKET,
                                                   ROUND_C[0], CARD_NOTCH_R, inward=False), "CUT"))
        if name == "C":
            ents.append(("poly", d_shape_down(ROUND_C[0], CARD_Y0, CARD_NOTCH_R), "CUT"))
    return ents


# ---------------- board blanks & wraps (shapely for outlines) ----------------
def cross_blank(L, W, H):
    """Board blank: floor/top panel L x W with four walls of height H. Corners stayed with tape."""
    g = unary_union([sbox(0, 0, L, W), sbox(0, -H, L, 0), sbox(0, W, L, W + H),
                     sbox(-H, 0, 0, W), sbox(L, 0, L + H, W)])
    creases = [((0, 0), (L, 0)), ((0, W), (L, W)), ((0, 0), (0, W)), ((L, 0), (L, W))]
    return g, creases


def wrap_blank(L, W, H, T, tab=15.0, edge=2.0):
    """Wrap paper for a set-up box. Long walls (front/back) carry corner tabs that wrap onto the
    short walls; short walls are 2 mm oversize to cover the board edges at the corners."""
    parts = [sbox(0, 0, L, W)]
    # front/back walls + turn-in
    parts += [sbox(0, -H - T, L, 0), sbox(0, W, L, W + H + T)]
    # short walls (oversize by `edge`) + turn-in
    parts += [sbox(-H, -edge, 0, W + edge), sbox(-H - T, 0, -H, W),
              sbox(L, -edge, L + H, W + edge), sbox(L + H, 0, L + H + T, W)]
    # corner tabs on front/back walls, chamfered 45 deg at both ends
    c = 3.0
    ch = min(tab * 0.6, (H - 2 * c) / 3)   # 45-deg-ish chamfer that stays valid on shallow lids
    for (x0, x1, sx) in ((-tab, 0, -1), (L, L + tab, 1)):
        for (y0, y1) in ((-H, 0), (W, W + H)):
            if sx < 0:
                poly = Polygon([(x1, y0 + c), (x0, y0 + c + ch), (x0, y1 - c - ch), (x1, y1 - c)])
            else:
                poly = Polygon([(x0, y0 + c), (x1, y0 + c + ch), (x1, y1 - c - ch), (x0, y1 - c)])
            parts.append(poly)
    g = unary_union(parts)
    creases = [((0, 0), (L, 0)), ((0, W), (L, W)), ((0, 0), (0, W)), ((L, 0), (L, W)),
               ((0, -H), (L, -H)), ((0, W + H), (L, W + H)), ((-H, 0), (-H, W)), ((L + H, 0), (L + H, W)),
               ((0, -H), (0, 0)), ((L, -H), (L, 0)), ((0, W), (0, W + H)), ((L, W), (L, W + H))]
    return g, creases


def base_board():
    return cross_blank(BASE_OUT[0], BASE_OUT[1], BASE_OUT[2])


def lid_board():
    return cross_blank(LID_OUT[0], LID_OUT[1], LID_OUT[2])


def base_wrap():
    return wrap_blank(BASE_OUT[0], BASE_OUT[1], BASE_OUT[2], TURN_IN_BASE)


def lid_wrap():
    return wrap_blank(LID_OUT[0], LID_OUT[1], LID_OUT[2], TURN_IN_LID)


WORDMARK_W = 3.0 * IN   # 76.2 mm, centred on lid top (TBC: belly band position)


def summary():
    return {
        "base_inside": BASE_IN, "base_outside_board": BASE_OUT, "base_outside_wrapped": BASE_WRAPPED,
        "lid_inside": LID_IN, "lid_outside": LID_OUT, "insert": (INS_W, INS_D, INS_H),
        "stand_slot": STAND_SLOT, "stand_slot_origin": (STAND_X0, STAND_Y0),
        "round_centre": ROUND_C, "round_d": 2 * ROUND_R, "card_pocket": CARD_POCKET,
        "card_pocket_origin": (CARD_X0, CARD_Y0),
    }


if __name__ == "__main__":
    import pprint
    pprint.pprint(summary())
    # clearance checks
    rx0 = ROUND_C[0] - ROUND_R
    print("wall stand->round", rx0 - (STAND_X0 + STAND_SLOT[0]))
    print("wall round->right", INS_W - (ROUND_C[0] + ROUND_R))
    print("wall round->front", ROUND_C[1] - ROUND_R, " back", INS_D - ROUND_C[1] - ROUND_R)
    dist = math.hypot(ROUND_C[0] - THUMB_C[0], ROUND_C[1] - THUMB_C[1]) - ROUND_R - THUMB_R
    print("wall thumb notch->round", dist)
    print("wall stand notch->front", STAND_Y0 - STAND_NOTCH_R)
    print("card notch inside round floor:", CARD_Y0 - CARD_NOTCH_R, ">", ROUND_C[1] - ROUND_R)
    top = FLOOR_PAD + INS_H + STACK_ABOVE
    print("booklet top above floor", top, "rim", BASE_IN[2], "headroom", BASE_IN[2] - top)
    print("stand top below insert top", STAND_DEPTH - STAND[2])
    print("portrait gap per side x/y", (BASE_IN[0] - 2 * LINER_T - PORTRAIT[0]) / 2, (BASE_IN[1] - 2 * LINER_T - PORTRAIT[1]) / 2)
    print("insert gap per side x/y", (BASE_IN[0] - 2 * LINER_T - INS_W) / 2, (BASE_IN[1] - 2 * LINER_T - INS_D) / 2)
    print("lid clearance per side", (LID_IN[0] - BASE_WRAPPED[0]) / 2)
    print("outer box (lid on)", LID_OUT[0] + 2 * WRAP_T, LID_OUT[1] + 2 * WRAP_T, BASE_OUT[2] + WRAP_T, "mm =",
          [round(v / IN, 2) for v in (LID_OUT[0], LID_OUT[1], BASE_OUT[2])], "in")
