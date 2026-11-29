"""PP-2026-0781 Curtiss CC knockout-pattern harness (17 Oct 2026).

Convention: a pattern is a boolean array KNOCK (True = foil/ink removed, black paper shows) on the
CC canvas from load_mask(). Run enforce() before rendering; it applies house foil rules.

    import sys; sys.path.insert(0,'/home/claude/cc'); from cc_lib import *
    M = load_mask()                        # True inside the CC window, 40 px/mm, 26 mm tall CC
    knock = my_generator(M.shape)          # bool, same shape
    foil, rep = enforce(knock, M)          # foil = bool plate (True = gold), rep = metrics dict
    save_all('/home/claude/cc/out/N1_name', foil, M, rep)   # writes _2d.png, _foil.png, _ink.png, _plate.png, _loupe.png, _rep.json

Rules (house spec v2): knockout target 0.25 mm / floor 0.15 mm (we hold 0.16); foil line target 0.15 / floor 0.10;
specks and islands < 0.08 mm^2 removed. Metallic INK variant: knockouts >= 0.25 mm so ink can't fill them.
"""
import json, os
import numpy as np, cv2
from PIL import Image

PX = 40  # px per mm
HERE = os.path.dirname(os.path.abspath(__file__))


def mm(v):
    return v * PX


def load_mask():
    return np.load(os.path.join(HERE, 'ccmask.npy'))


def block(M, spread_mm=1.5):
    k = int(round(mm(spread_mm)))
    return cv2.dilate(M.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))) > 0


def _disk(d_px):
    d = max(1, int(round(d_px)))
    if d % 2 == 0:
        d += 1
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))


def _open(a, d_px):
    return cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_OPEN, _disk(d_px)) > 0


def _drop_small(a, min_px):
    n, lab, st, _ = cv2.connectedComponentsWithStats(a.astype(np.uint8), connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, 4] >= min_px
    return keep[lab]


def widths(a):
    """Stroke widths (mm) sampled on the medial axis of a boolean array."""
    if a.sum() == 0:
        return np.array([0.0])
    dt = cv2.distanceTransform(a.astype(np.uint8), cv2.DIST_L2, 5)
    try:
        from skimage.morphology import skeletonize
        sk = skeletonize(a)
    except Exception:
        sk = (dt >= cv2.dilate(dt, np.ones((3, 3)))) & a
    # prune skeleton ends (tips always read thin; they are rounded tips, not thin lines)
    k = np.ones((3, 3), np.float32)
    for _ in range(int(PX * 0.12)):
        nb = cv2.filter2D(sk.astype(np.float32), -1, k) - sk
        sk = sk & (nb > 1)
    w = 2 * dt[sk] / PX
    return w[w > 0] if (w > 0).any() else np.array([0.0])


def enforce(knock, M, min_knock_mm=0.16, min_foil_mm=0.15, island_mm2=0.08, ink=False):
    if ink:
        min_knock_mm = max(min_knock_mm, 0.25)
    R = block(M)
    knock = knock.astype(bool) & R
    k0 = knock[M].mean()
    if ink:  # fatten every knockout so ink can't flood it closed (instead of deleting the thin ones)
        knock = cv2.dilate(knock.astype(np.uint8), _disk(mm(0.10))) > 0
        knock &= R
    knock = _open(knock, mm(min_knock_mm))                 # knockouts thinner than the floor would fill in: drop them
    foil = R & ~knock
    foil = _open(foil, mm(min_foil_mm)) & R                # foil slivers/necks under the floor break off: drop them
    isl = int(round(island_mm2 * PX * PX))
    foil = _drop_small(foil, isl) & R                      # loose foil flecks
    holes = R & ~foil
    holes = _drop_small(holes, isl)                         # pin-holes that would fill
    foil = R & ~holes
    kn = R & ~foil
    kw = widths(kn & M)
    fw = widths(foil & M)
    rep = dict(black_pct=round(100 * float(kn[M].mean()), 1), black_pct_before_cleanup=round(100 * float(k0), 1),
               knock_mm=dict(p5=round(float(np.percentile(kw, 5)), 3), median=round(float(np.median(kw)), 3)),
               foil_mm=dict(p5=round(float(np.percentile(fw, 5)), 3), median=round(float(np.median(fw)), 3)),
               rules=dict(min_knock_mm=min_knock_mm, min_foil_mm=min_foil_mm, island_mm2=island_mm2, ink=ink))
    return foil, rep


# ---------------------------------------------------------------- rendering
def _noise(shape, sigma_px, seed, amp=1.0):
    r = np.random.default_rng(seed)
    h, w = shape
    s = max(1, int(sigma_px))
    small = r.standard_normal((h // s + 4, w // s + 4)).astype(np.float32)
    big = cv2.resize(small, (w + 4 * s, h + 4 * s), interpolation=cv2.INTER_CUBIC)[:h, :w]
    big = cv2.GaussianBlur(big, (0, 0), max(0.6, sigma_px / 3))
    big = (big - big.mean()) / (big.std() + 1e-6)
    return big * amp


def _paper(shape, seed=1, base=20.0):
    tooth = _noise(shape, 1.2, seed, 4.0) + _noise(shape, 6, seed + 1, 2.5)
    p = base + tooth
    return np.dstack([p, p, p * 1.02])


def _inner_shadow(M, dx_mm=0.35, dy_mm=0.45, blur_mm=0.35, strength=0.75):
    dx, dy = int(mm(dx_mm)), int(mm(dy_mm))
    sh = np.zeros_like(M)
    sh[dy:, dx:] = M[:-dy, :-dx]
    s = (M & ~sh).astype(np.float32)
    s = cv2.GaussianBlur(s, (0, 0), mm(blur_mm))
    return 1 - strength * np.clip(s * 1.6, 0, 1) * M


GOLD_179M = np.array([150, 118, 62], np.float32)       # screen stand-in for muted antique gold
GOLD_BRIGHT = np.array([196, 160, 86], np.float32)     # second, brighter gold (two-foil options)


def render_flat(foil, M, gold=GOLD_179M, foil2=None, gold2=GOLD_BRIGHT):
    h, w = M.shape
    img = np.zeros((h, w, 3), np.float32) + 20
    g = np.zeros((h, w, 3), np.float32) + gold
    if foil2 is not None:
        g[foil2] = gold2
    vis = foil & M
    img[vis] = g[vis]
    if foil2 is not None:
        img[foil2 & M] = gold2
    img *= _inner_shadow(M, 0.25, 0.3, 0.2, 0.5)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def _ramp(t, stops):
    t = np.clip(t, 0, 1)
    xs = np.array([s[0] for s in stops])
    out = np.zeros(t.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(t, xs, [s[1][c] for s in stops])
    return out


ANTIQUE = [(0, (58, 40, 18)), (0.35, (122, 90, 42)), (0.62, (171, 134, 70)), (0.85, (214, 180, 110)), (1, (240, 214, 150))]
BRIGHT = [(0, (80, 58, 22)), (0.35, (160, 124, 52)), (0.62, (210, 172, 84)), (0.85, (238, 210, 130)), (1, (252, 236, 178))]


def render_foil(foil, M, seed=7, stops=ANTIQUE, foil2=None, stops2=BRIGHT):
    """Macro photo-style simulation: black uncoated face, window cut, foil sheen moving with the light."""
    h, w = M.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    paper = _paper((h, w), seed)
    light = 0.5 + 0.28 * np.sin((xx * 0.6 + yy) / (w * 0.9) * np.pi) + 0.16 * _noise((h, w), mm(4), seed + 3)
    brushed = cv2.GaussianBlur(_noise((h, w), 1, seed + 4), (0, 0), sigmaX=mm(0.6), sigmaY=0.6) * 0.9
    t = light + 0.06 * brushed + 0.05 * _noise((h, w), mm(0.4), seed + 5)
    # stamped-foil edge: the die presses the foil down, a thin dark rim and a lit lip
    fe = foil.astype(np.float32)
    edge = cv2.GaussianBlur(fe, (0, 0), mm(0.05)) - cv2.GaussianBlur(fe, (0, 0), mm(0.12))
    lip = np.roll(np.roll(fe, -2, 0), -2, 1) - fe
    t = t + 0.25 * np.clip(-lip, 0, 1) - 0.18 * np.clip(lip, 0, 1)
    g = _ramp(t, stops)
    if foil2 is not None:
        g2 = _ramp(t + 0.04, stops2)
        g[foil2] = g2[foil2]
    img = paper.copy()
    inside = M & foil
    img[inside] = g[inside]
    img[M & ~foil] = paper[M & ~foil] * 0.82  # recessed middle ply, a touch darker
    img *= _inner_shadow(M)[..., None]
    # lit cut wall on the shadow-free side (bottom-right inner edge of the face ply)
    dx, dy = int(mm(0.12)), int(mm(0.14))
    sh = np.zeros_like(M); sh[:-dy, :-dx] = M[dy:, dx:]
    wall = cv2.GaussianBlur((M & ~sh).astype(np.float32), (0, 0), 1.2)
    img += (wall * 26)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def render_ink(foil, M, seed=7, ink=(132, 108, 64)):
    """Metallic gold ink on black uncoated: sinks in, muted, mottled by the paper tooth, faint sheen."""
    h, w = M.shape
    paper = _paper((h, w), seed)
    tooth = _noise((h, w), 1.0, seed + 9) * 0.5 + _noise((h, w), 3, seed + 10) * 0.5
    cover = np.clip(0.80 + 0.12 * tooth, 0.45, 1.0)
    sheen = 1 + 0.07 * _noise((h, w), mm(4), seed + 11)
    inkc = np.array(ink, np.float32)[None, None] * sheen[..., None]
    img = paper.copy()
    a = (foil & M).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), 0.8) * cover
    img = img * (1 - a[..., None]) + inkc * a[..., None]
    img[M & ~foil] *= 0.82
    img *= _inner_shadow(M)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def plate(foil, M):
    """Production view: black = foil (K100), white = no foil, red line = CC window cut."""
    R = block(M)
    img = np.full(M.shape + (3,), 255, np.uint8)
    img[foil & R] = 0
    edge = cv2.morphologyEx(M.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    img[edge] = (220, 30, 60)
    return img


def loupe(img, M, cx=0.30, cy=0.30, size_mm=6.0, scale=4):
    h, w = M.shape
    s = int(mm(size_mm))
    x0, y0 = int(w * cx) - s // 2, int(h * cy) - s // 2
    c = img[y0:y0 + s, x0:x0 + s]
    return cv2.resize(c, (s * scale // 2, s * scale // 2), interpolation=cv2.INTER_NEAREST if scale > 3 else cv2.INTER_LINEAR)


def save_all(prefix, foil, M, rep, name='', foil2=None, ink_ok=True):
    os.makedirs(os.path.dirname(prefix), exist_ok=True)
    Image.fromarray(render_flat(foil, M, foil2=foil2)).save(prefix + '_2d.png')
    f = render_foil(foil, M, foil2=foil2)
    Image.fromarray(f).save(prefix + '_foil.png')
    Image.fromarray(loupe(f, M)).save(prefix + '_loupe.png')
    if ink_ok:
        fi, ri = enforce(~foil, M, ink=True)
        Image.fromarray(render_ink(fi, M)).save(prefix + '_ink.png')
        rep['ink_variant'] = ri
    Image.fromarray(plate(foil, M)).save(prefix + '_plate.png')
    np.save(prefix + '_foil.npy', np.packbits(foil))
    if foil2 is not None:
        np.save(prefix + '_foil2.npy', np.packbits(foil2))
    rep['name'] = name
    json.dump(rep, open(prefix + '_rep.json', 'w'), indent=1)
    return rep


def mockup_tone(M):
    """Andre's mockup texture (luminance inside his CC), warped by bbox onto our CC, 0..1, gaps inpainted."""
    im = np.array(Image.open(os.path.join(HERE, 'ref/0a9cd035-image.png')).convert('RGB'))
    top = im[:500]
    hsv = cv2.cvtColor(top, cv2.COLOR_RGB2HSV)
    gold = (hsv[..., 1] > 70) & (hsv[..., 2] > 45) & (hsv[..., 0] > 8) & (hsv[..., 0] < 30)
    x0, y0, x1, y1 = 618, 76, 902, 367
    L = cv2.cvtColor(top, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32)[y0:y1, x0:x1]
    g = gold[y0:y1, x0:x1].astype(np.uint8)
    g = cv2.erode(g, np.ones((3, 3), np.uint8))
    L8 = np.clip(L, 0, 255).astype(np.uint8)
    L8 = cv2.inpaint(L8, (1 - g).astype(np.uint8), 7, cv2.INPAINT_TELEA)
    ys, xs = np.where(M)
    bw, bh = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    T = cv2.resize(L8, (bw, bh), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    out = np.full(M.shape, float(np.median(T)), np.float32)
    out[ys.min():ys.min() + bh, xs.min():xs.min() + bw] = T
    return out
