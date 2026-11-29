"""N1 'Gilded squares' -- PP-2026-0781 Curtiss CC fill, lane: hand-laid leaf sheets.

Gold reads as a patchwork of hand-laid gold-leaf squares (3.5-5 mm, slightly rotated, overlapping, offset rows).
Seams = torn, ragged, partly broken knockout lines (0.22-0.32 mm). Each square carries its own crinkle skin:
short meandering wrinkle knockouts (0.22 mm) at its own density and wrinkle direction, so at arm's length the
squares read as a checker of different golds (bright / mid / dark) from ONE foil.

Run:  python3 /home/claude/cc/gen/N1.py
"""
import sys
sys.path.insert(0, '/home/claude/cc')
from cc_lib import *  # noqa
from scipy import ndimage as ndi

SEED = 20261017


def field(shape, sigma_px, rng):
    f = ndi.gaussian_filter(rng.standard_normal(shape).astype(np.float32), sigma_px, mode='reflect')
    return (f - f.mean()) / (f.std() + 1e-6)


def coarse_field(shape, sigma_px, rng):
    """Smooth noise for large sigma without a huge gaussian kernel."""
    h, w = shape
    s = max(1, int(sigma_px / 2))
    small = rng.standard_normal((h // s + 6, w // s + 6)).astype(np.float32)
    small = ndi.gaussian_filter(small, 2.0)
    big = cv2.resize(small, ((w // s + 6) * s, (h // s + 6) * s), interpolation=cv2.INTER_CUBIC)[:h, :w]
    return (big - big.mean()) / (big.std() + 1e-6)


def disk(d_px):
    d = max(1, int(round(d_px)))
    d += (d % 2 == 0)
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))


# ------------------------------------------------------------------ layout
def lay_squares(M, rng, size=(3.5, 4.7), rot_deg=4.5, overlap_mm=(0.4, 0.9)):
    """Painter's-algorithm leaf laying. Returns label map L (int, -1 never) over the canvas, and square list."""
    H, W = M.shape
    L0 = np.full((H, W), -1, np.int32)
    squares = []
    y = -mm(1.0)
    row = 0
    while y < H + mm(1.0):
        rh = rng.uniform(*size)
        x = -mm(rng.uniform(0.3, 0.7) * size[1])  # row offset (brick stagger)
        if row % 2:
            x -= mm(rng.uniform(1.2, 2.2))
        while x < W + mm(1.0):
            sw = rng.uniform(*size)
            sh = rh * rng.uniform(0.94, 1.06)
            cx = x + mm(sw) / 2 + mm(rng.normal(0, 0.12))
            cy = y + mm(sh) / 2 + mm(rng.normal(0, 0.15))
            a = np.deg2rad(rng.normal(0, rot_deg / 2))
            # slightly irregular quad (leaf is cut by hand / tears)
            pts = []
            for (u, v) in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
                uu = u * mm(sw) / 2 + mm(rng.normal(0, 0.10))
                vv = v * mm(sh) / 2 + mm(rng.normal(0, 0.10))
                pts.append([cx + uu * np.cos(a) - vv * np.sin(a), cy + uu * np.sin(a) + vv * np.cos(a)])
            pts = np.array(pts, np.float32)
            idx = len(squares)
            cv2.fillPoly(L0, [np.round(pts).astype(np.int32)], idx)
            squares.append(dict(c=(cx, cy), a=a, pts=pts))
            x += mm(sw - rng.uniform(*overlap_mm))
        y += mm(rh - rng.uniform(*overlap_mm))
        row += 1
    # fill any pin gaps with nearest label
    miss = L0 < 0
    if miss.any():
        _, (iy, ix) = ndi.distance_transform_edt(miss, return_indices=True)
        L0 = L0[iy, ix]
    # torn edges: domain-warp the label map (two scales of raggedness)
    wx = coarse_field((H, W), mm(0.55), rng) * mm(0.07) + field((H, W), mm(0.06), rng) * mm(0.035)
    wy = coarse_field((H, W), mm(0.55), rng) * mm(0.07) + field((H, W), mm(0.06), rng) * mm(0.035)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    L = cv2.remap(L0.astype(np.float32), xx + wx, yy + wy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    return L.astype(np.int32), squares


def seams(L, rng, w_mm=(0.16, 0.21), gap_frac=0.32):
    """Torn seam knockouts along label boundaries: width wanders 0.22-0.32 mm, ~22% of length broken open."""
    H, W = L.shape
    b = np.zeros((H, W), bool)
    b[:, 1:] |= L[:, 1:] != L[:, :-1]
    b[1:, :] |= L[1:, :] != L[:-1, :]
    d = ndi.distance_transform_edt(~b)
    t = np.clip(0.5 + 0.30 * coarse_field((H, W), mm(0.45), rng) + 0.12 * field((H, W), mm(0.05), rng), 0, 1)
    half = mm(w_mm[0] + (w_mm[1] - w_mm[0]) * t) / 2 + 0.5
    S = d <= half
    # breaks: discontinuous seam (leaf overlaps cleanly there)
    g = coarse_field((H, W), mm(0.35), rng)
    gap = g > np.quantile(g, 1 - gap_frac)
    S &= ~gap
    return S


# ------------------------------------------------------------------ crinkle skin
TONES = dict(bright=0, mid=0, dark=0)               # tone classes
SEP = dict(bright=None, mid=0.85, dark=0.50)
WID = dict(bright=0.2, mid=0.22, dark=0.26)          # wrinkle width, mm        # wrinkle spacing, mm: tighter = darker-reading leaf
DASH = dict(bright=None, mid=((0.6, 1.8), (0.4, 0.9)), dark=((1.2, 3.5), (0.2, 0.35)))  # wrinkle / break lengths


def _wrinkle_skeleton(shape, rng, angle, stretch, scale_mm, fine=0.25):
    """1-px wrinkle centrelines: zero-crossings of an anisotropic 2-octave gaussian field.
    stretch>2 -> flowing creases running one way (like a sheet of leaf pressed down with a brush);
    stretch~1.3 -> crumpled, wandering wrinkles."""
    from skimage.morphology import skeletonize
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx -= w / 2; yy -= h / 2
    u = xx * np.cos(angle) + yy * np.sin(angle)
    v = -xx * np.sin(angle) + yy * np.cos(angle)
    N = int(max(h, w) * 1.5) + 40
    s = mm(scale_mm) / 2.5
    f = ndi.gaussian_filter(rng.standard_normal((N, N)).astype(np.float32), [s, s * stretch], mode='wrap')
    n = ndi.map_coordinates(f, [v + N / 2, u + N / 2], order=1, mode='wrap')
    n /= n.std() + 1e-6
    if fine:
        f2 = ndi.gaussian_filter(rng.standard_normal((N, N)).astype(np.float32), [s * .35, s * .35 * stretch], mode='wrap')
        n2 = ndi.map_coordinates(f2, [v + N / 2, u + N / 2], order=1, mode='wrap')
        n += fine * n2 / (n2.std() + 1e-6)
    sg = n > 0
    z = np.zeros((h, w), bool)
    z[:, 1:] |= sg[:, 1:] != sg[:, :-1]
    z[1:, :] |= sg[1:, :] != sg[:-1, :]
    return skeletonize(z)


def _drop_short(z, min_px):
    n, lab, st, _ = cv2.connectedComponentsWithStats(z.astype(np.uint8), connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, 4] >= min_px
    return keep[lab]


def _smooth(shape, sigma_px, rng):
    f = ndi.gaussian_filter(rng.standard_normal(shape).astype(np.float32), sigma_px, mode='reflect')
    return f / (f.std() + 1e-6)


def _trace(px, py, phi, ok, step, sgn, maxlen):
    pts = []
    run = 0.0
    h, w = phi.shape
    a_prev = None
    while run < maxlen:
        a_ = phi[int(py), int(px)]
        if a_prev is not None and np.cos(a_ - a_prev) < 0:   # keep heading consistent (field is axial)
            a_ += np.pi
        a_prev = a_
        nx, ny = px + sgn * step * np.cos(a_), py + sgn * step * np.sin(a_)
        if not (1 <= nx < w - 1 and 1 <= ny < h - 1) or not ok(nx, ny):
            break
        pts.append((nx, ny))
        px, py, run = nx, ny, run + step
    return pts


def crinkle_square(reg, occ, rng, angle, sep_mm, wid_mm=0.20, rim_mm=0.22, wobble=0.38, sway=0.45,
                   dash_mm=(0.6, 2.0), gap_mm=(0.25, 0.7)):
    """Crinkled leaf skin for ONE square: evenly spaced (Jobard-Lefer) streamlines of a crinkly direction
    field, then chopped into dashes so they read as wrinkles, not grain. Each square has its own crease
    direction (like the brush-pressed creases in hand-laid leaf) and its own spacing sep_mm -> its own tone.
    Spacing >= 0.40 mm centre-to-centre keeps >= 0.2 mm foil between wrinkles: no pinching, no blobs."""
    h, w = reg.shape
    out = np.zeros((h, w), np.uint8)
    if sep_mm is None:
        return out > 0
    wid = int(round(mm(wid_mm)))
    phi = angle + sway * _smooth((h, w), mm(0.9), rng) + wobble * _smooth((h, w), mm(0.22), rng)
    d_occ = cv2.distanceTransform((~occ).astype(np.uint8), cv2.DIST_L2, 5)
    rim = wid / 2 + mm(rim_mm)
    dsep = mm(sep_mm)
    dtest = wid + mm(0.18)                    # line + 0.18 mm foil: hard floor between wrinkles
    dseed = max(dtest + 1, 0.8 * dsep)
    dist_ln = np.full((h, w), 1e4, np.float32)
    step = 2.0
    ok_seed = lambda x, y: d_occ[int(y), int(x)] > rim and dist_ln[int(y), int(x)] >= dseed
    ok_run = lambda x, y: d_occ[int(y), int(x)] > rim and dist_ln[int(y), int(x)] >= dtest
    ys, xs = np.where(reg & (d_occ > rim))
    if len(ys) == 0:
        return out > 0
    lines = []
    cand = []
    tries = 0
    while tries < 60 and not cand:     # first seed
        j = rng.integers(len(ys)); tries += 1
        cand.append((float(xs[j]), float(ys[j])))
    random_seeds = list(rng.permutation(len(ys))[:1500])
    while cand or random_seeds:
        if cand:
            x, y = cand.pop(0)
        else:
            j = random_seeds.pop(); x, y = float(xs[j]), float(ys[j])
        if not (1 <= x < w - 1 and 1 <= y < h - 1) or not ok_seed(x, y):
            continue
        f = _trace(x, y, phi, ok_run, step, 1, 1e9)
        bwd = _trace(x, y, phi, ok_run, step, -1, 1e9)
        line = bwd[::-1] + [(x, y)] + f
        if len(line) * step < mm(0.5):
            continue
        p = np.array(line)
        lines.append(p)
        st = np.zeros((h, w), np.uint8)
        cv2.polylines(st, [np.round(p).astype(np.int32)], False, 1, thickness=1)
        dist_ln = np.minimum(dist_ln, cv2.distanceTransform((1 - st).astype(np.uint8), cv2.DIST_L2, 5))
        # new seeds alongside this line
        for k in range(0, len(p) - 1, 4):
            dx, dy = p[k + 1] - p[k]
            nn = np.hypot(dx, dy) + 1e-6
            nxv, nyv = -dy / nn, dx / nn
            for sg in (1, -1):
                cand.append((p[k, 0] + sg * nxv * dsep * 1.02, p[k, 1] + sg * nyv * dsep * 1.02))
    # chop into wrinkles: alternating dash / gap along each line, random phase
    for p in lines:
        seglen = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        pos = -rng.uniform(0, mm(dash_mm[1]))
        on = True
        mask = np.zeros(len(p), bool)
        while pos < seglen[-1]:
            ln_ = mm(rng.uniform(*dash_mm)) if on else mm(rng.uniform(*gap_mm))
            if on:
                mask |= (seglen >= pos) & (seglen < pos + ln_)
            pos += ln_
            on = not on
        # draw runs
        idx = np.where(mask)[0]
        if len(idx) == 0:
            continue
        runs = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
        for r in runs:
            if len(r) * step < mm(0.35):
                continue
            cv2.polylines(out, [np.round(p[r]).astype(np.int32)], False, 1, thickness=wid, lineType=cv2.LINE_8)
    return (out > 0) & reg


def assign_tones(L, labels, rng, p=(0.35, 0.33, 0.32)):
    """Random bright/mid/dark per square, then de-clump: a square matching all its neighbours gets re-rolled."""
    names = ['bright', 'mid', 'dark']
    tone = {i: names[rng.choice(3, p=p)] for i in labels}
    # neighbour graph
    nb = {i: set() for i in labels}
    a, b = L[:, 1:].ravel(), L[:, :-1].ravel()
    m = a != b
    for x, y in set(zip(a[m].tolist(), b[m].tolist())):
        if x in nb and y in nb:
            nb[x].add(y); nb[y].add(x)
    a, b = L[1:, :].ravel(), L[:-1, :].ravel()
    m = a != b
    for x, y in set(zip(a[m].tolist(), b[m].tolist())):
        if x in nb and y in nb:
            nb[x].add(y); nb[y].add(x)
    for _ in range(3):
        for i in labels:
            same = sum(tone[j] == tone[i] for j in nb[i])
            if nb[i] and same >= max(2, len(nb[i]) - 1):
                tone[i] = rng.choice([t for t in names if t != tone[i]])
    return tone, nb


def build(seed=SEED, tones=TONES, edge_calm_mm=0.0):
    rng = np.random.default_rng(seed)
    M = load_mask()
    R = block(M)
    H, W = M.shape
    L, squares = lay_squares(M, rng)
    labels = [int(i) for i in np.unique(L[R])]
    S = seams(L, rng) & R
    tone, nb = assign_tones(L, labels, rng)
    C = np.zeros((H, W), bool)
    params = {}
    din = ndi.distance_transform_edt(M)
    calm = (din > 0) & (din < mm(edge_calm_mm))       # keep the CC outline crisp
    occ_all = S | calm
    for i in labels:
        reg = (L == i) & R
        ys, xs = np.where(reg)
        if len(ys) < 50:
            continue
        pad = int(mm(0.6))
        y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad + 1)
        x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad + 1)
        sub = reg[y0:y1, x0:x1]
        # wrinkles stay off the seams and off the neighbouring squares
        sep = SEP[tone[i]]
        sep = None if sep is None else sep * rng.uniform(0.92, 1.1)
        ang = squares[i]['a'] + rng.uniform(0, np.pi)
        occ = (occ_all[y0:y1, x0:x1] & sub) | ~sub
        if sep is None:
            continue
        dash, gp = DASH[tone[i]]
        ln = crinkle_square(sub, occ, rng, ang, sep, wid_mm=WID[tone[i]], dash_mm=dash, gap_mm=gp)
        C[y0:y1, x0:x1] |= ln
        f = ln.sum() / max(1, sub.sum())
        params[i] = dict(tone=tone[i], sep=sep, got=round(float(f), 3))
    # crinkle edges: fine domain warp so wrinkles look pressed/torn into the leaf, not drawn with a pen
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wx = field((H, W), mm(0.05), rng) * mm(0.025)
    wy = field((H, W), mm(0.05), rng) * mm(0.025)
    C = cv2.remap(C.astype(np.uint8), xx + wx, yy + wy, cv2.INTER_NEAREST) > 0
    knock = (S | C) & R
    return dict(M=M, R=R, L=L, S=S, C=C, knock=knock, tone=tone, nb=nb, labels=labels, params=params, rng=rng)


if __name__ == '__main__':
    B = build()
    M = B['M']
    foil, rep = enforce(B['knock'], M)
    rep['seam_pct'] = round(100 * float(B['S'][M].mean()), 1)
    rep['crinkle_pct'] = round(100 * float(B['C'][M].mean()), 1)
    rep['tones'] = {k: sum(1 for i in B['labels'] if B['tone'][i] == k) for k in TONES}
    rep['seed'] = SEED
    save_all('/home/claude/cc/out/N1_gilded-squares', foil, M, rep, name='N1 Gilded squares')
    print(json.dumps({k: v for k, v in rep.items() if k != 'ink_variant'}, indent=1))
    print('ink:', rep['ink_variant']['black_pct'], rep['ink_variant']['black_pct_before_cleanup'])
