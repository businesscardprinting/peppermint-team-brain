"""Hybrid build sim: knocked-out foil + a sculpted (multi-level) texture in the same foil die.
height: float array 0..1 (relief inside the foil). Light from top-left. Same look language as cc_lib.render_foil."""
import sys
sys.path.insert(0, '/home/claude/cc')
from cc_lib import *
from cc_lib import _paper, _noise, _inner_shadow, _ramp


def render_relief(foil, M, height, seed=7, depth=2.2, stops=ANTIQUE, ink=False):
    h, w = M.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    H = cv2.GaussianBlur(height.astype(np.float32), (0, 0), 1.2) * depth
    gy, gx = np.gradient(H)
    nz = 1.0 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    nx, ny = -gx * nz, -gy * nz
    L = np.array([-0.55, -0.6, 0.58]); L = L / np.linalg.norm(L)
    diff = nx * L[0] + ny * L[1] + nz * L[2]
    # specular-ish (foil is mirror-like: small normal changes = big tone changes)
    Hh = L + np.array([0, 0, 1.0]); Hh = Hh / np.linalg.norm(Hh)
    spec = np.clip(nx * Hh[0] + ny * Hh[1] + nz * Hh[2], 0, 1) ** (18 if not ink else 4)
    light = 0.42 + 0.22 * np.sin((xx * 0.6 + yy) / (w * 0.9) * np.pi) + 0.10 * _noise((h, w), mm(4), seed + 3)
    t = light + (0.9 if not ink else 0.35) * (diff - diff.mean()) + (0.45 if not ink else 0.12) * spec
    g = _ramp(t, stops)
    if ink:
        g = g * 0.62 + np.array([40, 34, 22], np.float32)
        g *= (1 + 0.10 * _noise((h, w), 1.0, seed + 9))[..., None]
    paper = _paper((h, w), seed)
    img = paper.copy()
    inside = M & foil
    img[inside] = g[inside]
    img[M & ~foil] = paper[M & ~foil] * 0.82
    img *= _inner_shadow(M)[..., None]
    dx, dy = int(mm(0.12)), int(mm(0.14))
    sh = np.zeros_like(M); sh[:-dy, :-dx] = M[dy:, dx:]
    wall = cv2.GaussianBlur((M & ~sh).astype(np.float32), (0, 0), 1.2)
    img += (wall * 26)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)

ANTIQUE_DEEP = [(0, (40, 28, 12)), (0.35, (98, 72, 34)), (0.62, (146, 112, 58)), (0.85, (190, 156, 94)), (1, (226, 198, 140))]
# warmer, redder antique gold (QA 17 Oct: sims read too brassy vs his mockup)
ANTIQUE_WARM = [(0, (44, 25, 9)), (0.35, (110, 68, 28)), (0.62, (163, 110, 50)), (0.85, (206, 154, 84)), (1, (238, 196, 130))]
