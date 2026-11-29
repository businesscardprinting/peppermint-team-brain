"""N4 Strand board - PP-2026-0781 Curtiss CC.

Gilded OSB / strand board. Elongated wood strands (1.5-6 mm long, 0.4-1.5 mm wide, overlapping,
mostly running along one board axis with plenty of strays) are laid one on top of the other
(painter's order). Each strand is gold; its outline becomes a knocked-out gap, so where a strand
covers another you see only the top strand's edge, exactly like the pressed flakes on OSB.
Wider strands carry 1-3 internal grain lines; ends are square, oblique, tapered or splintered.
A low-frequency density field makes clusters where strands are smaller, more grained and leave
small dark voids -> those patches read darker, the big-strand zones read as bright open gold.
Seeded / reproducible:  python3 gen/N4.py
"""
import sys
sys.path.insert(0, '/home/claude/cc')
sys.path.insert(0, '/home/claude/cc/gen')
import numpy as np, cv2
from cc_lib import load_mask, block, enforce, save_all, mm, PX
from N3 import noise, rank01, metrics_extra, tidy

SEED = 777
OUT = '/home/claude/cc/out/N4_strand-board'
P = dict(
    base_black=False,        # strands sit on smooth gold
    cov_range=(0.35, 1.40),   # strand coverage in the open zones -> dense clusters
    len_mm=(4.2, 0.35),      # lognormal median, sigma
    wid_mm=(1.30, 0.24),
    len_clip=(1.5, 6.0), wid_clip=(0.45, 1.6),
    grain_pitch=0.44, grain_margin=0.33,   # grain line spacing / keep-off from the strand edge (mm)
    dark_p=(0.03, 0.30), mid_p=0.25,      # chance a strand is fully hatched (open->dense zone) / has 1-2 lines
    side_vis=(0.30, 0.70),   # share of long-side edge drawn, open zone -> dense zone
    end_vis=0.92,            # end cuts are the strand-board signature: almost always drawn
    axis_deg=72, axis_share=0.6, axis_sd=18,   # board axis, share of strands near it, spread (deg)
    edge_w=0.21,             # knocked-out gap along each strand outline (mm)
    grain_w=0.20,            # grain line width (mm)
    dense_shrink=0.25,       # strands shrink by up to this fraction in dense clusters
    void_rate=0.0,           # dark sliver voids per mm^2 at full density
)
SH = 3                       # fixed-point bits for cv2 sub-pixel drawing
F = 1 << SH


def fp(pts):
    return np.round(np.asarray(pts) * F).astype(np.int32).reshape(-1, 1, 2)


def strand_polygon(rng, cx, cy, L, W, th):
    """Outline of one strand in px: slightly tapered body, wobbly sides, varied ends."""
    L, W = mm(L), mm(W)
    u = np.array([np.cos(th), np.sin(th)])
    v = np.array([-u[1], u[0]])
    taper = rng.uniform(0.75, 1.0)            # one end a touch narrower
    n = max(4, int(L / mm(0.5)))
    s = np.linspace(-L / 2, L / 2, n)
    half = W / 2 * np.interp(s, [-L / 2, L / 2], [1.0, taper])
    wob = mm(0.05) * np.cumsum(rng.normal(0, 1, n)) / np.sqrt(n)
    top = [(si, hi + wi) for si, hi, wi in zip(s, half, wob)]
    bot = [(si, -hi + wi) for si, hi, wi in zip(s[::-1], half[::-1], wob[::-1])]

    def end(sign, hw):
        kind = rng.choice(['square', 'oblique', 'taper', 'splinter'], p=[0.45, 0.32, 0.13, 0.10])
        x = sign * L / 2
        if kind == 'square':
            return [(x + sign * rng.normal(0, mm(0.05)), 0)]
        if kind == 'oblique':
            return [(x + sign * rng.uniform(-1, 1) * hw * rng.uniform(0.6, 1.4), 0)]
        if kind == 'taper':
            return [(x + sign * hw * rng.uniform(1.0, 2.2), rng.uniform(-0.3, 0.3) * hw)]
        # splinter: 2-3 teeth, each >= 0.3 mm wide so the foil can hold them
        k = int(rng.choice([2, 3])) if hw * 2 > mm(0.9) else 2
        ys = np.linspace(hw, -hw, 2 * k + 1)[1:-1] if sign > 0 else np.linspace(-hw, hw, 2 * k + 1)[1:-1]
        pts = []
        for i, yv in enumerate(ys):
            depth = mm(rng.uniform(0.25, 0.6)) if i % 2 == 0 else -mm(rng.uniform(0.0, 0.15))
            pts.append((x + sign * depth, yv))
        return pts

    hw_r, hw_l = half[-1], half[0]
    er, el = end(+1, hw_r), end(-1, hw_l)
    poly = top + er + bot + el
    poly = np.array(poly, np.float64)
    xy = poly[:, :1] * u + poly[:, 1:2] * v + [cx, cy]
    # sections (index ranges into the closed outline) so edges can be drawn partially
    n1 = len(top); n2 = n1 + len(er); n3 = n2 + len(bot); n4 = n3 + len(el)
    secs = dict(top=(0, n1 - 1), end_r=(n1 - 1, n2), bot=(n2, n3 - 1), end_l=(n3 - 1, n4))
    return xy, u, v, L, half, secs


class EdgeGuard:
    """Knows the nominal CC outline: lets us skip strand edges that would run alongside the cut
    (a gap hugging the outline chews the silhouette into a dark wedge)."""
    def __init__(self, M, near_mm=0.38, max_deg=28):
        Mu = M.astype(np.uint8)
        din = cv2.distanceTransform(Mu, cv2.DIST_L2, 5)
        dout = cv2.distanceTransform(1 - Mu, cv2.DIST_L2, 5)
        sdf = cv2.GaussianBlur((din - dout).astype(np.float32), (0, 0), 3)
        gy, gx = np.gradient(sdf)
        self.dist = np.abs(din - dout)
        self.tang = np.arctan2(gx, -gy)          # outline tangent direction
        self.near = mm(near_mm)
        self.cos = np.cos(np.deg2rad(max_deg))
        self.h, self.w = M.shape

    def ok(self, pts):
        """Boolean per point: True where drawing is fine."""
        if len(pts) < 2:
            return np.ones(len(pts), bool)
        xi = np.clip(pts[:, 0].astype(int), 0, self.w - 1)
        yi = np.clip(pts[:, 1].astype(int), 0, self.h - 1)
        d = np.gradient(pts, axis=0)
        a = np.arctan2(d[:, 1], d[:, 0])
        par = np.abs(np.cos(a - self.tang[yi, xi])) > self.cos
        return ~((self.dist[yi, xi] < self.near) & par)


GUARD = None


def draw_runs(K, pts, t):
    """polyline, skipping the stretches the edge guard rejects"""
    if GUARD is None:
        cv2.polylines(K, [fp(pts)], False, 1, t, cv2.LINE_8, SH)
        return
    ok = GUARD.ok(pts)
    j = 0
    while j < len(pts):
        if not ok[j]:
            j += 1
            continue
        k = j
        while k + 1 < len(pts) and ok[k + 1]:
            k += 1
        if k > j:
            cv2.polylines(K, [fp(pts[j:k + 1])], False, 1, t, cv2.LINE_8, SH)
        j = k + 1


def draw_partial(K, xy, secs, rng, p_side, p_end, t):
    """Draw the strand outline: ends mostly visible, long sides broken into visible runs."""
    closed = np.vstack([xy, xy[:1]])
    for name, (i0, i1) in secs.items():
        seg = closed[i0:i1 + 1]
        if len(seg) < 2:
            continue
        if name.startswith('end'):
            if rng.random() < p_end:
                draw_runs(K, seg, t)
            continue
        # resample the side finely, then keep random on/off runs
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(seg, axis=0).T))]
        if d[-1] < 1:
            continue
        ss = np.arange(0, d[-1], mm(0.1))
        pts = np.c_[np.interp(ss, d, seg[:, 0]), np.interp(ss, d, seg[:, 1])]
        j = 0
        on = rng.random() < p_side
        while j < len(pts) - 1:
            run = int(mm(rng.uniform(1.2, 4.0) if on else rng.uniform(0.3, 1.0)) / mm(0.1))
            if on:
                draw_runs(K, pts[j:j + run + 1], t)
            j += run
            on = rng.random() < p_side


def generate(M, seed=SEED, p=P):
    global GUARD
    GUARD = EdgeGuard(M) if p.get('edge_guard', True) else None
    rng = np.random.default_rng(seed)
    shape = M.shape
    h, w = shape
    R = block(M)
    D = 0.6 * noise(shape, mm(5.0), seed + 1) + 0.4 * noise(shape, mm(2.6), seed + 2)
    D = rank01(D)

    zone = cv2.dilate(R.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(mm(5)) | 1,) * 2)) > 0
    zy, zx = np.where(zone)
    area_mm2 = zone.sum() / PX ** 2

    # strands are laid on smooth gold (base = foil); coverage follows the density field
    K = np.full(shape, 1 if p['base_black'] else 0, np.uint8)
    cw = p['cov_range'][0] + (p['cov_range'][1] - p['cov_range'][0]) * D ** 1.2   # local coverage target
    acc = cw / cw.max()
    et = max(1, int(round(mm(p['edge_w']))))
    gt = max(1, int(round(mm(p['grain_w']))))

    mean_area = np.exp(np.log(p['len_mm'][0]) + p['len_mm'][1] ** 2 / 2) * np.exp(np.log(p['wid_mm'][0]) + p['wid_mm'][1] ** 2 / 2) * 0.9
    n_target = int(float(cw[zone].mean()) * area_mm2 / mean_area)
    n_strands = n_grain = 0
    placed_area = 0.0
    cov_mean = float(cw[zone].mean())
    while placed_area < cov_mean * area_mm2 and n_strands < 8000:
        i = rng.integers(len(zx))
        if rng.random() > acc[zy[i], zx[i]]:
            continue
        cx, cy = zx[i] + rng.random(), zy[i] + rng.random()
        d = D[zy[i], zx[i]]
        shrink = 1 - p['dense_shrink'] * d ** 1.5
        L = float(np.clip(rng.lognormal(np.log(p['len_mm'][0]), p['len_mm'][1]) * shrink, *p['len_clip']))
        W = float(np.clip(rng.lognormal(np.log(p['wid_mm'][0]), p['wid_mm'][1]) * (0.5 + 0.5 * shrink), *p['wid_clip']))
        W = min(W, L * 0.55)
        if rng.random() < p['axis_share']:
            th = np.deg2rad(p['axis_deg'] + rng.normal(0, p['axis_sd']))
        else:
            th = rng.uniform(0, np.pi)
        th += rng.choice([0, np.pi])
        xy, u, v, Lp, half, secs = strand_polygon(rng, cx, cy, L, W, th)
        cv2.fillPoly(K, [fp(xy)], 0, cv2.LINE_8, SH)                         # strand body = gold
        ps = p['side_vis'][0] + (p['side_vis'][1] - p['side_vis'][0]) * d   # edges show more in dense zones
        draw_partial(K, xy, secs, rng, ps, p['end_vis'], et)                 # its outline = gap
        # grain = the strand's shade: plain (bright), a line or two, or fully hatched (dark strand)
        hw_min = float(np.min(half))
        span = 2 * (hw_min - mm(p['grain_margin']))
        g_max = int(span // mm(p['grain_pitch'])) + 1 if span > 0 else 0
        if g_max > 0:
            r = rng.random()
            p_dark = p['dark_p'][0] + (p['dark_p'][1] - p['dark_p'][0]) * d ** 1.5
            if r < p_dark:
                ng = g_max
            elif r < p_dark + p['mid_p']:
                ng = min(g_max, int(rng.integers(1, 3)))
            else:
                ng = 0
            slots = (np.arange(g_max) - (g_max - 1) / 2) * mm(p['grain_pitch'])
            pick = slots if ng == g_max else rng.choice(slots, ng, replace=False)
            full = ng == g_max
            for off in pick:
                off = off + rng.normal(0, mm(0.02))
                if full:   # hatched strands: grain runs most of the length
                    a0 = -0.5 * Lp + rng.uniform(0.0, 0.15) * Lp
                    a1 = 0.5 * Lp - rng.uniform(0.0, 0.15) * Lp
                else:
                    a0 = rng.uniform(-0.5, 0.05) * Lp
                    a1 = min(a0 + rng.uniform(0.35, 0.85) * Lp, 0.5 * Lp - mm(0.15))
                ss = np.linspace(a0, a1, max(3, int((a1 - a0) / mm(0.25))))
                wv = off + mm(0.04) * np.sin(ss / mm(rng.uniform(0.9, 1.8)) + rng.uniform(0, 6))
                gpts = ss[:, None] * u + wv[:, None] * v + [cx, cy]
                draw_runs(K, gpts, gt)
                n_grain += 1
        placed_area += L * W * 0.9
        n_strands += 1

    # dark voids in the dense clusters: small slivers left between strands
    n_void = 0
    nv = int(p['void_rate'] * area_mm2 * 0.35)
    for _ in range(nv * 4):
        if n_void >= nv:
            break
        i = rng.integers(len(zx))
        x, y = zx[i] + rng.random(), zy[i] + rng.random()
        d = D[zy[i], zx[i]]
        if rng.random() > max(0.0, (d - 0.55) / 0.45) ** 1.5:
            continue
        th = np.deg2rad(p['axis_deg'] + rng.normal(0, 30))
        L, W = rng.uniform(0.35, 0.9), rng.uniform(0.24, 0.38)
        xy = strand_polygon(rng, x, y, L, W, th)[0]
        cv2.fillPoly(K, [fp(xy)], 1, cv2.LINE_8, SH)
        n_void += 1
    return K > 0, D, dict(strands=n_strands, grain_lines=n_grain, voids=n_void, target=n_target)


def main():
    M = load_mask()
    knock, D, counts = generate(M)
    drawn = round(100 * float(knock[M].mean()), 1)
    knock = tidy(knock, M)
    foil, rep = enforce(knock, M)
    rep['black_pct_drawn'] = drawn
    rep = metrics_extra(foil, M, rep)
    rep['strokes'] = counts
    rep['seed'] = SEED
    rep['params'] = P
    save_all(OUT, foil, M, rep, name='N4 Strand board')
    print({k: v for k, v in rep.items() if k not in ('ink_variant', 'params', 'rules')})
    print('ink', rep['ink_variant']['black_pct'])


if __name__ == '__main__':
    main()
