#!/usr/bin/env python3
"""PP-2026-0768 BACK deboss v04: ONE continuous Serpentine (crinkle-crankle) Wall in gentle perspective.
The wall is modelled in 3D: a plan curve that runs from near-left to far-right with a sinusoidal in-and-out
(the serpentine), constant wall height, coping band on top, brick courses at fixed heights and head joints
spaced along the wall's own arc length (so where the wall turns away, the joints crowd naturally).
Projected with a simple pinhole camera, then every centerline is stroked at 0.55 mm.
Detail control for the press: course lines are only drawn while their projected spacing is >= COURSE_MIN
(far end merges every other course), head joints closer than JOINT_MIN along a course are merged."""
import math, numpy as np
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

W, H = 88.9, 50.8
BL = 25.4 / 16
L = 0.55
SAFE = 3.2
CL = SAFE + L / 2 + 0.06

# ---- wall model (screen space with a perspective scale; world wall height = 1)
X0, X1 = 6.9, 82.4    # near end / far end screen x (mm)
YH = 14.45            # horizon (screen mm)
YBOT_MAX = 46.75      # lowest point of the wall bottom (mm); trim-safe limit is 47.6 - 0.275
CAM = 2.70            # eye height in wall heights
SFAR = 0.55           # perspective scale at the far end (near end = 1)
AMP = 0.115           # serpentine: scale swing as the wall bows toward / away from the viewer
WAVES = 2.25          # waves along the wall
PHASE = 0.0
TURN = 1.15           # how strongly the turning-away faces foreshorten the bricks (plan slope gain)
COP = 0.12            # coping thickness (world)
NC = int(__import__('os').environ.get('NC', 4))                # brick courses below the coping (near end)
BRICK = float(__import__('os').environ.get('BRICK', 5.2))         # brick length (mm on screen at scale 1, wall square to the viewer)
COURSE_MIN = float(__import__('os').environ.get('COURSE_MIN', 1.25))     # min projected spacing (centre to centre, mm) to keep every course line
JOINT_MIN = float(__import__('os').environ.get('JOINT_MIN', 2.3))      # min projected distance between head joints along a course (mm)
STAG_MIN = 1.30        # min offset between joints in neighbouring courses (mm)
END_CLEAR = 1.25      # keep head joints this far from the wall ends / zone break (mm)
COP_MIN = 1.20        # coping band never thinner than this on screen (centre to centre)
OVH_N, OVH_F = 0.70, 0.45   # coping overhang past the wall ends (mm)

def plan(n=3000):
    u = np.linspace(0, 1, n)
    k = 1 / SFAR - 1
    slin = 1 / (1 + k * u)
    ph = 2 * math.pi * WAVES * u + PHASE
    sc = slin * (1 + AMP * np.sin(ph))
    x = np.concatenate([[0], np.cumsum(0.5 * (sc[1:] + sc[:-1]) * np.diff(u))])
    x = X0 + (X1 - X0) * x / x[-1]
    # plan slope of the serpentine (d depth / d run); world arc length grows where the wall turns away
    slope = TURN * np.cos(ph)
    dsig = np.sqrt(1 + slope ** 2)
    # screen distance travelled per unit of wall length (bricks crowd where the wall turns)
    dxdu = np.gradient(x, u)
    s = np.concatenate([[0], np.cumsum(0.5 * (dsig[1:] + dsig[:-1]) * np.diff(u))])  # wall length (arb.)
    return u, x, sc, s, dxdu / dsig

def build():
    u, x, sc, s, rate = plan()
    FC = (YBOT_MAX - YH) / sc.max() / CAM    # screen mm per world unit at scale 1
    def line_at(Y): return np.stack([x, YH + sc * FC * (CAM - Y)], 1)
    strokes = []
    def S(tag, pts): strokes.append((tag, [tuple(map(float, p)) for p in pts]))
    top = line_at(1.0); copb = line_at(1.0 - COP); bot = line_at(0.0)
    copb[:, 1] = np.maximum(copb[:, 1], top[:, 1] + COP_MIN)
    # coping overhangs a touch at both ends (as v03)
    tl = np.vstack([[top[0, 0] - OVH_N, top[0, 1]], top, [top[-1, 0] + OVH_F, top[-1, 1]]])
    cl = np.vstack([[copb[0, 0] - OVH_N, copb[0, 1]], copb, [copb[-1, 0] + OVH_F, copb[-1, 1]]])
    S('wall-top', tl); S('wall-coping', cl); S('wall-bottom', bot)
    S('cap-near', [tl[0], cl[0]]); S('cap-far', [tl[-1], cl[-1]])
    S('wall-end-near', [copb[0], bot[0]]); S('wall-end-far', [copb[-1], bot[-1]])
    hb = 1.0 - COP
    lines = {0: bot, NC: copb}
    for k in range(1, NC): lines[k] = bot + (copb - bot) * k / NC      # courses share the band under the (clamped) coping
    sp6 = np.min([lines[k + 1][:, 1] - lines[k][:, 1] for k in range(NC)], 0)
    sp6 = np.abs(sp6)
    bad = sp6 < COURSE_MIN
    cut = int(np.argmax(bad)) if bad.any() else len(u)
    info = {'zone_cut_x': float(x[min(cut, len(u) - 1)])}
    for k in range(1, NC):
        if k % 2 == 1:
            if cut > 2: S(f'course-{k}', lines[k][:cut])
        else:
            S(f'course-{k}', lines[k])
    xcut = x[min(cut, len(u) - 1)]
    # running bond: band 0 joints every brick length along the wall; each band above takes the midpoints of the
    # band below (so joints always stagger by half a brick); joints closer than JOINT_MIN on screen are merged.
    def ok_x(xm):
        if xm - X0 < END_CLEAR or X1 - xm < END_CLEAR: return False
        if cut < len(u) and abs(xm - xcut) < END_CLEAR: return False
        return True
    def thin(svals):
        out = []; last = None
        for sv in svals:
            i = int(np.clip(np.searchsorted(s, sv), 1, len(u) - 2)); xm = x[i]
            if not ok_x(xm): continue
            if last is not None and xm - last < JOINT_MIN: continue
            out.append(sv); last = xm
        return out
    bw = BRICK / ((X1 - X0) / np.trapezoid(sc, u))
    bands = [(k, k + 1) for k in range(NC)]
    prev = thin(np.arange(0.35 * bw, s[-1], bw))
    for bi, (k0, k1) in enumerate(bands):
        if bi > 0:
            ext = [prev[0] - bw] + list(prev) + [prev[-1] + bw]
            prev = thin([0.5 * (a_ + b_) for a_, b_ in zip(ext[:-1], ext[1:])])
        for sv in prev:
            i = int(np.clip(np.searchsorted(s, sv), 1, len(u) - 2))
            S('joint', [lines[k0][i], lines[k1][i]])
    info.update(top=top, bot=bot)
    return strokes, info

CLIPBOX = box(CL, CL, W - CL, H - CL)
def outline(strk):
    geoms = []
    for tag, pts in strk:
        ls = LineString(pts).intersection(CLIPBOX)
        if ls.is_empty: continue
        geoms.append(ls.buffer(L / 2, cap_style=1, join_style=1, quad_segs=8))
    return unary_union(geoms)

def poly_to_svg_d(g):
    polys = [g] if isinstance(g, Polygon) else list(g.geoms)
    d = []
    for p in polys:
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)
            d.append('M' + 'L'.join(f'{x:.4f},{y:.4f}' for x, y in c[:-1]) + 'Z')
    return ' '.join(d)

def page(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+2*BL:.4f}mm" height="{H+2*BL:.4f}mm" '
            f'viewBox="{-BL:.4f} {-BL:.4f} {W+2*BL:.4f} {H+2*BL:.4f}">{body}</svg>')
def plate_svg(G): return page(f'<path d="{poly_to_svg_d(G)}" fill="#000000" fill-rule="evenodd"/>')

INK = None
def gap_report(strk, min_gap=0.50):
    global INK
    INK = outline(strk)
    """centerline distance check between strokes that do not touch: every pair must be >= L + min_gap apart."""
    from shapely.strtree import STRtree
    geo = [LineString(p).intersection(CLIPBOX) for _, p in strk]
    tree = STRtree(geo); bad = []
    for i, g in enumerate(geo):
        for j in tree.query(g.buffer(L + min_gap)):
            j = int(j)
            if j <= i: continue
            dd = g.distance(geo[j])
            if dd < 1e-6: continue                   # joined lines (T-junction / shared end) are one pressed line
            if dd < L + min_gap - 1e-6:
                from shapely.ops import nearest_points
                a, b = nearest_points(geo[i], geo[j]); mid = LineString([a, b]).interpolate(0.5, normalized=True)
                if INK is not None and INK.buffer(-0.02).contains(mid): continue   # both sit on one ink line (opposite sides)
                bad.append((strk[i][0], strk[j][0], round(dd - L, 3), round(mid.x, 2), round(mid.y, 2)))
    return bad

if __name__ == '__main__':
    import io, re, sys, cairosvg
    from PIL import Image
    st, info = build()
    G = outline(st)
    bad = gap_report(st)
    print('strokes', len(st), 'gaps<0.5:', len(bad), bad[:12])
    print('zone cut x', round(info['zone_cut_x'], 2))
    top = info['top']; bot = info['bot']
    print('top y range under text x[26,63]:', round(top[(top[:, 0] > 26) & (top[:, 0] < 63), 1].min(), 2))
    print('bbox', [round(v, 2) for v in G.bounds])
    svg = plate_svg(G)
    open('work/back2_v04_try.svg', 'w').write(svg)
    txt = re.search(r'<path d="([^"]+)"', open('dl/PP-2026-0768_BACK_1-LP-PANTONE-289U_v03.svg').read()).group(1)
    pxmm = 30
    s2 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{int(W*pxmm)}" height="{int(H*pxmm)}">'
          f'<rect width="{W}" height="{H}" fill="white"/><rect x="{SAFE}" y="{SAFE}" width="{W-2*SAFE}" height="{H-2*SAFE}" fill="none" stroke="#9cf" stroke-width="0.1"/>'
          f'<path d="{poly_to_svg_d(G)}" fill="#786e64" fill-rule="evenodd"/><path d="{txt}" fill="#1f2a55"/></svg>')
    Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s2.encode()))).save(sys.argv[1] if len(sys.argv) > 1 else 'work/back_v04_try.png')
