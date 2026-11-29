"""PP-2026-0781 photo-sim composites: exact card face perspective-warped onto a slate scene.
Writes composite PNG + CC-region mask (in output pixels) for QA.
usage: python3 scene.py <option> <view: a|b>
"""
import sys, os
import numpy as np, cv2
from PIL import Image

HERE = '/home/claude/cc'
OUT = os.path.join(HERE, 'renders', 'work')
os.makedirs(OUT, exist_ok=True)
PX = 40
CW, CH = 88.9, 50.8
W_FACE, H_FACE = 3556, 2032


def card_cc_mask():
    M = np.load(os.path.join(HERE, 'ccmask.npy'))
    ys, xs = np.where(M); y0, x0 = ys.min(), xs.min(); ww = xs.max() - x0 + 1
    ox = W_FACE // 2 - ww // 2 - x0; oy = int(7.0 * PX) - y0
    big = np.zeros((H_FACE, W_FACE), np.uint8)
    h, w = M.shape
    big[oy:oy + h, ox:ox + w][M] = 255
    return big


def fbm(shape, scales, seed, weights=None):
    rng = np.random.default_rng(seed)
    H, W = shape
    acc = np.zeros(shape, np.float32)
    weights = weights or [1.0] * len(scales)
    for s, wgt in zip(scales, weights):
        h, w = max(2, int(H / s)), max(2, int(W / s))
        n = rng.standard_normal((h, w)).astype(np.float32)
        acc += wgt * cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)
    acc -= acc.mean(); acc /= acc.std() + 1e-6
    return acc


def slate(W, H, seed, light=(0.25, 0.15)):
    n = fbm((H, W), [400, 160, 60, 20, 6, 2], seed, [1.0, 0.8, 0.6, 0.45, 0.35, 0.3])
    # cleft strata: stretched noise along a diagonal
    s = fbm((H // 8, W), [30, 10, 3], seed + 1)
    s = cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)
    rot = cv2.getRotationMatrix2D((W / 2, H / 2), 14, 1.4)
    s = cv2.warpAffine(s, rot, (W, H), borderMode=cv2.BORDER_REFLECT)
    v = 0.5 + 0.09 * n + 0.03 * s
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(xx / W - light[0], yy / H - light[1])
    lgt = 1.15 - 0.75 * np.clip(d, 0, 1.2)
    v = np.clip(v * lgt, 0, 1)
    base = np.array([34, 33, 32], np.float32)  # warm charcoal slate
    img = base[None, None, :] * (v[..., None] / 0.5)
    tint = fbm((H, W), [300, 80], seed + 2)[..., None] * np.array([1.2, 0.8, 0.2])
    return np.clip(img + tint, 0, 255)


def rotz(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def project(P, yaw, elev, dist, f, target):
    """P: Nx3 mm on card (x right, y down on card face, z up). Camera looks at `target` from elevation."""
    R = rotz(np.radians(yaw))
    Q = (R @ P.T).T - target
    e = np.radians(elev)
    # camera in front (towards +y of world after rotation = bottom of card), above
    cam = np.array([0, dist * np.cos(e), dist * np.sin(e)])
    fwd = -cam / np.linalg.norm(cam)
    up0 = np.array([0, 0, 1.0])
    right = np.cross(fwd, up0); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    rel = Q - cam
    xc = rel @ right; yc = rel @ up; zc = rel @ fwd
    return np.stack([-f * xc / zc, -f * yc / zc], 1)


def build(option, view):
    face = np.array(Image.open(os.path.join(HERE, 'cards', f'{option}_card.png')).convert('RGB')).astype(np.float32)
    ccm = card_cc_mask()
    W, H = (3600, 2400) if view == 'c' else (2400, 1600)
    if view == 'c':   # tight three-quarter, whole card nearly fills frame (CC big enough to survive the AI pass)
        yaw, elev, dist, f = -8, 40, 380, 2600
        target = np.array([0, 0, 0.0]); centre = (W * 0.5, H * 0.5)
        light = (0.22, 0.10)
    elif view == 'a':   # three-quarter, whole card on slate
        yaw, elev, dist, f = -10, 36, 380, 2600
        target = np.array([0, 0, 0.0]); centre = (W * 0.5, H * 0.52)
        light = (0.22, 0.10)
    else:             # macro on the CC, low raking angle
        yaw, elev, dist, f = -16, 38, 230, 2200
        target = np.array([0, -5.4, 0.0]); centre = (W * 0.5, H * 0.47)
        light = (0.05, 0.05)
    hx, hy, T = CW / 2, CH / 2, 1.2
    top = np.array([[-hx, -hy, 0], [hx, -hy, 0], [hx, hy, 0], [-hx, hy, 0]])
    bot = top - np.array([0, 0, T])
    # card face y is down; in world we treat card +y (down the face) as towards camera (+y). OK as is.
    pt = project(top, yaw, elev, dist, 1.0, target)
    pb = project(bot, yaw, elev, dist, 1.0, target)
    if view in ('a', 'c'):
        k = (W * (0.86 if view == 'c' else 0.70)) / (pt[:, 0].max() - pt[:, 0].min())
    else:
        # CC centre + CC box (23 x 26 mm) should fill ~62% of frame height
        box = np.array([[-11.5, -18.4, 0], [11.5, -18.4, 0], [11.5, 7.6, 0], [-11.5, 7.6, 0]])
        pc = project(box, yaw, elev, dist, 1.0, target)
        k = (H * 0.56) / (pc[:, 1].max() - pc[:, 1].min())
    pt = pt * k; pb = pb * k
    sh_ = np.array(centre) - (pt.max(0) + pt.min(0)) / 2 if view in ('a', 'c') else np.array(centre) - (pc.max(0) + pc.min(0)) / 2 * k
    pt = pt + sh_; pb = pb + sh_

    bg = slate(W, H, 11 if view == 'b' else 7, light)
    # shadow: footprint pushed away from the light
    foot = np.zeros((H, W), np.float32)
    cv2.fillPoly(foot, [pb.astype(np.int32)], 1.0)
    sd = np.array([1 - light[0] * 2, 1 - light[1] * 2]); sd = sd / np.linalg.norm(sd)
    off = (sd * {'a': 22, 'b': 40, 'c': 30}[view]).astype(np.float32)
    Mo = np.float32([[1, 0, off[0]], [0, 1, off[1]]])
    soft = cv2.GaussianBlur(cv2.warpAffine(foot, Mo, (W, H)), (0, 0), {'a': 40, 'b': 70, 'c': 55}[view])
    contact = cv2.GaussianBlur(foot, (0, 0), 5)
    bg *= (1 - 0.55 * soft - 0.35 * contact)[..., None]

    # card edges (visible side faces: those whose bottom edge lies below the top edge on screen)
    edge_col = np.array([20, 20, 21], np.float32)
    for i in range(4):
        j = (i + 1) % 4
        quad = np.array([pt[i], pt[j], pb[j], pb[i]])
        # visible if the side normal faces camera: approximate via screen-space ordering
        n_out = (pt[i] + pt[j]) / 2 - pt.mean(0)
        if n_out[1] > 0 or abs(n_out[0]) > abs(n_out[1]) * 1.5 and n_out[0] * (1 if yaw > 0 else -1) < 0:
            m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [quad.astype(np.int32)], 1.0)
            m = cv2.GaussianBlur(m, (0, 0), 0.7)
            shade = 1.0 if n_out[1] > 0 else 0.75
            bg = bg * (1 - m[..., None]) + (edge_col * shade)[None, None] * m[..., None]

    src = np.float32([[0, 0], [W_FACE, 0], [W_FACE, H_FACE], [0, H_FACE]])
    Hm = cv2.getPerspectiveTransform(src, pt.astype(np.float32))
    # pre-filter for downscale
    scale = np.sqrt(abs(cv2.contourArea(pt.astype(np.float32))) / (W_FACE * H_FACE))
    sig = max(0.0, 0.45 / max(scale, 1e-3) - 0.5)
    fsrc = cv2.GaussianBlur(face, (0, 0), sig) if sig > 0.3 else face
    warped = cv2.warpPerspective(fsrc, Hm, (W, H), flags=cv2.INTER_CUBIC)
    alpha = cv2.warpPerspective(np.ones((H_FACE, W_FACE), np.float32), Hm, (W, H), flags=cv2.INTER_LINEAR)
    ccw = cv2.warpPerspective(ccm, Hm, (W, H), flags=cv2.INTER_LINEAR)
    # light falloff across the card face
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(xx / W - light[0], yy / H - light[1])
    lg = (1.18 - 0.45 * np.clip(d, 0, 1.3))[..., None]
    warped = warped * lg
    # thin bright top edge highlight on near edge (paper edge catching light)
    out = bg * (1 - alpha[..., None]) + warped * alpha[..., None]
    out = np.clip(out, 0, 255).astype(np.uint8)
    tag = f'{option}_{view}'
    Image.fromarray(out).save(os.path.join(OUT, tag + '_comp.png'))
    cv2.imwrite(os.path.join(OUT, tag + '_ccmask.png'), ccw)
    np.save(os.path.join(OUT, tag + '_H.npy'), Hm)
    print(tag, 'cc bbox', cv2.boundingRect((ccw > 127).astype(np.uint8)), 'scale', round(scale, 3))


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
