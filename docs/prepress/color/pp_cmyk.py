#!/usr/bin/env python3
"""
pp_cmyk.py — Peppermint process-colour engine (Austin, 2026-10-06). Deterministic, no generative pixels.

Two tools that work together:
  1. SNAP   every flat/brand colour in the art -> the closest tested Curated CMYK build (Swatchos chart,
            903 builds, Austin owns the physical cards), scored in press Lab for the job's stock class.
  2. GRADE  continuous-tone raster (photos, painted/illustrated art) -> "press-optimized": levels, mild
            contrast, saturation + vibrance that FILL the printable gamut of the stock instead of clipping it,
            skin and neutral protection, then a colorimetric conversion. Faithful mode = conversion only.
  Mixed rasters: flat-colour clusters get exact curated recipes, everything else gets the grade.

Everything is tunable in pp_cmyk_config.json; every report carries the config version + hash.
Colour maths: LittleCMS (transicc floats for palettes, Pillow ImageCms for images), media-relative D50 Lab,
GRACoL 2013 CRPC6 (coated) / CRPC3 (uncoated), CIEDE2000.

CLI
  python3 pp_cmyk.py snap  "#12294D" "#F58220" --stock coated
  python3 pp_cmyk.py svg   in.svg out.svg --stock uncoated            # writes data-cmyk-map for pp_plates
  python3 pp_cmyk.py raster in.png out_prefix --stock coated [--mode auto|press|faithful]
"""
import argparse, hashlib, io, json, os, subprocess, sys, re
import numpy as np
from PIL import Image, ImageCms, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ICC = os.environ.get('PP_ICC_DIR', os.path.join(HERE, 'icc'))
CFG_PATH = os.environ.get('PP_CMYK_CONFIG', os.path.join(HERE, 'pp_cmyk_config.json'))
LIB_PATH = os.environ.get('PP_CMYK_LIB', os.path.join(HERE, 'curated_cmyk_lib.json'))
CFG = json.load(open(CFG_PATH))
CFG_HASH = hashlib.sha1(json.dumps(CFG, sort_keys=True).encode()).hexdigest()[:10]
LIB = json.load(open(LIB_PATH))

# ---------------------------------------------------------------- colour maths
def de2000(lab1, lab2):
    """CIEDE2000, vectorised. lab1 (...,3), lab2 (...,3) broadcastable."""
    L1, a1, b1 = np.moveaxis(np.asarray(lab1, float), -1, 0)
    L2, a2, b2 = np.moveaxis(np.asarray(lab2, float), -1, 0)
    C1 = np.hypot(a1, b1); C2 = np.hypot(a2, b2); Cb = (C1 + C2) / 2
    G = 0.5 * (1 - np.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = np.hypot(a1p, b1), np.hypot(a2p, b2)
    h1p = np.degrees(np.arctan2(b1, a1p)) % 360; h2p = np.degrees(np.arctan2(b2, a2p)) % 360
    dLp = L2 - L1; dCp = C2p - C1p
    dh = h2p - h1p; dh = np.where(dh > 180, dh - 360, dh); dh = np.where(dh < -180, dh + 360, dh)
    dh = np.where(C1p * C2p == 0, 0, dh)
    dHp = 2 * np.sqrt(C1p * C2p) * np.sin(np.radians(dh / 2))
    Lbp = (L1 + L2) / 2; Cbp = (C1p + C2p) / 2
    hs = h1p + h2p
    hbp = np.where(np.abs(h1p - h2p) > 180, np.where(hs < 360, (hs + 360) / 2, (hs - 360) / 2), hs / 2)
    hbp = np.where(C1p * C2p == 0, hs, hbp)
    T = 1 - .17 * np.cos(np.radians(hbp - 30)) + .24 * np.cos(np.radians(2 * hbp)) + .32 * np.cos(np.radians(3 * hbp + 6)) - .2 * np.cos(np.radians(4 * hbp - 63))
    dth = 30 * np.exp(-((hbp - 275) / 25) ** 2)
    Rc = 2 * np.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7))
    Sl = 1 + .015 * (Lbp - 50) ** 2 / np.sqrt(20 + (Lbp - 50) ** 2); Sc = 1 + .045 * Cbp; Sh = 1 + .015 * Cbp * T
    Rt = -np.sin(np.radians(2 * dth)) * Rc
    return np.sqrt((dLp / Sl) ** 2 + (dCp / Sc) ** 2 + (dHp / Sh) ** 2 + Rt * (dCp / Sc) * (dHp / Sh))

def transicc(rows, src, dst, intent=1, bpc=False):
    inp = '\n'.join(' '.join(f'{v:g}' for v in r) for r in rows) + '\n'
    args = ['transicc', '-i', src, '-o', dst, '-t', str(intent), '-n'] + (['-b'] if bpc else [])
    out = subprocess.run(args, input=inp, capture_output=True, text=True, check=True).stdout
    vals = [tuple(float(x) for x in l.split()) for l in out.splitlines() if l.strip() and l.strip()[0] in '-0123456789']
    assert len(vals) == len(rows)
    return np.array(vals)

def prof(stock): return os.path.join(ICC, CFG['stocks'][stock]['profile'])

def hex2rgb(h):
    h = h.strip().lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def rgb2hex(rgb): return '#%02X%02X%02X' % tuple(int(np.clip(round(v), 0, 255)) for v in rgb)

def lab_of_hex(hexes): return transicc([hex2rgb(h) for h in hexes], '*sRGB', '*Lab', 1)

def lab_of_cmyk(cmyks, stock): return transicc(cmyks, prof(stock), '*Lab', 1)

def preview_hex(cmyks, stock, paper=False):
    """sRGB preview of a CMYK build on the stock (paper=True: absolute, shows the paper tint)."""
    return [rgb2hex(v) for v in transicc(cmyks, prof(stock), '*sRGB', 3 if paper else 1, bpc=not paper)]

def stock_class(text):
    t = (text or '').lower()
    for k in ('uncoated', 'coated'):
        if any(w in t for w in CFG['stock_class_hints'][k]): return k
    return 'coated'

# ---------------------------------------------------------------- 1. SNAP
_LAB_LIB = {}
def lib_lab(stock):
    if stock not in _LAB_LIB:
        _LAB_LIB[stock] = np.array([x['lab_' + stock] for x in LIB])
    return _LAB_LIB[stock]

def snap_lab(targets, stock, n=3, icc=None):
    """targets: (N,3) Lab. icc: optional (N,4) ICC builds of the targets for the near-ICC rule."""
    S = CFG['snap']; L = lib_lab(stock); tac_max = CFG['stocks'][stock]['tac_max']
    res = []
    icc_lab = lab_of_cmyk(icc, stock) if icc is not None else None
    for i, t in enumerate(np.atleast_2d(targets)):
        # score against the best this press can do (the ICC reproduction of the target), so an out-of-gamut
        # target is judged on the printable colour; the unavoidable gamut loss is reported separately (icc_dE)
        ref = icc_lab[i] if icc_lab is not None else t
        d = de2000(ref[None, :], L)
        d = np.where(np.array([x['tac'] for x in LIB]) > tac_max, 99, d)
        order = np.argsort(d)
        best = d[order[0]]
        # among builds within a hair of the best, prefer fewer inks, then lower TAC (cleaner, more repeatable)
        near = [j for j in order[:12] if d[j] <= best + S['prefer_fewer_inks_within_dE']]
        pick = min(near, key=lambda j: (LIB[j]['inks'], d[j]))
        alts = [j for j in order[:n + 1] if j != pick][:n - 1]
        dE = float(d[pick])
        icc_dE = float(de2000(t, icc_lab[i])) if icc_lab is not None else None
        # no-dulling guard: a tested build that is visibly flatter (less chroma) than the best printable version
        # is not a snap, only an offer. Brightest-printable beats tidiest-recipe.
        dull = float(np.hypot(*ref[1:]) - np.hypot(*L[pick][1:]))
        C = float(np.hypot(t[1], t[2]))
        if dE <= S['match_dE']: tier = 'match'
        elif dE <= S['snap_dE'] and dull <= S['max_chroma_loss']: tier = 'snap'
        elif dE <= S['snap_dE']: tier = 'propose'
        elif dE <= S['propose_dE']: tier = 'propose'
        else: tier = 'keep'
        C = float(np.hypot(t[1], t[2]))
        special = None
        if t[0] <= S['black_text_rule']['max_L'] and C <= S['black_text_rule']['max_C']: special = 'black'
        elif t[0] >= S['white_is_paper']['min_L'] and C <= S['white_is_paper']['max_C']: special = 'paper'
        def row(j): x = LIB[j]; return dict(code=x['code'], swatchos_no=x['swatchos_no'], cmyk=x['cmyk'], tac=x['tac'],
                                            dE=round(float(d[j]), 2), preview=x['hex_' + stock])
        res.append(dict(target_lab=[round(float(v), 2) for v in t], gamut_loss_dE=icc_dE, chroma_loss=round(dull, 2),
                        advisory=(('out of CMYK reach on this stock: consider PANTONE / foil' + (' / coated stock' if stock == 'uncoated' else ''))
                                  if icc_dE is not None and icc_dE > S['gamut_advisory_dE'] and C - float(np.hypot(*ref[1:])) > S['advisory_min_chroma_loss'] else None),
                        target_dE=round(float(de2000(t, L[pick])), 2), tier=tier, special=special, chosen=row(pick),
                        alternates=[row(j) for j in alts], icc_dE=None if icc_dE is None else round(icc_dE, 2)))
    return res

def snap_colors(colors, stock, n=3):
    """colors: list of '#hex' or 'cmyk(c,m,y,k)' strings / [c,m,y,k] lists. Returns decisions."""
    hexes, cmyks, kinds = [], [], []
    for c in colors:
        if isinstance(c, (list, tuple)) or str(c).lower().startswith('cmyk'):
            v = c if isinstance(c, (list, tuple)) else [float(x) for x in re.findall(r'[\d.]+', c)]
            kinds.append(('cmyk', list(v)))
        else:
            kinds.append(('hex', c))
    labs, iccs = [], []
    hx = [v for k, v in kinds if k == 'hex']; cm = [v for k, v in kinds if k == 'cmyk']
    hl = lab_of_hex(hx) if hx else []; hi = transicc([hex2rgb(h) for h in hx], '*sRGB', prof(stock), 1, bpc=True) if hx else []
    cl = lab_of_cmyk(cm, stock) if cm else []
    a = b = 0
    for k, v in kinds:
        if k == 'hex': labs.append(hl[a]); iccs.append(hi[a]); a += 1
        else: labs.append(cl[b]); iccs.append(np.array(v, float)); b += 1
    out = snap_lab(np.array(labs), stock, n, icc=np.array(iccs))
    S = CFG['snap']
    for (k, v), r, ic in zip(kinds, out, iccs):
        r['source'] = v if k == 'hex' else 'cmyk(%s)' % ','.join(f'{x:g}' for x in v)
        r['source_kind'] = k
        r['icc_build'] = [int(round(x)) for x in ic]
        # decide the build that goes to press
        if r['special'] == 'black':
            r['press_build'], r['why'] = S['black_text_rule']['build'], 'near-black: K100 (house rule; rich black only for floods, set per layer)'
        elif r['special'] == 'paper':
            r['press_build'], r['why'] = None, 'white: no ink (paper)'
        elif k == 'cmyk' and S['customer_cmyk_policy'] == 'propose':
            r['press_build'], r['why'] = list(v), f"customer's own CMYK kept; Curated {r['chosen']['code']} proposed on the proof ({r['chosen']['dE']} dE)"
        elif r['tier'] in ('match', 'snap'):
            r['press_build'], r['why'] = r['chosen']['cmyk'], f"Curated CMYK {r['chosen']['code']} (tested build, {r['chosen']['dE']} dE)"
        elif r['tier'] == 'propose':
            r['press_build'], r['why'] = r['icc_build'], f"no tested build within {S['snap_dE']} dE; ICC build used, Curated {r['chosen']['code']} offered as 'Our take'"
        else:
            r['press_build'], r['why'] = r['icc_build'], 'outside the curated set: ICC build; consider Pantone/foil (flag)'
    return out

# ---------------------------------------------------------------- 2. GRADE (raster)
_GBD = {}
def gamut_lut(stock, Lstep=2, hstep=6):
    """Max printable chroma per (L, hue) for the stock, media-relative, from a CMYK grid under the TAC limit."""
    key = (stock, Lstep, hstep)
    if key in _GBD: return _GBD[key]
    cache = os.path.join(HERE, f'.gbd_{stock}.npy')
    if os.path.exists(cache):
        _GBD[key] = np.load(cache); return _GBD[key]
    g = np.arange(0, 101, 10)
    grid = np.array(np.meshgrid(g, g, g, g, indexing='ij')).reshape(4, -1).T
    grid = grid[grid.sum(1) <= CFG['stocks'][stock]['tac_max']]
    lab = transicc(grid.tolist(), prof(stock), '*Lab', 1)
    nL, nh = 100 // Lstep + 1, 360 // hstep
    lut = np.zeros((nL, nh))
    Li = np.clip(np.round(lab[:, 0] / Lstep).astype(int), 0, nL - 1)
    hi = (np.degrees(np.arctan2(lab[:, 2], lab[:, 1])) % 360 // hstep).astype(int) % nh
    C = np.hypot(lab[:, 1], lab[:, 2])
    np.maximum.at(lut, (Li, hi), C)
    from scipy.ndimage import maximum_filter, uniform_filter
    lut = maximum_filter(lut, size=(3, 3), mode=('nearest', 'wrap'))
    lut = uniform_filter(lut, size=(3, 3), mode=('nearest', 'wrap'))
    np.save(cache, lut); _GBD[key] = lut
    return lut

def press_black_L(stock): return float(lab_of_cmyk([[100, 100, 100, 100] if CFG['stocks'][stock]['tac_max'] >= 400 else [75, 68, 67, 90]], stock)[0][0])

LABP = ImageCms.createProfile('LAB', 5000)
def img_to_lab(im):
    """Any PIL image (RGB/RGBA/CMYK/L, embedded ICC honoured) -> float Lab D50 (H,W,3)."""
    icc = im.info.get('icc_profile')
    if im.mode in ('RGBA', 'LA', 'P', 'L', 'I;16', 'I'): im = im.convert('RGB')
    if im.mode == 'CMYK':
        src = ImageCms.ImageCmsProfile(io.BytesIO(icc)) if icc else ImageCms.getOpenProfile(prof('coated'))
    else:
        src = ImageCms.ImageCmsProfile(io.BytesIO(icc)) if icc else ImageCms.createProfile('sRGB')
    xf = ImageCms.buildTransform(src, LABP, im.mode, 'LAB', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
    a = np.asarray(ImageCms.applyTransform(im, xf)).astype(np.float32)
    L = a[..., 0] * 100 / 255
    ab = a[..., 1:].astype(np.uint8).view(np.int8).astype(np.float32)
    return np.dstack([L, ab])

def lab_to_img(lab):
    L = np.clip(np.round(lab[..., 0] * 255 / 100), 0, 255).astype(np.uint8)
    ab = np.clip(np.round(lab[..., 1:]), -128, 127).astype(np.int8).view(np.uint8)
    return Image.fromarray(np.dstack([L, ab]), 'LAB')

def lab_to_cmyk(lab, stock, intent='relcol', bpc=False):
    it = ImageCms.Intent.RELATIVE_COLORIMETRIC if intent == 'relcol' else ImageCms.Intent.PERCEPTUAL
    xf = ImageCms.buildTransform(LABP, ImageCms.getOpenProfile(prof(stock)), 'LAB', 'CMYK', renderingIntent=it,
                                 flags=ImageCms.Flags.BLACKPOINTCOMPENSATION if bpc else 0)
    return ImageCms.applyTransform(lab_to_img(lab), xf)

def softproof(cmyk_im, stock, paper=True):
    it = ImageCms.Intent.ABSOLUTE_COLORIMETRIC if paper else ImageCms.Intent.RELATIVE_COLORIMETRIC
    xf = ImageCms.buildTransform(ImageCms.getOpenProfile(prof(stock)), ImageCms.createProfile('sRGB'), 'CMYK', 'RGB',
                                 renderingIntent=it, flags=0 if paper else ImageCms.Flags.BLACKPOINTCOMPENSATION)
    return ImageCms.applyTransform(cmyk_im, xf)

def plain_L(lab, stock):
    P_ = ImageCms.getOpenProfile(prof(stock))
    f = ImageCms.buildTransform(LABP, P_, 'LAB', 'CMYK', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC, flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
    r = ImageCms.buildTransform(P_, LABP, 'CMYK', 'LAB', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
    out = np.asarray(ImageCms.applyTransform(ImageCms.applyTransform(lab_to_img(lab), f), r)).astype(np.float32)
    return out[..., 0] * 100 / 255

def grade(lab, stock, p):
    """Press-optimized grade in Lab. Returns graded Lab (media-relative, inside the stock's gamut)."""
    lab = lab.copy(); L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)) % 360
    log = {}
    if p.get('levels'):
        lo, hi = np.percentile(L, [p['levels_clip_lo_pct'], 100 - p['levels_clip_hi_pct']])
        lo = min(lo, p['levels_max_shift_L']); hi = max(hi, 100 - p['levels_max_shift_L'])
        L = np.clip((L - lo) / max(hi - lo, 1) * 100, 0, 100); log['levels_in'] = [round(float(lo), 1), round(float(hi), 1)]
    if p.get('contrast'):
        x = L / 100; L = 100 * np.clip(x + p['contrast'] * np.sin(2 * np.pi * (x - 0.5)) / np.pi, 0, 1)
    # lightness into the press exactly as a plain conversion would place it (LittleCMS relcol + BPC round trip);
    # hue and chroma are taken from the source so out-of-gamut colours are compressed smoothly below, not clipped
    Lp = plain_L(np.dstack([L, a, b]), stock); L = Lp
    if p.get('gamut_fill'):
        lut = gamut_lut(stock); nL, nh = lut.shape
        Cmax = lut[np.clip(np.round(L / 2).astype(int), 0, nL - 1), (h // (360 / nh)).astype(int) % nh]
        Cmax = np.maximum(Cmax, 1e-3)
        r = C / Cmax
        boost = np.ones_like(r)
        sk = p.get('skin_protect')
        if sk:
            skin = (h >= sk['hue_deg'][0]) & (h <= sk['hue_deg'][1]) & (C <= sk['max_C'])
            boost = np.where(skin, sk['boost_scale'], 1.0)
        rb = r * (1 + p['saturation'] * boost) * (1 + p['vibrance'] * boost * (1 - np.minimum(r, 1)))
        k, c = p['gamut_knee'], p['gamut_ceiling']
        ro = np.where(rb <= k, rb, k + (c - k) * (1 - np.exp(-(rb - k) / (c - k))))
        ro = np.where(C < p.get('neutral_protect_C', 0), r, ro)
        s = np.where(C > 1e-6, ro * Cmax / np.maximum(C, 1e-6), 1)
        a, b = a * s, b * s
        log['pixels_out_of_gamut_before_pct'] = round(float((r > 1).mean() * 100), 2)
        log['mean_gamut_use_before'] = round(float(np.clip(r, 0, 1).mean()), 3)
        log['mean_gamut_use_after'] = round(float(np.clip(ro, 0, 1).mean()), 3)
    return np.dstack([L, a, b]), log

def kmeans_lab(lab, k, seed=0):
    from sklearn.cluster import MiniBatchKMeans
    X = lab.reshape(-1, 3)
    sub = X[np.random.default_rng(seed).choice(len(X), min(len(X), 60000), replace=False)]
    km = MiniBatchKMeans(n_clusters=k, random_state=seed, n_init=3, batch_size=4096).fit(sub)
    return km.cluster_centers_

def process_raster(path, out, stock, mode='auto', max_side=None):
    cfg_flat = CFG['raster_flat_snap']
    im = Image.open(path); im.load()
    if max_side and max(im.size) > max_side:
        im = im.copy(); im.thumbnail((max_side, max_side), Image.LANCZOS)
    lab = img_to_lab(im)
    rep = dict(source=os.path.basename(path), size=list(im.size), stock=stock, profile=CFG['stocks'][stock]['label'],
               config=CFG['version'], config_hash=CFG_HASH)
    # flat-colour analysis
    flat_mask = np.zeros(lab.shape[:2], bool); flat_cmyk = np.zeros(lab.shape[:2] + (4,), np.float32)
    centres = kmeans_lab(lab, cfg_flat['k'])
    d2 = ((lab[..., None, :] - centres[None, None]) ** 2).sum(-1)
    nearest = d2.argmin(-1); nd = np.sqrt(d2.min(-1))
    member = nd <= cfg_flat['member_dE']
    coverage = float(member.mean())
    graphic = coverage >= cfg_flat['graphic_coverage']
    if mode == 'auto': mode = 'press' if not graphic else 'graphic'
    rep['mode'] = mode; rep['flat_coverage'] = round(coverage, 3); rep['palette'] = []
    if cfg_flat['enabled']:
        shares = np.bincount(nearest[member], minlength=len(centres)) / member.size
        keep = [i for i in np.argsort(-shares) if shares[i] >= cfg_flat['min_cluster_share']]
        if keep:
            hexes = [rgb2hex(v) for v in transicc(centres[keep].tolist(), '*Lab', '*sRGB', 1)]
            dec = snap_colors(hexes, stock)
            for i, dcs in zip(keep, dec):
                dcs['share'] = round(float(shares[i]), 3); rep['palette'].append(dcs)
                # only snap clusters that are really flat (tight) and land on a tested build
                # flat = most of the cluster sits on one colour (a real fill, JPEG noise allowed). A gradient sliced
                # by k-means fails this, so gradients are never posterized into bands.
                ci = (nearest == i) & member
                tight = float((nd[ci] <= cfg_flat['flat_core_dE']).mean()) if ci.any() else 0.0
                dcs['cluster_core_share'] = round(tight, 3)
                dcs['flat'] = tight >= cfg_flat['flat_core_share']
                if dcs['flat'] and dcs['press_build'] is not None and (dcs['tier'] in ('match', 'snap') or dcs['special']):
                    m = (nearest == i) & (nd <= cfg_flat['member_dE'])
                    flat_mask |= m; flat_cmyk[m] = np.array(dcs['press_build'], np.float32)
                    dcs['applied'] = True
                elif dcs['special'] == 'paper' and dcs['flat']:
                    m = (nearest == i) & (nd <= cfg_flat['member_dE']); flat_mask |= m; flat_cmyk[m] = 0; dcs['applied'] = True
    # continuous tone
    p = CFG['grade']['press' if mode == 'press' else 'faithful']
    if mode == 'graphic': p = CFG['grade']['faithful']
    g, glog = grade(lab, stock, p) if p.get('gamut_fill') or p.get('levels') else (lab, {})
    rep['grade'] = dict(params='press' if mode == 'press' else 'faithful', **glog)
    cm = np.asarray(lab_to_cmyk(g, stock, bpc=not (p.get('gamut_fill') or p.get('levels')))).astype(np.float32) / 2.55
    cm[flat_mask] = flat_cmyk[flat_mask]
    rep['flat_snapped_pct'] = round(float(flat_mask.mean() * 100), 2)
    tac = cm.sum(-1); rep['tac_max'] = round(float(tac.max()), 1); rep['tac_p999'] = round(float(np.percentile(tac, 99.9)), 1)
    rep['tac_ok'] = rep['tac_p999'] <= CFG['stocks'][stock]['tac_max']
    cmyk_im = Image.fromarray(np.clip(np.round(cm * 2.55), 0, 255).astype(np.uint8), 'CMYK')
    # baseline: plain ICC conversion (what a RIP does with the file as received)
    xf = ImageCms.buildTransform(LABP, ImageCms.getOpenProfile(prof(stock)), 'LAB', 'CMYK',
                                 renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC, flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
    base = ImageCms.applyTransform(lab_to_img(lab), xf)
    # metrics: edit size vs received, and on-paper chroma
    sp_out = softproof(cmyk_im, stock, paper=False); sp_base = softproof(base, stock, paper=False)
    lab_out = img_to_lab(sp_out); lab_base = img_to_lab(sp_base)
    ss = (slice(None, None, max(1, lab.shape[0] // 400)), slice(None, None, max(1, lab.shape[1] // 400)))
    sp_out_p = img_to_lab(softproof(cmyk_im, stock, paper=True)); sp_base_p = img_to_lab(softproof(base, stock, paper=True))
    e = de2000(sp_base_p[ss], sp_out_p[ss])
    rep['edit_dE_vs_plain_conversion'] = dict(median=round(float(np.median(e)), 2), p95=round(float(np.percentile(e, 95)), 2))
    rep['median_edit_dE_vs_received'] = rep['edit_dE_vs_plain_conversion']['median']
    rep['mean_C_on_press'] = dict(baseline=round(float(np.hypot(*np.moveaxis(lab_base[..., 1:], -1, 0)).mean()), 1),
                                  ours=round(float(np.hypot(*np.moveaxis(lab_out[..., 1:], -1, 0)).mean()), 1))
    if mode == 'press': rep['edit_within_budget'] = rep['median_edit_dE_vs_received'] <= p['max_median_edit_dE']
    cmyk_im.save(out + '_CMYK.tif', compression='tiff_lzw', dpi=im.info.get('dpi', (300, 300)),
                 icc_profile=open(prof(stock), 'rb').read())
    compare_sheet(lab, base, cmyk_im, stock, rep, out + '_compare.jpg')
    json.dump(rep, open(out + '_report.json', 'w'), indent=1, default=float)
    return rep

def compare_sheet(lab, base, ours, stock, rep, path, tw=620):
    rec = np.asarray(Image.fromarray(np.zeros((1, 1, 3), np.uint8)))
    xf = ImageCms.buildTransform(LABP, ImageCms.createProfile('sRGB'), 'LAB', 'RGB', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
    received = ImageCms.applyTransform(lab_to_img(lab), xf)
    tiles = [(received, 'Received (screen)'), (softproof(base, stock), 'Plain conversion, on paper'),
             (softproof(ours, stock), f"Peppermint {rep['mode']}, on paper")]
    w, h = tiles[0][0].size; th = round(h * tw / w)
    pal = [x for x in rep.get('palette', []) if x.get('applied')][:12]
    ph = 0 if not pal else 40 + 34 * len(pal)
    W = 3 * tw + 80; H = th + 120 + ph
    S = Image.new('RGB', (W, H), (246, 244, 240)); d = ImageDraw.Draw(S)
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    except Exception:
        f = fs = ImageFont.load_default()
    for i, (t, n) in enumerate(tiles):
        x = 20 + i * (tw + 20); S.paste(t.resize((tw, th), Image.LANCZOS), (x, 46)); d.text((x, 16), n, fill=(30, 30, 30), font=f)
    y = th + 60
    d.text((20, y), f"{CFG['stocks'][stock]['label']} · mode {rep['mode']} · flat-snapped {rep['flat_snapped_pct']}% · "
                    f"median edit {rep['median_edit_dE_vs_received']} dE · mean C* on press {rep['mean_C_on_press']['baseline']} -> {rep['mean_C_on_press']['ours']} · "
                    f"TAC p99.9 {rep['tac_p999']} · config {rep['config']}", fill=(60, 60, 60), font=fs)
    y += 30
    for x in pal:
        d.rectangle([20, y, 70, y + 26], fill=x['source']); d.rectangle([76, y, 126, y + 26], fill=x['chosen']['preview'])
        cm = x['press_build']
        d.text((136, y + 5), f"{x['source']} -> {('Curated ' + x['chosen']['code']) if x['tier'] in ('match','snap') and not x['special'] else x['why'][:40]}  "
                             f"C{cm[0]:g} M{cm[1]:g} Y{cm[2]:g} K{cm[3]:g}  {x['chosen']['dE']} dE  ({x['share']*100:.0f}% of area)" if cm else f"{x['source']} -> paper", fill=(30, 30, 30), font=fs)
        y += 34
    d.text((20, H - 26), 'Screen soft proof only, not a contract proof. Peppermint prepress.', fill=(120, 120, 120), font=fs)
    S.save(path, quality=88)

# ---------------------------------------------------------------- vector (SVG)
COLOR_RE = re.compile(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')
NAMED = {'black': '#000000', 'white': '#FFFFFF'}

def svg_colors(text):
    found = set(m.upper() if len(m) == 7 else '#' + ''.join(c * 2 for c in m[1:]).upper() for m in COLOR_RE.findall(text))
    for n, hx in NAMED.items():
        if re.search(r'(fill|stroke)\s*[:=]\s*"?' + n, text): found.add(hx)
    return sorted(found)

def process_svg(path, out, stock):
    import xml.etree.ElementTree as ET
    text = open(path).read()
    cols = svg_colors(text)
    dec = snap_colors(cols, stock)
    cmap = {c: d['press_build'] for c, d in zip(cols, dec)}
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    root = ET.fromstring(text)
    root.set('data-cmyk-map', json.dumps(cmap, separators=(',', ':')))
    root.set('data-cmyk-stock', stock)
    root.set('data-cmyk-config', CFG['version'])
    open(out, 'w').write(ET.tostring(root, encoding='unicode'))
    rep = dict(source=os.path.basename(path), stock=stock, config=CFG['version'], config_hash=CFG_HASH, colours=dec)
    json.dump(rep, open(os.path.splitext(out)[0] + '_report.json', 'w'), indent=1, default=float)
    return rep

# ---------------------------------------------------------------- CLI
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    a = sp.add_parser('snap'); a.add_argument('colors', nargs='+'); a.add_argument('--stock', default='coated'); a.add_argument('--n', type=int, default=3)
    b = sp.add_parser('svg'); b.add_argument('src'); b.add_argument('out'); b.add_argument('--stock', default='coated')
    c = sp.add_parser('raster'); c.add_argument('src'); c.add_argument('out'); c.add_argument('--stock', default='coated')
    c.add_argument('--mode', default='auto', choices=['auto', 'press', 'faithful', 'graphic']); c.add_argument('--max-side', type=int)
    A = ap.parse_args()
    if A.cmd == 'snap':
        for r in snap_colors(A.colors, A.stock, A.n):
            print(f"{r['source']:>22}  {r['tier']:7s} -> {r['press_build']}  ({r['why']})  alts: " +
                  ', '.join(f"{x['code']} {x['cmyk']} {x['dE']}" for x in r['alternates']))
    elif A.cmd == 'svg':
        r = process_svg(A.src, A.out, A.stock)
        for d in r['colours']: print(d['source'], d['tier'], d['press_build'], d['why'])
    else:
        print(json.dumps(process_raster(A.src, A.out, A.stock, A.mode, A.max_side), indent=1, default=float))

# ---------------------------------------------------------------- proof colour key (customer-safe)
def colour_key(decisions, stock, path, title='Colour key: your colours and how we print them'):
    """One row per colour: their colour | what it prints as on this stock | the build | plain-words verdict.
    Customer-safe: says 'Curated CMYK <code>', never a vendor, chart brand or profile vendor."""
    rows = [d for d in decisions if d.get('press_build') is not None or d.get('special') == 'paper']
    W, rh = 1400, 72; H = 90 + rh * len(rows) + 50
    S = Image.new('RGB', (W, H), (255, 255, 255)); dr = ImageDraw.Draw(S)
    F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)
    dr.text((30, 24), title, fill=(20, 20, 20), font=F(24))
    dr.text((30, 60), 'YOUR FILE', fill=(110, 110, 110), font=F(13)); dr.text((150, 60), f'ON {stock.upper()} PAPER', fill=(110, 110, 110), font=F(13))
    dr.text((330, 60), 'PRINT BUILD', fill=(110, 110, 110), font=F(13)); dr.text((640, 60), 'WHAT IT MEANS', fill=(110, 110, 110), font=F(13))
    y = 90
    for d in rows:
        src = d['source'] if d['source_kind'] == 'hex' else preview_hex([d['icc_build']], stock)[0]
        dr.rectangle([30, y, 120, y + rh - 20], fill=src, outline=(200, 200, 200))
        b = d['press_build']
        on = '#FFFFFF' if b is None else preview_hex([b], stock, paper=True)[0]
        dr.rectangle([150, y, 300, y + rh - 20], fill=on, outline=(200, 200, 200))
        lab = d['source'] if d['source_kind'] == 'hex' else d['source']
        dr.text((30, y + rh - 18), lab, fill=(90, 90, 90), font=F(11))
        bt = 'paper (no ink)' if b is None else f"C{b[0]:g} M{b[1]:g} Y{b[2]:g} K{b[3]:g}"
        dr.text((330, y + 8), bt, fill=(20, 20, 20), font=F(17))
        if d['tier'] in ('match', 'snap') and not d['special'] and d['source_kind'] == 'hex':
            msg = f"Curated CMYK {d['chosen']['code']}: a tested build, " + ('a match.' if d['tier'] == 'match' else 'very close.')
        elif d['special'] == 'black': msg = 'Pure black ink: crisp text and lines.'
        elif d['special'] == 'paper': msg = 'No ink: the paper shows.'
        elif d['source_kind'] == 'cmyk': msg = f"Your build, kept. Our tested alternative: Curated CMYK {d['chosen']['code']}."
        else: msg = f"Closest printable build. Our tested alternative: Curated CMYK {d['chosen']['code']}."
        if d.get('advisory'): msg += ' Brighter than CMYK can print: ask us about a Pantone ink or foil.'
        import textwrap
        for li, line in enumerate(textwrap.wrap(msg, 78)[:3]):
            dr.text((640, y + 2 + li * 18), line, fill=(20, 20, 20), font=F(15))
        y += rh
    dr.text((30, H - 34), 'Screen colours are approximate. Printed colour is checked against our physical swatch cards.', fill=(120, 120, 120), font=F(12))
    S.save(path); return path
