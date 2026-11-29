"""Peppermint image-prep pipeline v0 (test harness). Deterministic, no generative pixels.
Runs on a working-resolution copy for metrics + variants; writes a compare sheet and metrics JSON.
Usage: python3 prep_v0.py src.jpg out_prefix
"""
import sys, json, io, numpy as np
from PIL import Image, ImageCms, ImageFilter, ImageDraw, ImageFont
from skimage import color

SRC, OUT = sys.argv[1], sys.argv[2]
WORK_W = 1800  # working width for the test

def lab_of(rgb8):
    return color.rgb2lab(rgb8.astype(np.float32) / 255.0)

def srgb_to_lin(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)

def lin_to_srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055)

def metrics(rgb8):
    lab = lab_of(rgb8)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    p = np.percentile(L, [0.1, 1, 5, 50, 95, 99, 99.9])
    neutral = (C < 8) & (L > 20) & (L < 90)
    cast = (float(a[neutral].mean()), float(b[neutral].mean())) if neutral.mean() > 0.005 else None
    clip = float(((rgb8 == 0) | (rgb8 == 255)).any(-1).mean() * 100)
    return dict(L_pct=[round(float(v), 1) for v in p], L_span_5_95=round(float(p[4] - p[2]), 1),
                mean_C=round(float(C.mean()), 1), p95_C=round(float(np.percentile(C, 95)), 1),
                neutral_share_pct=round(float(neutral.mean() * 100), 1),
                neutral_cast_ab=None if cast is None else [round(cast[0], 2), round(cast[1], 2)],
                clipped_pct=round(clip, 3))

def wb_estimates(rgb8):
    lin = srgb_to_lin(rgb8.astype(np.float32) / 255.0).reshape(-1, 3)
    Y = lin @ np.array([0.2126, 0.7152, 0.0722])
    lo, hi = np.percentile(Y, [1, 99])
    keep = (Y > lo) & (Y < hi) & (lin.max(1) < 0.98)
    gw = lin[keep].mean(0)
    wp = np.percentile(lin[keep], 99, axis=0)
    # grey-edge (1st order) on a blurred copy
    g = srgb_to_lin(np.asarray(Image.fromarray(rgb8).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255)
    gx = np.abs(np.diff(g, axis=1))[:-1]; gy = np.abs(np.diff(g, axis=0))[:, :-1]
    ge = np.sqrt(gx ** 2 + gy ** 2).reshape(-1, 3).mean(0)
    ests = {k: v / np.linalg.norm(v) for k, v in dict(grey_world=gw, white_patch=wp, grey_edge=ge).items()}
    neutral = np.ones(3) / np.sqrt(3)
    ang = lambda u, v: float(np.degrees(np.arccos(np.clip(u @ v, -1, 1))))
    keys = list(ests)
    spread = max(ang(ests[i], ests[j]) for i in keys for j in keys if i < j)
    med = np.median(np.stack(list(ests.values())), 0); med /= np.linalg.norm(med)
    return ests, med, spread, ang(med, neutral)

def apply_wb(rgb8, illum, strength):
    lin = srgb_to_lin(rgb8.astype(np.float32) / 255.0)
    gains = (illum.mean() / illum) ** strength
    gains /= gains @ np.array([0.2126, 0.7152, 0.0722])  # keep luminance
    return (lin_to_srgb(lin * gains) * 255 + 0.5).astype(np.uint8)

def mono_levels(rgb8, clip_lo=0.2, clip_hi=0.1, max_shift_L=10):
    lab = lab_of(rgb8); L = lab[..., 0]
    lo, hi = np.percentile(L, [clip_lo, 100 - clip_hi])
    tlo, thi = 5.0, 96.0
    lo = max(lo, tlo - max_shift_L) if lo < tlo else min(lo, tlo + max_shift_L)
    hi = min(hi, thi + max_shift_L) if hi > thi else max(hi, thi - max_shift_L)
    lab[..., 0] = np.clip((L - lo) / (hi - lo) * (thi - tlo) + tlo, 0, 100)
    # keep chroma proportional so colour doesn't wash out
    return (np.clip(color.lab2rgb(lab), 0, 1) * 255 + 0.5).astype(np.uint8), (round(float(lo), 1), round(float(hi), 1))

def vibrance(rgb8, v=0.15, cref=75):
    lab = lab_of(rgb8); a, b = lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    k = 1 + v * (1 - np.minimum(C / cref, 1))
    lab[..., 1] *= k; lab[..., 2] *= k
    return (np.clip(color.lab2rgb(lab), 0, 1) * 255 + 0.5).astype(np.uint8)

def lab_boost(rgb8, amt=0.12, contrast=0.06):
    """Margulis-style 'colour boost': steepen a/b about 0, mild L S-curve. Enhanced mode only."""
    lab = lab_of(rgb8)
    lab[..., 1] *= (1 + amt); lab[..., 2] *= (1 + amt)
    L = lab[..., 0] / 100
    lab[..., 0] = 100 * (L + contrast * np.sin(2 * np.pi * (L - 0.5)) / (2 * np.pi) * 2)
    return (np.clip(color.lab2rgb(lab), 0, 1) * 255 + 0.5).astype(np.uint8)

def sharpen_L(rgb8, radius, amount, threshold):
    lab = lab_of(rgb8)
    Lim = Image.fromarray((lab[..., 0] * 2.55).clip(0, 255).astype(np.uint8))
    Ls = np.asarray(Lim.filter(ImageFilter.UnsharpMask(radius, amount, threshold))).astype(np.float32) / 2.55
    lab[..., 0] = Ls
    return (np.clip(color.lab2rgb(lab), 0, 1) * 255 + 0.5).astype(np.uint8)

SRGB = ImageCms.createProfile('sRGB')
P = {k: ImageCms.getOpenProfile(f) for k, f in dict(coated='GRACoL2013_CRPC6.icc', uncoated='GRACoL2013UNC_CRPC3.icc').items()}
INT = {'relcol': ImageCms.Intent.RELATIVE_COLORIMETRIC, 'perc': ImageCms.Intent.PERCEPTUAL}
BPC = ImageCms.Flags.BLACKPOINTCOMPENSATION

def to_cmyk(rgb8, prof, intent):
    xf = ImageCms.buildTransform(SRGB, P[prof], 'RGB', 'CMYK', renderingIntent=INT[intent], flags=BPC)
    return ImageCms.applyTransform(Image.fromarray(rgb8), xf)

def softproof(cmyk_im, prof, paper=True):
    """CMYK -> sRGB. paper=True uses absolute colorimetric to show paper white (what it looks like on the sheet)."""
    intent = ImageCms.Intent.ABSOLUTE_COLORIMETRIC if paper else ImageCms.Intent.RELATIVE_COLORIMETRIC
    xf = ImageCms.buildTransform(P[prof], SRGB, 'CMYK', 'RGB', renderingIntent=intent, flags=0 if paper else BPC)
    return np.asarray(ImageCms.applyTransform(cmyk_im, xf))

def gamut(rgb8, cmyk_im, prof):
    back = softproof(cmyk_im, prof, paper=False)
    dE = color.deltaE_ciede2000(lab_of(rgb8), lab_of(back))
    return dict(oog_pct_dE3=round(float((dE > 3).mean() * 100), 1), dE_mean=round(float(dE.mean()), 2),
                dE_p95=round(float(np.percentile(dE, 95)), 2)), dE

def tac(cmyk_im):
    t = np.asarray(cmyk_im).astype(np.float32).sum(-1) / 255 * 100
    return dict(tac_max=round(float(t.max()), 1), tac_p999=round(float(np.percentile(t, 99.9)), 1))

# ---------------- run ----------------
full = Image.open(SRC).convert('RGB')
src_icc = full.info.get('icc_profile')
w, h = full.size
work = np.asarray(full.resize((WORK_W, round(h * WORK_W / w)), Image.LANCZOS))
log = dict(source=dict(size=[w, h], icc_embedded=bool(src_icc), print_in=[17.236, 22.236],
                       eff_ppi=round(w / 17.236)), stages=[])
log['before'] = metrics(work)

ests, illum, spread, cast_deg = wb_estimates(work)
log['wb'] = dict(estimators={k: [round(float(x), 4) for x in v] for k, v in ests.items()},
                 spread_deg=round(spread, 2), cast_deg=round(cast_deg, 2))
if spread <= 4 and cast_deg <= 8:
    strength, why = 1.0, 'estimators agree, moderate cast: full correction'
elif cast_deg < 1.0:
    strength, why = 0.0, 'no meaningful cast'
else:
    strength, why = 0.0 if spread > 8 else 0.5, f'estimators disagree ({spread:.1f} deg) -> dominant-hue art, {"skip" if spread > 8 else "half"} + human flag'
log['wb'].update(strength=strength, decision=why)
faith = apply_wb(work, illum, strength) if strength else work.copy()
faith, lv = mono_levels(faith)
log['levels_in_L'] = lv
m = metrics(faith)
if m['mean_C'] < 18 and m['L_span_5_95'] < 55:
    faith = vibrance(faith); log['vibrance'] = 'applied v=0.15 (flat-photo signature)'
else:
    log['vibrance'] = f"skipped (mean C* {m['mean_C']}, span {m['L_span_5_95']})"
# output sharpen at real size: work copy is ~1800/5967 of full, so scale radius (17x22 in at ~50cm viewing -> 1.8px @300ppi)
r_full = 1.8 * (346 / 300); r_work = max(0.3, r_full * WORK_W / w)
faith = sharpen_L(faith, r_work, 90, 3)
enh = lab_boost(faith)

variants = {}
variants['A_as_received_coated_profile'] = (work, 'coated', 'relcol')        # the v01 mistake class
variants['B_as_received_uncoated'] = (work, 'uncoated', 'relcol')
variants['C_faithful_uncoated'] = (faith, 'uncoated', 'relcol')
variants['D_enhanced_uncoated'] = (enh, 'uncoated', 'relcol')
variants['E_enhanced_uncoated_perceptual'] = (enh, 'uncoated', 'perc')

sheets = {}
for k, (rgb, prof, intent) in variants.items():
    cm = to_cmyk(rgb, prof, intent)
    g, dE = gamut(rgb, cm, prof)
    # what the sheet looks like on UNCOATED paper (A: coated numbers run on an uncoated press)
    sp = softproof(cm, 'uncoated', paper=True)
    entry = dict(profile=prof, intent=intent, **g, **tac(cm), screen=metrics(rgb), on_paper=metrics(sp))
    entry['edit_dE_vs_received'] = round(float(np.median(color.deltaE_ciede2000(lab_of(work), lab_of(rgb)))), 2)
    log['stages'].append({k: entry}); sheets[k] = sp
    if k == 'C_faithful_uncoated':
        dEmap = dE

# ---- compare sheet ----
names = ['received (screen)', 'A coated profile, on uncoated paper', 'B as received, uncoated',
         'C Faithful, uncoated', 'D Enhanced, uncoated']
tiles = [work] + [sheets[k] for k in list(variants)[:4]]
tw = 560; th = round(work.shape[0] * tw / work.shape[1])
cw, ch = 520, 520  # detail crop from face/crown area
cy, cx = int(work.shape[0] * 0.22), int(work.shape[1] * 0.36)
W = len(tiles) * (tw + 20) + 20; H = th + ch * tw // cw + 140
sheet = Image.new('RGB', (W, H), (245, 243, 238)); d = ImageDraw.Draw(sheet)
try:
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
except Exception:
    f = ImageFont.load_default()
for i, (t, n) in enumerate(zip(tiles, names)):
    x = 20 + i * (tw + 20)
    sheet.paste(Image.fromarray(t).resize((tw, th), Image.LANCZOS), (x, 50))
    crop = Image.fromarray(t[cy:cy + ch, cx:cx + cw]).resize((tw, tw), Image.LANCZOS)
    sheet.paste(crop, (x, 70 + th))
    d.text((x, 18), n, fill=(30, 30, 30), font=f)
d.text((20, H - 40), 'Soft proofs on GRACoL 2013 Uncoated (CRPC3), paper white simulated. Screen preview only: not a contract proof.', fill=(90, 90, 90), font=f)
sheet.save(f'{OUT}_compare.jpg', quality=88)
hm = (np.clip(dEmap / 10, 0, 1) * 255).astype(np.uint8)
Image.fromarray(hm).save(f'{OUT}_gamut_dE_C.png')
json.dump(log, open(f'{OUT}_metrics.json', 'w'), indent=1)
print(json.dumps(log, indent=1))
