"""N5 · AI-leaf lane (PP-2026-0781 Curtiss CC). Seeded/deterministic from the saved AI plates in gen/ai_src/.

AI plates (Higgsfield · Nano Banana Pro, 4096 px, 17 Oct 2026):
  g7.png  job c8c059c3-0ac0-472a-8412-65dc7b756f17  flat crinkled antique leaf, dense creases + bronze mottle
  g8.png  job a89c7ffb-f38b-4eb0-9839-4e120367fc59  1-bit crinkle-vein stencil with dark/bright zones
  (g1-g6 = first round, see report; not used in the finals)

N5_ai-leaf     g7 plate quilted (4 rotated copies, min-cost seams that run along creases) at 0.19 scale so crease
               cells land at ~0.8 mm; dark crease shadows found with a Sato valley filter, hysteresis-thresholded
               against the plate's own bronze/bright tone map (darker zones -> more creases kept), skeletonised,
               drawn back at 0.20 mm (0.24 mm in the darkest patches). Outline protected by an edge fade.
N5b_ai-etching g8 stencil at 0.31 scale (one plate covers the block, no tiling). Black = knock. Its bold black
               zones are opened up to gold veins so black share stays < 30%; thin strokes fattened to >= 0.2 mm.
Tone plate     ref/ai_leaf_tone.png = g7 luminance, 4096 px, flat-fielded (very-low-frequency lighting removed).
"""
import sys, os
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/claude/cc')
from cc_lib import *  # noqa
from skimage.filters import sato, apply_hysteresis_threshold
from skimage.morphology import skeletonize

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'ai_src')
Image.MAX_IMAGE_PIXELS = None


def lum(path):
    im = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    return (0.299 * im[..., 0] + 0.587 * im[..., 1] + 0.114 * im[..., 2]) / 255


def norm(a, lo=1, hi=99, m=None):
    v = a[m] if m is not None else a
    p0, p1 = np.percentile(v, [lo, hi])
    return np.clip((a - p0) / (p1 - p0 + 1e-6), 0, 1)


def place(L, shape, scale, ox=0, oy=0):
    s = cv2.resize(L, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    h, w = shape
    assert s.shape[0] >= h + oy and s.shape[1] >= w + ox, 'plate too small for single coverage'
    return np.ascontiguousarray(s[oy:oy + h, ox:ox + w])


def _seam(cost):
    """Min-cost top-to-bottom path through cost (h, w); returns column index per row."""
    h, w = cost.shape
    E = cost.copy()
    for y in range(1, h):
        p = E[y - 1]
        l = np.r_[np.inf, p[:-1]]
        r = np.r_[p[1:], np.inf]
        E[y] += np.minimum(np.minimum(l, p), r)
    path = np.zeros(h, int)
    path[-1] = int(np.argmin(E[-1]))
    for y in range(h - 2, -1, -1):
        x = path[y + 1]
        lo, hi = max(0, x - 1), min(w, x + 2)
        path[y] = lo + int(np.argmin(E[y, lo:hi]))
    return path


def _join_h(A, B, ov):
    """Join A | B side by side with ov px overlap; seam follows dark creases where both agree."""
    h = min(A.shape[0], B.shape[0])
    A, B = A[:h], B[:h]
    a, b = A[:, -ov:], B[:, :ov]
    ga, gb = cv2.GaussianBlur(a, (0, 0), 3), cv2.GaussianBlur(b, (0, 0), 3)
    cost = (a - b) ** 2 + 2.0 * (ga - gb) ** 2          # cut where the two plates agree
    p = _seam(cost)
    xs = np.arange(ov)[None, :]
    m = (xs < p[:, None]).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 2.0)                 # 2 px feather so the cut leaves no step edge
    mid = m * a + (1 - m) * b
    return np.concatenate([A[:, :-ov], mid, B[:, ov:]], 1)


def quilt(L, shape, scale, ov_px=110):
    s = cv2.resize(L, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    t = [np.rot90(s, k).copy() for k in range(4)]
    row1 = _join_h(t[0], t[1], ov_px)
    row2 = _join_h(t[3], t[2], ov_px)
    w = min(row1.shape[1], row2.shape[1])
    C = _join_h(row1[:, :w].T.copy(), row2[:, :w].T.copy(), ov_px).T  # vertical join via transpose
    h, ww = shape
    assert C.shape[0] >= h and C.shape[1] >= ww, C.shape
    oy, ox = (C.shape[0] - h) // 2, (C.shape[1] - ww) // 2
    return np.ascontiguousarray(C[oy:oy + h, ox:ox + ww])


def edge_fade(M, mm_in=0.45):
    dt = cv2.distanceTransform(M.astype(np.uint8), cv2.DIST_L2, 5) / PX
    return np.clip(dt / mm_in, 0, 1)


def thicken(k, mm_w):
    d = int(round(mm(mm_w))) | 1
    return cv2.dilate(k.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))) > 0


def tone_map(M, R):
    """Large bronze/bright patches of the g7 plate at 0.31 scale (single coverage), 1 = bright, 0 = dark."""
    T31 = place(lum(os.path.join(SRC, 'g7.png')), M.shape, 0.31, ox=20, oy=0)
    return norm(cv2.GaussianBlur(T31, (0, 0), mm(2.0)), 3, 97, R)


def gen_leaf(M, sc=0.19, lo=0.27, hi=0.48, tg=0.22, w0=0.20, w_dark=0.20, min_len=0.35, blur=0.9,
             sig=(0.06, 0.09, 0.12)):
    R = block(M)
    L = lum(os.path.join(SRC, 'g7.png'))
    T = cv2.GaussianBlur(quilt(L, M.shape, sc), (0, 0), blur)
    v = norm(sato(T, sigmas=[mm(x) for x in sig], black_ridges=True), 50, 99.7, R)
    dark = 1 - tone_map(M, R)
    fade = 1 - edge_fade(M, 0.4)
    off = -tg * (dark - 0.5) + 0.30 * fade
    ln = apply_hysteresis_threshold(v - off, lo, hi) & R
    sk = skeletonize(ln)
    n, lab, st, _ = cv2.connectedComponentsWithStats(sk.astype(np.uint8), connectivity=8)
    keep = np.zeros(n, bool); keep[1:] = st[1:, 4] >= mm(min_len)
    sk = keep[lab]
    k = thicken(sk, w0) | (thicken(sk, w_dark) & (dark > 0.7))
    return k & R, T


def gen_etch(M, sc=0.31, rim=0.20, period=0.46, gold_w=0.25, quilted=False, ox=60, oy=15, fill=True,
             slim_floor=0.20):
    """g8 stencil: thin black strokes stay as knockouts; fat black zones are engraved with contour lines
    (gold rings parallel to the blob edge every `period` mm) so dark zones read as engraved shadow, not holes."""
    R = block(M)
    S = lum(os.path.join(SRC, 'g8.png'))
    B = quilt(S, M.shape, sc) if quilted else place(S, M.shape, sc, ox=ox, oy=oy)
    blk = cv2.GaussianBlur(B, (0, 0), 0.8) < 0.5
    dt = cv2.distanceTransform(blk.astype(np.uint8), cv2.DIST_L2, 5) / PX
    ring = ((dt - rim) % period) < gold_w
    k = blk & ~((dt > rim) & ring)
    # slim the AI strokes (they come out 0.3-0.45 mm): erode ~0.06 mm per side, but never below a 0.20 mm spine
    k = (cv2.erode(k.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0) \
        | thicken(skeletonize(k), slim_floor)
    if fill:  # the stencil's bright zones are sparse at this scale: add the g7 leaf creases there, lightly
        dens = cv2.GaussianBlur(blk.astype(np.float32), (0, 0), mm(1.5))
        kl, _ = gen_leaf(M, lo=0.36, hi=0.58)
        k |= kl & (dens < 0.12)
    fade = 1 - edge_fade(M, 0.35)
    k &= ~(fade > 0.75)
    return k & R, B


def save_tone_plate():
    L = lum(os.path.join(SRC, 'g7.png'))
    small = cv2.resize(L, (256, 256), interpolation=cv2.INTER_AREA)
    low = cv2.resize(cv2.GaussianBlur(small, (0, 0), 25), L.shape[::-1], interpolation=cv2.INTER_CUBIC)
    F = L / (low + 1e-3) * low.mean()          # remove very-low-frequency lighting, keep mottle + creases
    F = norm(F, 0.5, 99.5)
    Image.fromarray((F * 255).astype(np.uint8)).save('/home/claude/cc/ref/ai_leaf_tone.png')


if __name__ == '__main__':
    M = load_mask()
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('tone', 'all'):
        save_tone_plate()
    if which in ('leaf', 'all'):
        knock, _ = gen_leaf(M)
        foil, rep = enforce(knock, M)
        print('N5 leaf', rep)
        save_all('/home/claude/cc/out/N5_ai-leaf', foil, M, rep,
                 name='AI leaf skin: Nano Banana Pro crinkle plate -> crease knockouts, tone-weighted')
    if which in ('etch', 'all'):
        knock, _ = gen_etch(M)
        foil, rep = enforce(knock, M)
        print('N5b etch', rep)
        save_all('/home/claude/cc/out/N5b_ai-etching', foil, M, rep,
                 name='AI etching: Nano Banana Pro 1-bit crinkle-vein stencil -> knockout')
