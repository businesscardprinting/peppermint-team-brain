"""Per-mark QA: are OUR knockout marks still there (and not invented ones) in the render?
usage: python3 qa_marks.py <comp.png> <ccmask.png> <render> <out_prefix>
Aligns render to comp (affine ECC on CC neighbourhood), then:
 - kept   = share of our knockout marks (components >= min area) whose area is >= 35% covered by render dark
 - invented = share of render dark area inside the window that is > tol px from any of our marks
 - outline = mean distance (px) between our window outline and render's gold silhouette edge
Writes <out_prefix>_marks.jpg: render crop with our marks outlined in cyan, invented dark in magenta.
"""
import sys, json
import numpy as np, cv2


def val(im):
    return cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2].astype(np.float32)


def run(comp_p, mask_p, rend_p, outp):
    comp = cv2.imread(comp_p); H, W = comp.shape[:2]
    rend = cv2.resize(cv2.imread(rend_p), (W, H), interpolation=cv2.INTER_AREA)
    ccm = cv2.imread(mask_p, 0) > 127
    x, y, w, h = cv2.boundingRect(ccm.astype(np.uint8)); pad = int(0.15 * max(w, h))
    x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    cc, m = comp[y0:y1, x0:x1], ccm[y0:y1, x0:x1]
    g1 = cv2.cvtColor(cc, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(rend[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    warp = np.eye(2, 3, dtype=np.float32)
    # coarse-to-fine: translation first, then affine
    for mode in (cv2.MOTION_TRANSLATION, cv2.MOTION_AFFINE):
        try:
            _, warp = cv2.findTransformECC(cv2.GaussianBlur(g1, (0, 0), 3), cv2.GaussianBlur(g2, (0, 0), 3), warp, mode,
                                           (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), None, 5)
        except cv2.error:
            pass
    big = rend
    # warp full render into comp crop frame
    full = np.float32([[warp[0, 0], warp[0, 1], warp[0, 2]], [warp[1, 0], warp[1, 1], warp[1, 2]]])
    rc = cv2.warpAffine(big[y0:y1, x0:x1], full, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                        borderMode=cv2.BORDER_REPLICATE)
    s = max(1, int(round(w / 350)))
    inner = cv2.erode(m.astype(np.uint8), np.ones((2 * s + 1, 2 * s + 1), np.uint8)) > 0
    v1, v2 = val(cc), val(rc)
    k1 = (v1 < 0.40 * np.percentile(v1[inner], 70)) & inner
    k2 = (v2 < 0.40 * np.percentile(v2[inner], 70)) & inner
    k1 = cv2.morphologyEx(k1.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
    k2 = cv2.morphologyEx(k2.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
    minA = max(6, int((w / 900) ** 2 * 60))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k1.astype(np.uint8), connectivity=8)
    k2d = cv2.dilate(k2.astype(np.uint8), np.ones((2 * s + 1, 2 * s + 1), np.uint8)) > 0
    tot = kept = 0; kept_area = tot_area = 0
    for i in range(1, n):
        if st[i, 4] < minA:
            continue
        comp_i = lab == i
        cov = (comp_i & k2d).sum() / st[i, 4]
        tot += 1; tot_area += st[i, 4]
        if cov >= 0.35:
            kept += 1; kept_area += st[i, 4]
    k1d = cv2.dilate(k1.astype(np.uint8), np.ones((4 * s + 1, 4 * s + 1), np.uint8)) > 0
    inv = k2 & ~k1d
    invented = inv.sum() / max(1, k2.sum())
    # outline: window edge of ours vs render gold silhouette
    gold2 = (v2 > 0.40 * np.percentile(v2[inner], 70))
    reg = cv2.dilate(m.astype(np.uint8), np.ones((8 * s + 1, 8 * s + 1), np.uint8)) > 0
    sil2 = cv2.morphologyEx((gold2 & reg).astype(np.uint8), cv2.MORPH_CLOSE,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (8 * s + 1, 8 * s + 1))) > 0
    e1 = cv2.Canny(m.astype(np.uint8) * 255, 50, 150) > 0
    e2 = cv2.Canny(sil2.astype(np.uint8) * 255, 50, 150) > 0
    dt2 = cv2.distanceTransform((~e2).astype(np.uint8), cv2.DIST_L2, 5)
    od = dt2[e1]
    met = dict(marks_total=int(tot), marks_kept=round(kept / max(1, tot), 3), area_kept=round(kept_area / max(1, tot_area), 3),
               invented_dark=round(float(invented), 3), outline_mean_px=round(float(od.mean()), 2),
               outline_p95_px=round(float(np.percentile(od, 95)), 2), cc_width_px=int(w), tol_px=s,
               shift=[round(float(warp[0, 2]), 1), round(float(warp[1, 2]), 1)])
    ov = rc.copy()
    cnts, _ = cv2.findContours(k1.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(ov, cnts, -1, (255, 255, 0), 1)
    ov[inv] = (255, 0, 255)
    cnt_o, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(ov, cnt_o, -1, (0, 255, 0), 1)
    cv2.imwrite(outp + '_marks.jpg', ov, [cv2.IMWRITE_JPEG_QUALITY, 92])
    cv2.imwrite(outp + '_aligned.jpg', np.concatenate([cc, rc], 1), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(json.dumps(met))


if __name__ == '__main__':
    run(*sys.argv[1:5])
