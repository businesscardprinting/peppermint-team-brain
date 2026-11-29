#!/usr/bin/env python3
"""PP-2026-0782 self-check (fresh eyes): plate hygiene + pixel registration of every plate against her file.
v02 additions: back flood CMYK sampled from the separations, K20 type core CMY = 0, back vs v01 K-channel diff, front plates vs v01 render diff.
Run: PP_V=v02 python3 -I check0782.py <her.ai>"""
import os, re, sys, json, pikepdf, pymupdf, numpy as np
from scipy import ndimage
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out')
sys.path.insert(0, D); import build0782 as B
SRC = sys.argv[1]; DPI = 600; s = DPI / 72
R = {}

def hygiene(path):
    pdf = pikepdf.open(path); pg = pdf.pages[0]; r = {}
    toks, fonts, cs, imgs, ops = set(), 0, set(), 0, set()
    def walk_res(res, seen):
        nonlocal fonts, imgs
        if res is None: return
        if '/Font' in res: fonts += len(res.Font)
        for k, v in (res.get('/ColorSpace') or {}).items(): cs.add(str(v if isinstance(v, pikepdf.Name) else v[0]))
        for k, v in (res.get('/Shading') or {}).items(): cs.add('sh:' + str(v.ColorSpace))
        for k, xo in (res.get('/XObject') or {}).items():
            if xo.objgen in seen: continue
            seen.add(xo.objgen)
            if xo.get('/Subtype') == '/Image': imgs += 1; continue
            g = xo.get('/Group')
            if g is not None and '/CS' in g: cs.add('group:' + str(g.CS))
            ops.update(re.findall(rb'(?<![A-Za-z/])(rg|RG|g|G|BT|Tj|TJ|BDC)(?![A-Za-z])', xo.read_bytes()))
            walk_res(xo.get('/Resources'), seen)
    walk_res(pg.Resources, set())
    ops.update(re.findall(rb'(?<![A-Za-z/])(rg|RG|g|G|BT|Tj|TJ|BDC)(?![A-Za-z])', pg.Contents.read_bytes()))
    r.update(pages=len(pdf.pages), fonts=fonts, images=imgs, colorspaces=sorted(cs), rgb_gray_or_text_ops=sorted(o.decode() for o in ops),
             icc=any(isinstance(o, pikepdf.Array) and len(o) and o[0] == '/ICCBased' for o in pdf.objects),
             separation_or_devicen=any(isinstance(o, pikepdf.Array) and len(o) and o[0] in ('/Separation', '/DeviceN') for o in pdf.objects),
             ocg='/OCProperties' in pdf.Root, pieceinfo='/PieceInfo' in pg,
             media=[float(v) for v in pg.MediaBox], trim=[float(v) for v in pg.TrimBox], bleed=[float(v) for v in pg.BleedBox],
             title=str(pdf.docinfo.get('/Title')))
    d = pymupdf.open(path); r['live_text_chars'] = len(d[0].get_text().strip())
    return r

def src_layer(i, layer):
    """Her page i with only <layer> visible, full page (her 3 mm-bleed frame), gray."""
    d = pymupdf.open(SRC)
    for it in d.layer_ui_configs(): d.set_layer_ui_config(it['number'], 0 if it['text'] == layer else 2)
    pix = d[i].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)

def plate(name, her_frame=True):
    """Our plate rendered; her_frame=True places it in her page geometry (her trim = our trim) so pixels line up."""
    src = pymupdf.open(os.path.join(O, name))
    if her_frame:
        hd = pymupdf.open(SRC); W, H = hd[0].rect.width, hd[0].rect.height
        d = pymupdf.open(); pg = d.new_page(width=W, height=H)
        x0, y0 = B.SRC_TRIM[0] - B.BL, H - (B.SRC_TRIM[1] - B.BL) - (B.TH + 2 * B.BL)
        pg.show_pdf_page(pymupdf.Rect(x0, y0, x0 + B.TW + 2 * B.BL, y0 + B.TH + 2 * B.BL), src, 0)
    else: d = src
    pix = d[0].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)

def cmyk(path):
    pix = pymupdf.open(path)[0].get_pixmap(dpi=DPI, colorspace=pymupdf.csCMYK, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 4).astype(int)

if __name__ == '__main__':
    for k, f in B.FILES.items(): R[k] = hygiene(os.path.join(O, f))
    # foil mask: only K100 (0/0/0/100) colour operators?
    _fp = pikepdf.open(os.path.join(O, B.FILES['front_foil'])); fb = _fp.pages[0].Contents.read_bytes()
    R['foil_colour_ops'] = sorted(set(m.decode() for m in re.findall(rb'[\d. ]+ (?:k|K|scn|SCN|g|G)\b', fb)))
    # registration: her foil layer vs our mask
    a = src_layer(0, 'FRONT-Silver Raised Foil'); b = plate(B.FILES['front_foil'])
    fr = (slice(int((B.SRC_TRIM[1]-B.BL)*s)+2, int((B.SRC_TRIM[1]+B.TH+B.BL)*s)-2), slice(int((B.SRC_TRIM[0]-B.BL)*s)+2, int((B.SRC_TRIM[0]+B.TW+B.BL)*s)-2))
    a, b = a[fr] < 128, b[fr] < 128; h, w = a.shape
    R['foil_vs_her_layer'] = dict(her_px=int(a.sum()), ours_px=int(b.sum()), iou=round(float((a & b).sum() / max((a | b).sum(), 1)), 5),
                                  xor_px=int((a ^ b).sum()), shape=[h, w])
    best = min(((int((np.roll(np.roll(b, dy, 0), dx, 1) ^ a).sum()), dx, dy) for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)))
    R['foil_best_shift_px'] = dict(xor=best[0], dx=best[1], dy=best[2])
    # front CMYK flood covers the full bleed page
    c = plate(B.FILES['front_cmyk'], False); R['front_cmyk_flood_cover'] = round(float((c < 60).mean()), 5)
    # back: structure compare vs her K-only layer (grey render of both) after a linear fit
    sa = src_layer(1, 'BACK-Black').astype(np.float32); sb = plate(B.FILES['back_cmyk']).astype(np.float32)
    sa, sb = sa[fr], sb[fr]
    A = np.vstack([sb.ravel(), np.ones(sb.size)]).T; coef = np.linalg.lstsq(A, sa.ravel(), rcond=None)[0]
    res = np.abs(sa - (sb * coef[0] + coef[1]))
    R['back_vs_her'] = dict(fit=[round(float(x), 4) for x in coef], resid_mean=round(float(res.mean()), 3), resid_p999=round(float(np.percentile(res, 99.9)), 2),
                            px_over_20=int((res > 20).sum()))
    # ---- v02: back separations ----
    bk = cmyk(os.path.join(O, B.FILES['back_cmyk'])); K = bk[..., 3]
    pts = [(40, 40), (1000, 60), (1100, 1200), (2100, 640), (600, 1230), (1500, 100), (2150, 1250), (1087, 637)]
    R['back_flood_samples_CMYK_pct'] = {f'{x},{y}': [round(v / 2.55) for v in bk[y, x]] for x, y in pts}
    fl = (abs(bk[..., 0] - 153) <= 2) & (abs(bk[..., 1] - 102) <= 2) & (abs(bk[..., 2] - 102) <= 2) & (K >= 253)
    R['back_flood_pixels_pct'] = round(float(fl.mean() * 100), 2); R['back_max_TAC_pct'] = round(float(bk.sum(2).max() / 2.55), 1)
    k20 = abs(K - 51) <= 1; core = ndimage.binary_erosion(k20, iterations=1)
    R['back_K20_px'] = int(k20.sum()); R['back_K20_core_px'] = int(core.sum()); R['back_K20_core_CMY_max_pct'] = [round(int(v) / 2.55, 1) for v in bk[..., :3][core].max(0)]
    R['back_K20_K_pct_range'] = [round(int(K[k20].min()) / 2.55, 1), round(int(K[k20].max()) / 2.55, 1)]
    zero = bk[..., :3].max(2) <= 2; non = (bk[..., :3].max(2) > 3) & ~fl
    d1 = ndimage.distance_transform_edt(~fl); d2 = ndimage.distance_transform_edt(~zero)
    R['back_partial_CMY_px_away_from_edges'] = int((non & (d1 >= 2) & (d2 >= 2)).sum())     # texture/gradient bleeding into the flood = 0 expected
    v1 = os.path.join(O, B.FILES['back_cmyk'].replace(B.V, 'v01'))
    if B.V != 'v01' and os.path.exists(v1):
        b1 = cmyk(v1); dK = np.abs(K - b1[..., 3]); ma, mb = K < 128, b1[..., 3] < 128
        R['back_vs_v01'] = dict(K_diff_max=int(dK.max()), K_diff_mean=round(float(dK.mean()), 6), K_px_differing=int((dK > 0).sum()), ink_mask_iou=round(float((ma & mb).sum() / (ma | mb).sum()), 6))
        R['front_vs_v01'] = {}
        for n in ('front_cmyk', 'front_foil'):
            f1 = os.path.join(O, B.FILES[n].replace(B.V, 'v01')); x = cmyk(f1); y = cmyk(os.path.join(O, B.FILES[n]))
            p1, p2 = pikepdf.open(f1), pikepdf.open(os.path.join(O, B.FILES[n])); ca = p1.pages[0].Contents.read_bytes() == p2.pages[0].Contents.read_bytes()
            R['front_vs_v01'][n] = dict(render_diff_max=int(np.abs(x - y).max()), content_stream_identical=bool(ca))
    # foil coverage + thin features (house D2/D3) on the trimmed area
    bt = plate(B.FILES['front_foil'], False) < 128
    m = bt[int(B.BL * s):int((B.BL + B.TH) * s), int(B.BL * s):int((B.BL + B.TW) * s)]
    R['foil_coverage_pct_of_trim'] = round(float(m.mean() * 100), 2)
    lab, n = ndimage.label(m); R['foil_components'] = int(n)
    sizes = ndimage.find_objects(lab); big = max(((sl[0].stop - sl[0].start) / s / 72, (sl[1].stop - sl[1].start) / s / 72) for sl in sizes)
    R['foil_largest_component_in'] = [round(v, 3) for v in big]
    r = int(round(0.25 * s)); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; disk = xx ** 2 + yy ** 2 <= r * r
    opened = ndimage.binary_opening(m, structure=disk)
    thin = m & ~opened; R['foil_px_thinner_than_0.5pt'] = dict(px=int(thin.sum()), pct_of_foil=round(float(thin.sum() / m.sum() * 100), 2))
    ys, xs = np.nonzero(thin)
    if len(ys):
        tl, _ = ndimage.label(ndimage.binary_dilation(thin, iterations=6)); objs = ndimage.find_objects(tl)
        R['thin_regions_pt'] = sorted([[round(o[1].start / s, 1), round(o[0].start / s, 1), round(o[1].stop / s, 1), round(o[0].stop / s, 1)] for o in objs], key=lambda q: -(q[2]-q[0])*(q[3]-q[1]))[:12]
    json.dump(R, open(os.path.join(O, '_selfcheck.json'), 'w'), indent=1); print(json.dumps(R, indent=1))
