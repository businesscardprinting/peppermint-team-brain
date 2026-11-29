"""N1b 'Two-gold squares' -- PP-2026-0781 Curtiss CC fill, lane: hand-laid leaf sheets.

Same leaf-square layout, seams and crinkle as N1 (same seed), but the squares that are solid/bright in N1
(~35-40% of the squares) are stamped in a SECOND, brighter gold foil (foil2). Main foil 179M carries every
other square (crinkled mid/dark leaf) plus all the seams. That gives real shade variation:
bright foil2 leaf / plain 179M leaf / crinkled (darker-reading) 179M leaf.

Plate logic (registration-safe, foil-to-foil +-0.25 mm):
  * Seams are knocked out of 179M only, and 179M runs 0.30 mm on both sides of every seam, so a seam is never
    bounded by two different plates (its width can't change when foil2 drifts).
  * foil2 stops 0.30 mm short of every seam; 179M underlaps foil2 by 0.30 mm everywhere they meet (trap).
  * Light crinkle inside foil2 squares sits >= 0.60 mm inside the foil2 edge, inside the 179M hole, so a
    0.25 mm drift never shows 179M through it.
Outputs: save_all(foil = 179M | foil2 (what you see), foil2 = foil2), plus _plate179M.png/.npy and _plate2.png.

Run:  python3 /home/claude/cc/gen/N1b.py
"""
import sys
sys.path.insert(0, '/home/claude/cc')
sys.path.insert(0, '/home/claude/cc/gen')
from cc_lib import *  # noqa
import N1
from N1 import disk, crinkle_square
from scipy import ndimage as ndi

SEED = N1.SEED
TRAP = 0.30          # mm, foil2 over 179M
SEAM_CLEAR = 0.30    # mm, 179M kept on each side of a seam before foil2 starts
REG_SAFE = 0.30      # mm, crinkle in foil2 kept this far inside the 179M hole (> 0.25 registration)


def build2(seed=SEED):
    B = N1.build(seed)
    M, R, L, S, C, tone = B['M'], B['R'], B['L'], B['S'], B['C'], B['tone']
    rng = np.random.default_rng(seed + 2)
    H, W = M.shape
    two = [i for i in B['labels'] if tone[i] == 'bright']
    own2 = np.isin(L, two) & R
    # foil2 extent: each bright square inset evenly by (seam half-width + SEAM_CLEAR), so it keeps its torn
    # square outline and a thin 179M frame all round (reads as the overlap edge of the leaf)
    d_in = ndi.distance_transform_edt(own2)
    F2 = d_in > mm(0.13 + SEAM_CLEAR)
    F2 &= ~(cv2.dilate(S.astype(np.uint8), disk(2 * mm(SEAM_CLEAR) + 1)) > 0)   # belt and braces
    hole1 = cv2.erode(F2.astype(np.uint8), disk(2 * mm(TRAP) + 1)) > 0           # 179M absent here
    safe = cv2.erode(F2.astype(np.uint8), disk(2 * mm(TRAP + REG_SAFE) + 1)) > 0  # crinkle allowed here
    # light crinkle on about half the foil2 squares (others stay mirror-solid = brightest leaf)
    C2 = np.zeros((H, W), bool)
    for i in two:
        if rng.random() < 0.5:
            continue
        reg = (L == i) & safe
        ys, xs = np.where(reg)
        if len(ys) < 200:
            continue
        pad = int(mm(0.6))
        y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad + 1)
        x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad + 1)
        sub = reg[y0:y1, x0:x1]
        ln = crinkle_square(sub, ~sub, rng, rng.uniform(0, np.pi), 1.15 * rng.uniform(0.9, 1.1), wid_mm=0.21,
                            rim_mm=0.05, dash_mm=(0.6, 1.6), gap_mm=(0.5, 1.0))
        C2[y0:y1, x0:x1] |= ln
    F2 = F2 & ~C2
    # 179M: everything except seams, its own crinkle, and the core of the foil2 squares
    C1 = C & ~own2
    F1 = R & ~S & ~C1 & ~hole1
    # house rules per plate
    F1 = (cv2.morphologyEx(F1.astype(np.uint8), cv2.MORPH_OPEN, disk(mm(0.15))) > 0) & R
    F2 = (cv2.morphologyEx(F2.astype(np.uint8), cv2.MORPH_OPEN, disk(mm(0.15))) > 0) & R
    isl = int(round(0.08 * PX * PX))
    F1 = N1._drop_short(F1, isl)
    F2 = N1._drop_short(F2, isl)
    return dict(B=B, F1=F1, F2=F2, C2=C2, own2=own2, hole1=hole1, two=two)


def trap_check(F1, F2, M=None, C2=None):
    """Width of 179M/foil2 overlap measured where the two plates meet, and worst-case exposure after a 0.25 mm drift."""
    both = F1 & F2
    ov = 2 * cv2.distanceTransform(both.astype(np.uint8), cv2.DIST_L2, 5) / PX
    from skimage.morphology import skeletonize
    sk = skeletonize(both)
    w = ov[sk]
    gaps = []
    d = int(round(mm(0.25)))
    for dx, dy in [(d, 0), (-d, 0), (0, d), (0, -d), (int(d * .7), int(d * .7)), (-int(d * .7), int(d * .7))]:
        F2s = np.roll(np.roll(F2, dy, 0), dx, 1)
        vis0 = F1 | F2
        vis1 = F1 | F2s
        nb = vis0 & ~vis1
        if M is not None:
            nb &= M
        if C2 is not None:   # crinkle holes inside foil2 just travel with foil2: not a trap failure
            nb &= ~(cv2.dilate(C2.astype(np.uint8), disk(2 * mm(0.3) + 1)) > 0)
        gaps.append(float(nb.sum()) / PX / PX)
    return dict(overlap_mm_median=round(float(np.median(w)), 3) if len(w) else 0,
                overlap_mm_p5=round(float(np.percentile(w, 5)), 3) if len(w) else 0,
                new_black_mm2_after_0p25_drift_max=round(max(gaps), 3))


if __name__ == '__main__':
    D = build2()
    M, R = D['B']['M'], D['B']['R']
    F1, F2 = D['F1'], D['F2']
    vis = F1 | F2
    foil, rep = enforce(R & ~vis, M)
    F2v = F2 & foil
    F1 = foil & ~D['hole1']          # 179M plate after house cleanup (thin knockouts filled like the union)
    F2 = F2v
    rep['foil2_share_of_gold_pct'] = round(100 * float((F2v & M).sum() / max(1, (foil & M).sum())), 1)
    rep['foil2_squares'] = len(D['two'])
    rep['squares_total'] = len(D['B']['labels'])
    rep['trap'] = trap_check(F1, F2, M, D['C2'])
    rep['plate_179M_knock_mm'] = dict(zip(['p5', 'median'], [round(float(np.percentile(widths(R & ~F1 & M), q)), 3) for q in (5, 50)]))
    rep['plate_2_foil_mm'] = dict(zip(['p5', 'median'], [round(float(np.percentile(widths(F2 & M), q)), 3) for q in (5, 50)]))
    rep['seed'] = SEED
    pre = '/home/claude/cc/out/N1b_two-gold-squares'
    save_all(pre, foil, M, rep, name='N1b Two-gold squares', foil2=F2v, ink_ok=False)
    np.save(pre + '_plate179M.npy', np.packbits(F1))
    Image.fromarray(plate(F1, M)).save(pre + '_plate179M.png')
    Image.fromarray(plate(F2, M)).save(pre + '_plate2.png')
    print(json.dumps(rep, indent=1))
