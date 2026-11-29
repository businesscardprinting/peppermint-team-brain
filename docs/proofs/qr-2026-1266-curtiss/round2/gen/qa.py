"""QA: does a render keep OUR exact CC (outline + knockout pattern)?
usage: python3 qa.py <comp.png> <ccmask.png> <render.(png|jpg)> <out_prefix>
Prints JSON metrics; writes <out_prefix>_qa.jpg (comp crop | render crop | edge overlay).
"""
import sys, json
import numpy as np, cv2


def val(img_bgr):
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)[..., 2].astype(np.float32)


def gold_mask(img_bgr, region, win=None):
    v = val(img_bgr)
    ref = np.percentile(v[win if win is not None else region], 70)
    return (v > 0.38 * ref) & region


def dark_map(img_bgr, win, sig):
    v = val(img_bgr)
    ref = np.percentile(v[win], 70)
    d = np.clip((0.45 * ref - v) / (0.45 * ref), 0, 1)
    return cv2.GaussianBlur(d, (0, 0), sig)


def tol_match(a, b, tol):
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * tol + 1, 2 * tol + 1))
    bd = cv2.dilate(b.astype(np.uint8), k) > 0
    ad = cv2.dilate(a.astype(np.uint8), k) > 0
    p = (a & bd).sum() / max(1, a.sum())
    r = (b & ad).sum() / max(1, b.sum())
    return p, r, 2 * p * r / max(1e-6, p + r)


def run(comp_p, mask_p, rend_p, outp):
    comp = cv2.imread(comp_p)
    H, W = comp.shape[:2]
    rend = cv2.imread(rend_p)
    rend = cv2.resize(rend, (W, H), interpolation=cv2.INTER_AREA)
    ccm = cv2.imread(mask_p, 0) > 127
    x, y, w, h = cv2.boundingRect(ccm.astype(np.uint8))
    pad = int(0.25 * max(w, h))
    x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    # local alignment (affine) on the CC neighbourhood so a global 2-5 px shift is not counted as drift
    g1 = cv2.cvtColor(comp, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32) / 255
    g2 = cv2.cvtColor(rend, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32) / 255
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        _, warp = cv2.findTransformECC(cv2.GaussianBlur(g1, (0, 0), 2), cv2.GaussianBlur(g2, (0, 0), 2), warp,
                                       cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
        aligned = True
    except cv2.error:
        aligned = False
    rc = rend[y0:y1, x0:x1]
    rc = cv2.warpAffine(rc, warp, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    cc = comp[y0:y1, x0:x1]
    m = ccm[y0:y1, x0:x1]
    s = max(1, int(round(w / 400)))  # tolerance scales with CC size
    reg = cv2.dilate(m.astype(np.uint8), np.ones((2 * s + 1, 2 * s + 1), np.uint8)) > 0
    inner = cv2.erode(m.astype(np.uint8), np.ones((2 * s + 1, 2 * s + 1), np.uint8)) > 0

    def edges(img):
        g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
        return (cv2.Canny(g, 30, 90) > 0) & reg

    e1, e2 = edges(cc), edges(rc)
    ep, er, ef = tol_match(e2, e1, s)
    # knockout pattern (dark pixels inside the window)
    k1 = ~gold_mask(cc, inner) & inner
    k2 = ~gold_mask(rc, inner) & inner
    d1, d2 = dark_map(cc, inner, s * 0.6)[inner], dark_map(rc, inner, s * 0.6)[inner]
    corr = float(np.corrcoef(d1, d2)[0, 1])
    k_iou = (k1 & k2).sum() / max(1, (k1 | k2).sum())
    kp, kr, kf = tol_match(k2, k1, s)
    # silhouette: gold closed into a solid shape, compared over the whole neighbourhood
    full = np.ones_like(m)
    def sil(img):
        gm = gold_mask(img, reg, inner)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (6 * s + 1, 6 * s + 1))
        return cv2.morphologyEx(gm.astype(np.uint8), cv2.MORPH_CLOSE, k) > 0
    s1, s2 = sil(cc), sil(rc)
    sil_iou = (s1 & s2).sum() / max(1, (s1 | s2).sum())
    met = dict(pattern_corr=round(corr, 3), aligned=aligned, warp=np.round(warp, 3).tolist(), tol_px=s, edge_f=round(float(ef), 3),
               edge_p=round(float(ep), 3), edge_r=round(float(er), 3), knock_f=round(float(kf), 3),
               knock_iou=round(float(k_iou), 3), sil_iou=round(float(sil_iou), 3),
               black_pct_comp=round(float(k1.sum() / max(1, inner.sum())), 3),
               black_pct_rend=round(float(k2.sum() / max(1, inner.sum())), 3))
    ov = np.zeros_like(cc)
    ov[..., 1] = e1 * 255  # green = our edges
    ov[..., 2] = e2 * 255  # red = render edges (yellow = overlap)
    sheet = np.concatenate([cc, rc, ov], 1)
    if sheet.shape[1] > 3000:
        f = 3000 / sheet.shape[1]
        sheet = cv2.resize(sheet, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    cv2.imwrite(outp + '_qa.jpg', sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(json.dumps(met))
    return met


if __name__ == '__main__':
    run(*sys.argv[1:5])
