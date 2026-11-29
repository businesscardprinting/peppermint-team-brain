#!/usr/bin/env python3
"""pp_preflight.py — PREPRESS-LAW §6 automated checks for a plate set (files part). Writes JSON.
Usage: python3 pp_preflight.py <plates_dir> <order> [--raised|--hotfoil] > result.json
Covers B1-B4 (file hygiene), D1-D3 / C1-C2 (raised or hot foil size & coverage), I1 (foil inside safe area).
Line/gap floors = House Spec v2 (2026-10-08): foil line 0.10 mm, foil gap 0.15 mm (draft), raised 0.17 mm.
Below a floor is a RISK (PAY-ATTENTION flag + precedent check), never a FAIL.
Data checks (A*), ink judgement (F*), paper (H*) and text-match (I3) are added by the agent from the live order."""
import sys, os, re, glob, json, subprocess
import numpy as np, pikepdf, cv2
from PIL import Image
NAME_RE = re.compile(r'^PP-\d{4}-\d{4}_(FRONT|BACK|INSIDE|EDGE)_\d-[A-Z0-9-]+(_[A-Za-z0-9-]+)?_v\d{2}\.pdf$')
PT = 1/72
MM_PT = 72 / 25.4  # pt per mm
# House Spec v2 (2026-10-08). Flags only, never blocks.
FOIL_LINE_FLOOR_MM, FOIL_LINE_TARGET_MM = 0.10, 0.15
FOIL_GAP_FLOOR_MM, FOIL_GAP_TARGET_MM = 0.15, 0.25   # gap floor is a draft pending partner confirmation
RAISED_FLOOR_MM, RAISED_TARGET_MM = 0.17, 0.30       # precedent PP-2026-0048
GAP_FLAG_MM2 = 0.05  # ignore closing residue smaller than this (sharp inside corners)
def ops(path):
    p = pikepdf.open(path); out = {'cmyk': set(), 'rgb': 0, 'gray': 0, 'text': 0, 'images': 0}
    for page in p.pages:
        for operands, op in pikepdf.parse_content_stream(page):
            o = str(op)
            if o in ('k', 'K'): out['cmyk'].add(tuple(round(float(x), 4) for x in operands))
            elif o in ('rg', 'RG'): out['rgb'] += 1
            elif o in ('g', 'G'): out['gray'] += 1
            elif o in ('Tj', 'TJ'): out['text'] += 1
        res = page.get('/Resources', {})
        out['images'] += len(res.get('/XObject', {})) if '/XObject' in res else 0
        out['fonts'] = len(res.get('/Font', {})) if '/Font' in res else 0
    b = p.pages[0]
    out['media'] = [round(float(x), 2) for x in b.MediaBox]; out['trim'] = [round(float(x), 2) for x in b.get('/TrimBox', b.MediaBox)]
    out['title'] = str(p.docinfo.get('/Title', ''))
    out['pages'] = len(p.pages); out['cmyk'] = sorted(out['cmyk']); return out
def raster(path, dpi=1200):
    base = '/tmp/ppf_' + os.path.basename(path)[:-4]
    subprocess.run(['pdftoppm', '-r', str(dpi), '-gray', '-png', '-singlefile', path, base], check=True)
    return np.array(Image.open(base + '.png').convert('L')) < 128
def mask_metrics(path, trim, media, dpi=1200, raised=True):
    m = raster(path, dpi); px = 72 / dpi  # pt per px
    H, W = m.shape; s = dpi / 72
    tx0, ty0, tx1, ty1 = trim; my1 = media[3]
    # trim rect in pixel coords (PDF y up)
    X0, X1 = int(tx0 * s), int(tx1 * s); Y0, Y1 = int((my1 - ty1) * s), int((my1 - ty0) * s)
    inside = m[Y0:Y1, X0:X1]
    cov = inside.mean() * 100
    dt = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)
    largest_sq_in = (dt.max() * 2 * px / 72) / np.sqrt(2) * np.sqrt(2)  # inscribed circle diameter ≈ square side upper bound
    # local stroke width: 2*dt sampled on the medial axis (skeleton via thinning)
    try:
        skel = cv2.ximgproc.thinning(m.astype(np.uint8) * 255) > 0
    except Exception:
        skel = (dt > 0) & (cv2.dilate(dt, np.ones((3, 3))) == dt)
    widths = 2 * dt[skel] * px
    frac_lt05 = float((widths < 0.5).mean() * 100) if widths.size else 0
    frac_lt035 = float((widths < 0.35).mean() * 100) if widths.size else 0
    pct_under = lambda mm: round(float((widths < mm * MM_PT).mean() * 100), 1) if widths.size else 0
    def gap_mm2(mm):  # knockouts/gaps narrower than mm: pixels a closing of that width fills in
        d = max(3, int(round(mm / 25.4 * dpi)) | 1)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))
        filled = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, k).astype(bool) & ~m
        return round(float(filled.sum()) * (25.4 / dpi) ** 2, 3)
    # text-line bands (horizontal projection) → ink heights in pt
    rows = m.any(1); bands = []; y = 0
    while y < H:
        if rows[y]:
            y0 = y
            while y < H and rows[y]: y += 1
            h = (y - y0) * px
            if h > 1.5: bands.append(round(h, 2))
        y += 1
    ys, xs = np.nonzero(m)
    dist_trim_pt = min((xs.min() - X0), (X1 - xs.max()), (ys.min() - Y0), (Y1 - ys.max())) * px if xs.size else None
    return dict(coverage_pct=round(cov, 2), largest_solid_in=round(float(dt.max() * 2 * px / 72), 3),
                stroke_pct_under_0p5pt=round(frac_lt05, 1), stroke_pct_under_0p35pt=round(frac_lt035, 1),
                stroke_pct_under_foil_floor=pct_under(FOIL_LINE_FLOOR_MM), stroke_pct_under_foil_target=pct_under(FOIL_LINE_TARGET_MM),
                stroke_pct_under_raised_floor=pct_under(RAISED_FLOOR_MM),
                gap_mm2_under_foil_floor=gap_mm2(FOIL_GAP_FLOOR_MM), gap_mm2_under_raised_floor=gap_mm2(RAISED_FLOOR_MM),
                min_stroke_pt_p5=round(float(np.percentile(widths, 5)), 2) if widths.size else None,
                ink_band_heights_pt=bands, min_dist_to_trim_pt=round(float(dist_trim_pt), 2) if dist_trim_pt is not None else None)
def run(d, order, raised=True):
    files = sorted(glob.glob(os.path.join(d, f'{order}_*.pdf'))); res = {'order': order, 'files': {}, 'checks': []}
    boxes = set()
    def add(cid, sev, ok, msg): res['checks'].append(dict(id=cid, severity=sev, status='PASS' if ok else ('FAIL' if sev == 'BLOCK' else 'RISK'), detail=msg))
    for f in files:
        o = ops(f); n = os.path.basename(f); res['files'][n] = o
        boxes.add((tuple(o['media']), tuple(o['trim'])))
        is_mask = not re.search(r'_\d-(CMYK)', n)
        add('B4', 'BLOCK', bool(NAME_RE.match(n)) and o['title'].replace('.pdf', '') == n.replace('.pdf', ''), f'{n}: name pattern + PDF Title')
        add('B3', 'BLOCK', o['rgb'] == 0 and o['text'] == 0 and o.get('fonts', 0) == 0 and o['pages'] == 1, f'{n}: rgb={o["rgb"]} text={o["text"]} fonts={o.get("fonts",0)} pages={o["pages"]}')
        if is_mask:
            used = [c for c in o['cmyk'] if c != (0.0, 0.0, 0.0, 1.0)]
            add('B1', 'BLOCK', not used or used == [(0.0, 0.0, 0.0, 1.0)], f'{n}: colours {o["cmyk"]}')
            mm = mask_metrics(f, o['trim'], o['media'], raised=raised); o['metrics'] = mm
            if raised:
                add('D2', 'BLOCK', mm['coverage_pct'] <= 30 and mm['largest_solid_in'] <= 1.0, f'{n}: coverage {mm["coverage_pct"]}% (≤30), largest solid ≈{mm["largest_solid_in"]} in (≤1)')
                add('D3', 'RISK', mm['stroke_pct_under_raised_floor'] < 5 and mm['gap_mm2_under_raised_floor'] < GAP_FLAG_MM2, f'{n}: PAY-ATTENTION if flagged. {mm["stroke_pct_under_raised_floor"]}% of stroke length under the {RAISED_FLOOR_MM} mm raised floor (target {RAISED_TARGET_MM} mm; p5 stroke {mm["min_stroke_pt_p5"]} pt); gaps under floor {mm["gap_mm2_under_raised_floor"]} mm2')
                small = [h for h in mm['ink_band_heights_pt'] if h < 7.2]
                add('D1', 'RISK', not small, f'{n}: ink line heights {mm["ink_band_heights_pt"]} pt; lines under ~7.2 pt ink height ≈ type under 10 pt: {small}')
            else:
                add('C1', 'RISK', mm['stroke_pct_under_foil_floor'] < 1 and mm['gap_mm2_under_foil_floor'] < GAP_FLAG_MM2, f'{n}: PAY-ATTENTION if flagged (precedent check, never a block). Strokes under {FOIL_LINE_FLOOR_MM} mm floor {mm["stroke_pct_under_foil_floor"]}% (under {FOIL_LINE_TARGET_MM} mm target {mm["stroke_pct_under_foil_target"]}%); gaps under {FOIL_GAP_FLOOR_MM} mm floor {mm["gap_mm2_under_foil_floor"]} mm2')
            add('I1', 'BLOCK', mm['min_dist_to_trim_pt'] is None or mm['min_dist_to_trim_pt'] >= 9, f'{n}: closest foil to trim {mm["min_dist_to_trim_pt"]} pt (safe ≥ 9 pt = 1/8 in)')
        else:
            add('B6', 'BLOCK', all(len(c) == 4 for c in o['cmyk']), f'{n}: CMYK builds {o["cmyk"]}')
    add('B2', 'BLOCK', len(boxes) == 1, f'all plates share page/trim: {sorted(boxes)}')
    m0 = list(res['files'].values())[0] if res['files'] else None
    if m0:
        mw = (m0['media'][2] - m0['media'][0]) - (m0['trim'][2] - m0['trim'][0])
        add('B5b', 'BLOCK', abs(mw / 2 - 4.5) < 0.05, f'bleed per side {mw/2:.2f} pt (house 4.5 pt = 1/16 in)')
    res['summary'] = {s: sum(1 for c in res['checks'] if c['status'] == s) for s in ('PASS', 'RISK', 'FAIL')}
    return res
if __name__ == '__main__':
    d, order = sys.argv[1], sys.argv[2]; raised = '--hotfoil' not in sys.argv
    print(json.dumps(run(d, order, raised), indent=1, default=str))
