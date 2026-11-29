# PP-2026-0810 plates v03 (Orders Autopilot run 250, Plate Room, 14 Oct 2026).
# Rebuilt from the customer's own files + his magenta UV maps, matching approved proof v1 exactly:
#  - page 3.625 x 2.125 in (1/16 in house/4over bleed), TrimBox 3.5 x 2 at 4.5 pt
#  - FRONT art at 92.5% placed exactly where v01/proof v1 had it (measured by registration), 1:1 source pixels;
#    bleed / 1 mm edge slivers filled by band reflection (v01 used edge smear streaks)
#  - BACK art at trim, 1/16 bleed by band reflection
#  - masks: his magenta maps, minus front sub-lines + QR + stray specks, plus full logo frame from the art,
#    hairlines thickened to >= 0.25 mm (mask only), vector K100, even-odd, same page/origin
import sys, zlib, json
import numpy as np, cv2, pikepdf
from PIL import Image, ImageCms
from skimage.morphology import skeletonize

IN = '/home/claude/oa250/0810/in/'; OUT = '/home/claude/oa250/0810/out/'; WK = '/home/claude/oa250/0810/work/'
ORDER = 'PP-2026-0810'; V = 'v03'
PW, PH = 3.625, 2.125            # page inches
TRIM = [4.5, 4.5, 256.5, 148.5]  # pt
MDPI = 1200                      # mask work dpi
MW, MH = int(round(PW * MDPI)), int(round(PH * MDPI))
FOGRA = '/usr/share/texlive/texmf-dist/tex/generic/colorprofiles/FOGRA39L_coated.icc'
SRGB = '/usr/share/texlive/texmf-dist/tex/generic/colorprofiles/sRGB.icc'
TAC = 300

def band_reflect(img, top, bottom, left, right, band):
    """Pad by mirroring only the outer `band` px of each edge (repeated), so nothing deeper than the band
    (text, QR frame) is ever mirrored into the bleed."""
    h, w = img.shape[:2]
    out = img
    if top or bottom:
        tb = img[:band]; bb = img[h - band:]
        tpad = cv2.copyMakeBorder(tb, top, 0, 0, 0, cv2.BORDER_REFLECT)[:top] if top else img[:0]
        bpad = cv2.copyMakeBorder(bb, 0, bottom, 0, 0, cv2.BORDER_REFLECT)[band:] if bottom else img[:0]
        out = np.concatenate([tpad, img, bpad], 0)
    if left or right:
        lb = out[:, :band]; rb = out[:, out.shape[1] - band:]
        lpad = cv2.copyMakeBorder(lb, 0, 0, left, 0, cv2.BORDER_REFLECT)[:, :left] if left else out[:, :0]
        rpad = cv2.copyMakeBorder(rb, 0, 0, 0, right, cv2.BORDER_REFLECT)[:, band:] if right else out[:, :0]
        out = np.concatenate([lpad, out, rpad], 1)
    return out

def to_cmyk(rgb):
    tr = ImageCms.buildTransform(ImageCms.getOpenProfile(SRGB), ImageCms.getOpenProfile(FOGRA), 'RGB', 'CMYK',
                                 renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                 flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
    c = np.array(ImageCms.applyTransform(Image.fromarray(rgb), tr)).astype(np.float32)
    tot = c.sum(2)
    over = tot > TAC * 2.55
    if over.any():  # cap TAC by trimming CMY proportionally, K kept
        cmy = c[..., :3].sum(2); k = c[..., 3]
        f = np.where(over, np.clip((TAC * 2.55 - k) / np.maximum(cmy, 1), 0, 1), 1)
        c[..., :3] *= f[..., None]
    return np.clip(np.round(c), 0, 255).astype(np.uint8)

def write_raster_pdf(path, cmyk):
    h, w = cmyk.shape[:2]
    pdf = pikepdf.new()
    img = pikepdf.Stream(pdf, zlib.compress(cmyk.tobytes(), 9))
    img.Type = pikepdf.Name.XObject; img.Subtype = pikepdf.Name.Image
    img.Width = w; img.Height = h; img.ColorSpace = pikepdf.Name.DeviceCMYK; img.BitsPerComponent = 8
    img.Filter = pikepdf.Name.FlateDecode
    W, H = PW * 72, PH * 72
    content = f'q {W:.4f} 0 0 {H:.4f} 0 0 cm /Im0 Do Q'.encode()
    page = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, W, H], TrimBox=TRIM, BleedBox=[0, 0, W, H],
                              Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(Im0=img)),
                              Contents=pikepdf.Stream(pdf, content))
    pdf.pages.append(pikepdf.Page(page))
    name = path.split('/')[-1][:-4]
    pdf.docinfo['/Title'] = name; pdf.docinfo['/Creator'] = 'Print Peppermint Plate Room'
    pdf.save(path)

def write_mask_pdf(path, mask):
    m8 = mask.astype(np.uint8) * 255
    cs, _ = cv2.findContours(m8, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    s = 72 / MDPI; Hpt = PH * 72
    parts = ['q 0 0 0 1 k']
    for c in cs:
        c = cv2.approxPolyDP(c, 0.5, True).reshape(-1, 2)
        if len(c) < 3: continue
        # contour pixels are centres; offset by 0.5 px so the area matches the raster
        pts = [((x + 0.5) * s, Hpt - (y + 0.5) * s) for x, y in c]
        parts.append(f'{pts[0][0]:.3f} {pts[0][1]:.3f} m ' + ' '.join(f'{x:.3f} {y:.3f} l' for x, y in pts[1:]) + ' h')
    parts.append('f* Q')
    pdf = pikepdf.new()
    W, H = PW * 72, PH * 72
    page = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, W, H], TrimBox=TRIM, BleedBox=[0, 0, W, H],
                              Resources=pikepdf.Dictionary(), Contents=pikepdf.Stream(pdf, '\n'.join(parts).encode()))
    pdf.pages.append(pikepdf.Page(page))
    pdf.docinfo['/Title'] = path.split('/')[-1][:-4]; pdf.docinfo['/Creator'] = 'Print Peppermint Plate Room'
    pdf.save(path)
    return len(cs)

def despeckle(b, px_per_mm, min_area_mm2=0.05, near_mm=0.5):
    """Drop isolated dust: components under min_area that are not within near_mm of a real element."""
    n, lab, st, _ = cv2.connectedComponentsWithStats(b.astype(np.uint8), 8)
    area = st[:, 4] / px_per_mm ** 2
    big = np.isin(lab, np.where((area >= min_area_mm2))[0][1:])
    r = max(1, int(round(near_mm * px_per_mm)))
    near = cv2.dilate(big.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
    keep = big.copy(); dropped = []
    for i in range(1, n):
        if area[i] < min_area_mm2:
            comp = lab == i
            if (comp & near).any(): keep |= comp
            else: dropped.append([int(v) for v in st[i][:4]])
    return keep, dropped

def to_page_mask(b, sx, ox, sy, oy):
    """b in source px -> page mask at MDPI. page_px = (src_px * sx + ox) (sx = MDPI/src_ppi on page)."""
    f = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 0.6)
    A = np.float32([[sx, 0, ox + 0.5 * sx - 0.5], [0, sy, oy + 0.5 * sy - 0.5]])
    w = cv2.warpAffine(f, A, (MW, MH), flags=cv2.INTER_CUBIC, borderValue=0)
    return w >= 0.5

def thicken(m, min_mm=0.25):
    r = int(round(min_mm / 2 / 25.4 * MDPI))
    sk = skeletonize(m)
    d = cv2.dilate(sk.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
    return m | d

def magenta(rgb):
    R, G, B = [rgb[..., i].astype(int) for i in range(3)]
    return (R - G > 60) & (B - G > 40)

log = {}
# ---------------- FRONT ----------------
fr = np.array(Image.open(IN + 'front.png').convert('RGB'))       # 1125x675, 300 ppi bleed-size
fm = np.array(Image.open(IN + 'uvfront.png').convert('RGB'))
CPPI = 300 / 0.925                                                  # 1:1 source px at 92.5%
CW, CH = int(round(PW * CPPI)), int(round(PH * CPPI))               # 1176 x 689
OX, OY = 18, -15                                                    # measured v01 / proof v1 placement (px on canvas)
h, w = fr.shape[:2]
# his PNG has a 1 px light-grey line down the left edge (col 0, mean L 176 vs 0 next to it): it would sit 0.2 mm
# outside the left trim, inside cut tolerance -> white sliver on some cards. Replace with the neighbouring black column.
fr_print = fr.copy(); fr_print[:, 0] = fr_print[:, 1]
pad_l, pad_r, pad_b = OX, CW - (OX + w), CH - (OY + h)
# right edge: the QR frame sits ~15 px from the source edge -> band must stay outside it
qr_cols = np.where((fr[465:615, 1080:, 0].astype(int) - fr[465:615, 1080:, 1].astype(int) > 80).mean(0) > 0.3)[0]
band_r = w - (1080 + qr_cols.max()) - 2 if qr_cols.size else 14
band = 12
canvas = band_reflect(fr_print, 0, pad_b, pad_l, 0, band)
canvas = band_reflect(canvas, 0, 0, 0, pad_r, min(band, band_r))
canvas = canvas[-OY:-OY + CH, :CW]
assert canvas.shape[:2] == (CH, CW), canvas.shape
log['front'] = dict(canvas=[CW, CH], ppi=[CW / PW, CH / PH], offset_px=[OX, OY], pads=[pad_l, pad_r, pad_b], band_right=int(min(band, band_r)))
Image.fromarray(canvas).save(WK + 'front_canvas_rgb.png')
write_raster_pdf(OUT + f'{ORDER}_FRONT_1-CMYK_{V}.pdf', to_cmyk(canvas))

# front mask (source px)
b = magenta(fm)
# full logo frame from the art (white rectangle, all 4 sides) - map caught top/bottom/1px of right, missed left
L = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY)
frame = np.zeros_like(b)
white = L > 128
frame[55:80, 25:292] = white[55:80, 25:292]       # top bar
frame[445:475, 25:292] = white[445:475, 25:292]   # bottom bar
frame[55:475, 25:38] = white[55:475, 25:38]       # left side
frame[55:475, 277:292] = white[55:475, 277:292]   # right side
b |= frame
# flat on purpose: the two small lines under the logo (+ the rule between them), and the QR
rows = np.where(b[300:400, 40:275].mean(1) > 0.02)[0] + 300
sub_top = 396
b[sub_top:452, 38:277] = False
b[455:625, 950:1120] = False                      # QR box (never UV)
# stray magenta speck after "HAEBERLE," (customer's map, not intended)
spk = b[165:205, 645:675].sum(); b[165:205, 645:675] = False
b, dropped_f = despeckle(b, 300 / 25.4)
sx = MDPI / CPPI * (CW / PW) / (CW / PW)  # = MDPI/CPPI on x; y uses canvas ppi too
sxp, syp = MDPI * PW / CW * (CW / (PW * CPPI)), MDPI * PH / CH * (CH / (PH * CPPI))
# page px per source px: canvas px per source px = 1 ; page px per canvas px = MW/CW, MH/CH
kx, ky = MW / CW, MH / CH
mf = to_page_mask(b, kx, OX * kx, ky, OY * ky)
mf_raw = mf.copy(); mf = thicken(mf)
np.save(WK + 'front_mask.npy', mf)
nf = write_mask_pdf(OUT + f'{ORDER}_FRONT_2-RAISED-UV_{V}.pdf', mf)
log['front_mask'] = dict(paths=nf, speck_px_removed=int(spk), dust_dropped=dropped_f, sub_lines_cleared_from_row=sub_top,
                         thicken_added_pct=round(float((mf & ~mf_raw).sum() / max(mf_raw.sum(), 1) * 100), 2))

# ---------------- BACK ----------------
bk = np.array(Image.open(IN + 'back.png').convert('RGB'))         # 1659x948 at trim (474 ppi)
bm = np.array(Image.open(IN + 'uvback.png').convert('RGB'))       # art scaled 0.678 into 1125 wide, +16 px top band
bh, bw = bk.shape[:2]
BP = 30                                                             # 1/16 in at 474 ppi = 29.6 px
canvas_b = band_reflect(bk, BP, BP, BP, BP, 12)
BCW, BCH = canvas_b.shape[1], canvas_b.shape[0]
log['back'] = dict(canvas=[BCW, BCH], ppi=[BCW / PW, BCH / PH])
Image.fromarray(canvas_b).save(WK + 'back_canvas_rgb.png')
write_raster_pdf(OUT + f'{ORDER}_BACK_1-CMYK_{V}.pdf', to_cmyk(canvas_b))

bb = magenta(bm)[16:16 + 643, :]                                   # map px (art scaled by 1125/1659)
bb, dropped_b = despeckle(bb, (1125 / 3.5) / 25.4)
k = bw / 1125.0                                                     # art px per map px
kxb, kyb = MW / BCW, MH / BCH
mb = to_page_mask(bb, k * kxb, BP * kxb, (bh / 643.0) * kyb, BP * kyb)
mb_raw = mb.copy(); mb = thicken(mb)
np.save(WK + 'back_mask.npy', mb)
nb = write_mask_pdf(OUT + f'{ORDER}_BACK_2-RAISED-UV_{V}.pdf', mb)
log['back_mask'] = dict(paths=nb, dust_dropped=dropped_b,
                        thicken_added_pct=round(float((mb & ~mb_raw).sum() / max(mb_raw.sum(), 1) * 100), 2))
json.dump(log, open(WK + 'build_log.json', 'w'), indent=1)
print(json.dumps(log, indent=1))
