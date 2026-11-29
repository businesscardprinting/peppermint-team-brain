"""N3 Crinkled leaf - PP-2026-0781 Curtiss CC.

Skin of crumpled, burnished gold leaf, built from drawn knockout strokes (>= 0.2 mm, tapered tips):
  * burnish scratches: long, smooth, tapered strokes along one slowly turning brush direction, laid
    thinly over everything (bright, polished leaf like ref e5157ec4);
  * crinkle: jagged "lightning" creases (short segments, frequent kinks) that mostly branch off
    each other into connected crinkle clusters.
A low-frequency density field (blotches ~3-8 mm) sets where crinkle clusters grow, so some zones
stay open bright gold (only a few scratches) and others are densely crinkled and read darker:
one foil, several apparent shades. A crowding check keeps >= 0.17 mm of foil beside every new
stroke (except where it crosses or branches), so dense zones never fuse into blobs.
Seeded / reproducible:  python3 gen/N3.py
"""
import sys
sys.path.insert(0, '/home/claude/cc')
import numpy as np, cv2
from cc_lib import load_mask, block, enforce, save_all, mm, PX

SEED = 3103
OUT = '/home/claude/cc/out/N3_crinkled-leaf'
P = dict(
    scratch_black=0.05,      # black share budget for burnish scratches
    mesh_coarse=(0.85, 0.65), # crinkle contour-noise scale along / across the brush (mm)
    mesh_fine=(0.65, 0.50),
    coarse_floor=0.40,       # keep-probability of coarse creases in the most open zones
    fine_from=0.30,          # density level where the fine crinkle layer starts
    mesh_w=0.22,             # crinkle line width (mm)
    angular=0.0,             # facet tolerance (mm) when straightening crease meanders; 0 = off
    fill_from=0.70, fill_tries=0,
    w_max=0.245, w_tip=0.17, # scratch width profile (mm)
    clear=0.17,              # min foil beside a new stroke (mm)
)


# ---------------------------------------------------------------- fields
def noise(shape, sigma_px, seed):
    r = np.random.default_rng(seed)
    h, w = shape
    s = max(1, int(sigma_px))
    small = r.standard_normal((h // s + 4, w // s + 4)).astype(np.float32)
    big = cv2.resize(small, ((w // s + 4) * s, (h // s + 4) * s), interpolation=cv2.INTER_CUBIC)[:h, :w]
    big = cv2.GaussianBlur(big, (0, 0), max(0.6, sigma_px / 2.2))
    return (big - big.mean()) / (big.std() + 1e-6)


def rank01(a):
    flat = a.ravel()
    order = flat.argsort()
    out = np.empty_like(flat)
    out[order] = np.linspace(0, 1, flat.size, dtype=np.float32)
    return out.reshape(a.shape)


# ---------------------------------------------------------------- strokes
def walk(rng, x, y, th, length_mm, step_mm, kappa0=0.0, kappa_sd=0.0, kink_p=0.0, kink_deg=(0, 0), pull=None, zigzag=0.0):
    """Random-walk polyline in px. kappa in rad/mm. pull(x, y, th) -> heading correction."""
    n = max(2, int(length_mm / step_mm))
    pts = [(x, y)]
    k = kappa0
    sgn = rng.choice([-1, 1])
    for _ in range(n):
        k = 0.96 * k + rng.normal(0, kappa_sd) * np.sqrt(step_mm)
        th += k * step_mm
        if pull is not None:
            th += pull(x, y, th)
        if rng.random() < kink_p:
            sgn = -sgn if rng.random() < zigzag else sgn
            th += np.deg2rad(sgn * rng.uniform(*kink_deg))
        x += np.cos(th) * mm(step_mm)
        y += np.sin(th) * mm(step_mm)
        pts.append((x, y))
    return np.array(pts, np.float32)


def widths_profile(n, w_max, w_tip, head_blunt=False):
    s = np.linspace(0, 1, n)
    prof = np.sin(np.pi * s) ** 0.45
    if head_blunt:  # branch roots start full width (they grow out of a crease)
        prof = np.where(s < 0.5, 1.0, prof)
    return w_tip + (w_max - w_tip) * prof


class Canvas:
    def __init__(self, shape, clear_mm):
        self.h, self.w = shape
        self.P = 96
        self.a = np.zeros((self.h + 2 * self.P, self.w + 2 * self.P), np.uint8)
        c = int(round(mm(clear_mm)))
        self.c = c
        self.k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * c + 1,) * 2)

    def raster(self, pts, wd, frame=None):
        t = int(np.ceil(mm(wd.max()))) + self.c + 2
        if frame is None:
            x0 = int(np.floor(pts[:, 0].min())) - t
            y0 = int(np.floor(pts[:, 1].min())) - t
            x1 = int(np.ceil(pts[:, 0].max())) + t
            y1 = int(np.ceil(pts[:, 1].max())) + t
            frame = (x0, y0, y1 - y0 + 1, x1 - x0 + 1)
        x0, y0, hh, ww = frame
        m = np.zeros((hh, ww), np.uint8)
        q = pts - [x0, y0]
        for i in range(len(q) - 1):
            th = max(1, int(round(mm(0.5 * (wd[i] + wd[i + 1])))))
            cv2.line(m, (int(round(q[i, 0])), int(round(q[i, 1]))), (int(round(q[i + 1, 0])), int(round(q[i + 1, 1]))),
                     1, th, cv2.LINE_8)
        return frame, m

    def try_add(self, pts, wd, max_crowd, skip_head=0):
        frame, m = self.raster(pts, wd)
        x0, y0 = frame[0], frame[1]
        X0, Y0 = x0 + self.P, y0 + self.P
        if X0 < 0 or Y0 < 0 or X0 + m.shape[1] > self.a.shape[1] or Y0 + m.shape[0] > self.a.shape[0]:
            return False
        roi = self.a[Y0:Y0 + m.shape[0], X0:X0 + m.shape[1]]
        mc = m
        if skip_head:
            _, mh = self.raster(pts[:skip_head + 1], wd[:skip_head + 1], frame)
            mc = m & (1 - cv2.dilate(mh, self.k, iterations=2))
        halo = cv2.dilate(mc, self.k)
        crowd = float((halo & roi).sum()) / max(1, mc.sum())
        if crowd > max_crowd:
            return False
        roi |= m
        return True

    def get(self):
        return self.a[self.P:self.P + self.h, self.P:self.P + self.w] > 0


def anis_noise(shape, along_px, across_px, ang, seed):
    """Noise stretched along angle field `ang` (rad): isotropic noise sampled in rotated, scaled coords."""
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    c, s = np.cos(ang), np.sin(ang)
    u = xx * c + yy * s
    v = -xx * s + yy * c
    G = 8.0
    base = noise((2 * h, 2 * w), G, seed)
    U = np.mod(u / along_px * G + w, 2 * w - 2).astype(np.float32)
    V = np.mod(v / across_px * G + h, 2 * h - 2).astype(np.float32)
    return cv2.remap(base, U, V, cv2.INTER_CUBIC)


def contour_skeleton(f):
    from skimage.morphology import skeletonize
    z = (f > 0).astype(np.uint8)
    edge = cv2.morphologyEx(z, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    return skeletonize(edge)


def chop_and_gate(sk, keep_prob, rng, seg_mm=(0.6, 2.4), gap_mm=0.32, avoid=None, max_crowd=0.25):
    """Cut a skeleton into fragments and keep each with probability keep_prob(at its centroid)."""
    h, w = sk.shape
    ys, xs = np.where(sk)
    cut = np.zeros(sk.shape, np.uint8)
    # cut points: Poisson on the skeleton with mean spacing ~ mean seg length
    mean_seg = np.mean(seg_mm)
    n_cut = int(len(xs) / mm(mean_seg))
    idx = rng.choice(len(xs), n_cut, replace=False)
    r = int(round(mm(gap_mm) / 2))
    for i in idx:
        cv2.circle(cut, (int(xs[i]), int(ys[i])), r, 1, -1)
    frag = sk & (cut == 0)
    n, lab, st, cen = cv2.connectedComponentsWithStats(frag.astype(np.uint8), connectivity=8)
    keep = np.zeros(n, bool)
    for i in range(1, n):
        if st[i, 4] < mm(0.35):
            continue
        cx, cy = int(np.clip(cen[i, 0], 0, w - 1)), int(np.clip(cen[i, 1], 0, h - 1))
        keep[i] = rng.random() < keep_prob[cy, cx]
    if avoid is not None:
        # reject fragments that would run alongside existing lines (they'd fuse into blobs)
        inside = np.bincount(lab[avoid & (lab > 0)], minlength=n)
        crowd = inside / np.maximum(st[:, 4], 1)
        keep &= crowd <= max_crowd
    return keep[lab]


def generate(M, seed=SEED, p=P):
    rng = np.random.default_rng(seed)
    shape = M.shape
    h, w = shape
    R = block(M)
    D = 0.55 * noise(shape, mm(4.5), seed + 1) + 0.45 * noise(shape, mm(2.3), seed + 2)
    D = rank01(D)
    brush = np.deg2rad(-30) + 0.32 * noise(shape, mm(9), seed + 3)
    C = Canvas(shape, p['clear'])
    ys, xs = np.where(R)

    def at(a, x, y):
        return a[int(np.clip(y, 0, h - 1)), int(np.clip(x, 0, w - 1))]

    def pull_brush(strength):
        def f(x, y, th):
            return strength * np.angle(np.exp(1j * 2 * (at(brush, x, y) - th))) / 2
        return f

    # ---- 1. burnish scratches (long, tapered, along a slowly turning brush), own black budget
    n_sc = 0
    tries = 0
    while tries < 20000:
        tries += 1
        if tries % 40 == 0 and C.get()[M].mean() >= p['scratch_black']:
            break
        i = rng.integers(len(xs))
        x, y = xs[i] + rng.random(), ys[i] + rng.random()
        if rng.random() > 0.30 + 0.70 * (1 - at(D, x, y)):   # favour the open, burnished zones
            continue
        b = at(brush, x, y) + rng.normal(0, 0.08) + (np.pi if rng.random() < 0.5 else 0)
        L = float(np.clip(rng.lognormal(np.log(3.0), 0.4), 1.4, 7.0))
        pts = walk(rng, x, y, b, L, 0.08, rng.normal(0, 0.06), 0.18, pull=pull_brush(0.04))
        wd = widths_profile(len(pts), p['w_max'], p['w_tip'])
        n_sc += C.try_add(pts, wd, 0.16)
    scratches = C.get()

    # ---- 2. crinkle mesh: fragmented contour lines of stretched, jittered noise; two scales gated by D
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    jx = mm(0.10) * noise(shape, mm(0.32), seed + 4)
    jy = mm(0.10) * noise(shape, mm(0.32), seed + 5)
    c0 = p['coarse_floor']
    layers = [  # (along mm, across mm, keep-prob as a function of D)
        (p['mesh_coarse'][0], p['mesh_coarse'][1], lambda d: c0 + (1 - c0) * d ** 1.5),
        (p['mesh_fine'][0], p['mesh_fine'][1], lambda d: np.clip((d - p['fine_from']) / (0.92 - p['fine_from']), 0, 1) ** 1.2),
    ]
    t = int(round(mm(p['mesh_w'])))
    t += 1 - t % 2
    halo_d = int(round(mm(p['mesh_w'] + 2 * p['clear'])))
    halo_d += 1 - halo_d % 2
    halo_k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (halo_d, halo_d))
    mesh = np.zeros(shape, bool)
    Rd = cv2.dilate(R.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    for i, (al, ac, kp) in enumerate(layers):
        ang = brush + 0.5 * noise(shape, mm(6), seed + 10 + i)
        f = anis_noise(shape, mm(al), mm(ac), ang, seed + 20 + i) + 0.18 * anis_noise(shape, mm(al * 0.5), mm(ac * 0.6), ang, seed + 30 + i)
        f = cv2.remap(f, xx + jx, yy + jy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sk = contour_skeleton(f) & Rd
        occupied = cv2.dilate((mesh | scratches).astype(np.uint8), halo_k) > 0
        mesh |= chop_and_gate(sk, kp(D), rng, avoid=occupied, max_crowd=0.25)
    # drop fragments that hug the CC outline (they'd chew the silhouette into wedges)
    edge = cv2.morphologyEx(M.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    bandr = int(round(mm(0.35)))
    band = cv2.dilate(edge, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * bandr + 1,) * 2)) > 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(mesh.astype(np.uint8), connectivity=8)
    inb = np.bincount(lab[band & (lab > 0)], minlength=n) / np.maximum(st[:, 4], 1)
    keep = (inb <= 0.40) | (st[:, 4] > mm(2.5))
    keep[0] = False
    mesh = keep[lab]
    # cut creases where they fuse into blobs (knockout wider than ~0.42 mm once drawn): small gap at the fusion
    disk_t = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (t, t))
    cutr = int(round(mm(0.30)))
    cut_k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * cutr + 1,) * 2)
    n_cut = 0
    for _ in range(3):
        drawn = cv2.dilate(mesh.astype(np.uint8), disk_t) | scratches.astype(np.uint8)
        dt = cv2.distanceTransform(drawn, cv2.DIST_L2, 5)
        core = (dt > mm(0.21)) & Rd
        if not core.any():
            break
        n_cut += int(core.sum())
        mesh &= ~(cv2.dilate(core.astype(np.uint8), cut_k) > 0)
    # tidy: drop crumbs left by the cuts
    n, lab, st, _ = cv2.connectedComponentsWithStats(mesh.astype(np.uint8), connectivity=8)
    keep = st[:, 4] >= mm(0.35)
    keep[0] = False
    mesh = keep[lab]
    if p.get('angular', 0) > 0:
        cs, _ = cv2.findContours(mesh.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        ang_m = np.zeros(shape, np.uint8)
        for c in cs:
            cv2.polylines(ang_m, [cv2.approxPolyDP(c, mm(p['angular']), True)], True, 1, t, cv2.LINE_8)
        mesh = ang_m > 0
    else:
        mesh = cv2.dilate(mesh.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (t, t))) > 0
    C.a[C.P:C.P + h, C.P:C.P + w] |= mesh.astype(np.uint8)

    # ---- 3. optional dark-patch infill ticks (crowd-checked)
    n_fill = 0
    dz = np.clip((D - p['fill_from']) / (1 - p['fill_from']), 0, 1)
    fy, fx = np.where(R & (dz > 0))
    for _ in range(p['fill_tries'] if len(fx) else 0):
        i = rng.integers(len(fx))
        x, y = fx[i] + rng.random(), fy[i] + rng.random()
        if rng.random() > dz[fy[i], fx[i]]:
            continue
        th = at(brush, x, y) + rng.normal(0, 0.5)
        pts = walk(rng, x, y, th, rng.uniform(0.6, 1.4), 0.06, rng.normal(0, 0.4), 0.6, 0.1, (20, 45), zigzag=0.8)
        n_fill += C.try_add(pts, widths_profile(len(pts), 0.23, 0.18), 0.10)
    return C.get(), D, dict(scratches=int(n_sc), ticks=int(n_fill), mesh_black_pct=round(100 * float(mesh[M].mean()), 1))


def tidy(knock, M, min_island_mm2=0.25):
    """Our own stricter pass before the house rules: foil flecks under 0.25 mm^2 read as dirt, not leaf."""
    R = block(M)
    foil = (R & ~knock).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(foil, connectivity=8)
    small = st[:, 4] < min_island_mm2 * PX * PX
    small[0] = False
    return knock | small[lab]


def metrics_extra(foil, M, rep):
    rep['loss_pct'] = round(100 * (1 - rep['black_pct'] / max(rep['black_pct_before_cleanup'], 1e-6)), 1)
    e = int(mm(0.25))
    rim = M & ~(cv2.erode(M.astype(np.uint8), np.ones((2 * e + 1, 2 * e + 1), np.uint8)) > 0)
    rep['rim_gold_pct'] = round(100 * float(foil[rim].mean()), 1)
    k = (~foil & M).astype(np.float32)
    c = int(mm(2))
    cell = cv2.blur(k, (c, c))
    cm = cv2.blur(M.astype(np.float32), (c, c))
    sel = (cm > 0.95) & M
    # fused blobs: black pixels sitting in a knockout wider than 0.45 mm (reads as a splotch, not a line)
    dt = cv2.distanceTransform((~foil & block(M)).astype(np.uint8), cv2.DIST_L2, 5)
    fat = cv2.dilate((dt > mm(0.225)).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))) > 0
    rep['blob_pct_of_black'] = round(100 * float((fat & ~foil & M).sum()) / max(1, int((~foil & M).sum())), 1)
    rep['tone_2mm_black_pct'] = {q: round(float(np.percentile(100 * cell[sel], int(q[1:])), ), 1)
                                 for q in ('p10', 'p50', 'p90')}
    return rep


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
    save_all(OUT, foil, M, rep, name='N3 Crinkled leaf')
    print({k: v for k, v in rep.items() if k not in ('ink_variant', 'params', 'rules')})
    print('ink', rep['ink_variant']['black_pct'])


if __name__ == '__main__':
    main()
