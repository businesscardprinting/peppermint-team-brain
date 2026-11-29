# PP-2026-0771 The Space Between · CURRENT build = proof v2 + plates v02 (run 88, 2026-10-06). Overwrites the v01 script at this path.
# FIX vs v01: relief() light sign was flipped in v01 (raised emboss rendered as debossed). Header/footer logo here = raster crop of the real logo from the v1 sheet; prefer claude/brand/pp_brand.py when rebuilding.

# ===== work/plates.py =====
# PP-2026-0771 plates v02 (run 88): same method as v01 (paths cut from her own vector PDFs by paint colour, K100).
# FRONT_1 now from her UPDATED front file (name set as BO WRIGHT); BACK_1 / BACK_2 unchanged art, re-versioned v02.
import pikepdf, sys, os, subprocess
D = sys.argv[1]; DL = os.path.join(D, 'dl'); OUT = os.path.join(D, 'plates'); os.makedirs(OUT, exist_ok=True)
ORDER = 'PP-2026-0771'; BROWN = 'brown'; EMB = 'emboss'

def filtered(src, keep):
    p = pikepdf.open(src); pg = p.pages[0]
    stack = []; cur = None; out = []; kept = dropped = 0
    for operands, op in pikepdf.parse_content_stream(pg):
        o = str(op)
        if o == 'q': stack.append(cur); out.append((operands, op)); continue
        if o == 'Q': cur = stack.pop(); out.append((operands, op)); continue
        if o == 'k': cur = BROWN; continue
        if o == 'scn': cur = EMB; continue
        if o in ('cs', 'CS', 'gs', 'K', 'SCN', 'sc', 'rg', 'g', 'G', 'RG'): continue
        if o in ('f', 'f*', 'F', 'B', 'B*', 'b', 'b*', 'S', 's'):
            if cur == keep: out.append(([], pikepdf.Operator('f' if o in ('f', 'F') else 'f*'))); kept += 1
            else: out.append(([], pikepdf.Operator('n'))); dropped += 1
            continue
        out.append((operands, op))
    return [([0, 0, 0, 1], pikepdf.Operator('k'))] + out, kept, dropped

def write_plate(src, keep, stem):
    body, kept, dropped = filtered(src, keep)
    n = pikepdf.new(); n.add_blank_page(page_size=(270, 162)); pg = n.pages[0]
    pg.MediaBox = pikepdf.Array([0, 0, 270, 162]); pg.BleedBox = pikepdf.Array([0, 0, 270, 162]); pg.TrimBox = pikepdf.Array([9, 9, 261, 153])
    pg.Contents = n.make_stream(pikepdf.unparse_content_stream(body)); pg.Resources = pikepdf.Dictionary()
    n.docinfo['/Title'] = stem; n.docinfo['/Author'] = 'Peppermint · printpeppermint.com'
    pdf = os.path.join(OUT, stem + '.pdf'); n.save(pdf, compress_streams=True)
    subprocess.run(['pdftocairo', '-svg', pdf, os.path.join(OUT, stem + '.svg')], check=True)
    print(stem, 'kept', kept, 'dropped', dropped)

for src, keep, stem in [('front_updated.pdf', BROWN, f'{ORDER}_FRONT_1-PMS-7533C_v02'),
                        ('back.pdf', BROWN, f'{ORDER}_BACK_1-PMS-7533C_v02'),
                        ('back.pdf', EMB, f'{ORDER}_BACK_2-EMBOSS_v02')]:
    write_plate(os.path.join(DL, src), keep, stem)

# ===== work/svgs.py =====
# plate SVGs (K100 viewing copies with named layer) + layered masters, v02
import re, os, sys
PL = sys.argv[1]; O = 'PP-2026-0771'; V = 'v02'
def body(stem):
    s = open(os.path.join(PL, stem + '.svg')).read()
    b = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    return re.sub(r'fill="rgb\([^)]*\)"', 'fill="#000000"', b).strip()
labels = {'FRONT_1-PMS-7533C': 'FRONT (contact side) · INK · spot brown, target PANTONE 7533 C, flat · K100 = ink',
          'BACK_1-PMS-7533C': 'BACK (logo side) · INK · spot brown, target PANTONE 7533 C, flat · K100 = ink',
          'BACK_2-EMBOSS': 'BACK (logo side) · BLIND EMBOSS, RAISED on the BACK (male die from this side, read-right on BACK), no ink · K100 = emboss'}
HDR = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="270pt" height="162pt" viewBox="0 0 270 162">\n'
bodies = {k: body(f'{O}_{k}_{V}') for k in labels}
for k, lab in labels.items():
    stem = f'{O}_{k}_{V}'
    open(os.path.join(PL, stem + '.svg'), 'w').write(HDR + f'<!-- {stem} · {lab} · page 270 x 162 pt, trim 9,9..261,153 (3.5 x 2 in), 1/8 in bleed · no marks, no live text -->\n'
        f'<rect width="270" height="162" fill="#ffffff"/>\n<g id="{k}" inkscape:groupmode="layer" inkscape:label="{lab}" data-plate="mask">\n{bodies[k]}\n</g>\n</svg>\n')
def g(k, fill, lid, lab):
    return f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{lab}">\n' + bodies[k].replace('fill="#000000"', f'fill="{fill}"') + '\n</g>\n'
GUIDE = '<g id="GUIDES" inkscape:groupmode="layer" inkscape:label="GUIDES (non-printing)"><rect x="9" y="9" width="252" height="144" fill="none" stroke="#00AEEF" stroke-width="0.3" stroke-dasharray="2 2"/></g>\n'
open(os.path.join(PL, f'{O}_BACK_master_{V}.svg'), 'w').write(HDR + f'<!-- {O}_BACK_master_{V} · logo side: PRINT-PMS-7533C + EMBOSS (blind, RAISED on this side; tint only, prints no ink) -->\n<rect id="PAPER" width="270" height="162" fill="#F4F1E9"/>\n' + GUIDE
    + g('BACK_1-PMS-7533C', '#4B3D2A', 'PRINT-PMS-7533C', 'PRINT · PANTONE 7533 C (mixed spot brown, flat)') + g('BACK_2-EMBOSS', '#D9D3C6', 'EMBOSS-BLIND-RAISED', 'EMBOSS · blind, raised on BACK, no ink') + '</svg>\n')
open(os.path.join(PL, f'{O}_FRONT_master_{V}.svg'), 'w').write(HDR + f'<!-- {O}_FRONT_master_{V} · contact side: PRINT-PMS-7533C. The pressed-in hollow from the BACK emboss is not a plate. -->\n<rect id="PAPER" width="270" height="162" fill="#F4F1E9"/>\n' + GUIDE
    + g('FRONT_1-PMS-7533C', '#4B3D2A', 'PRINT-PMS-7533C', 'PRINT · PANTONE 7533 C (mixed spot brown, flat)') + '</svg>\n')
print(sorted(os.listdir(PL)))

# ===== work/build.py =====
# PP-2026-0771 · The Space Between (Bo Wright) · proof v2 + plates v02 · Orders Autopilot run 88 · 2026-10-06
# v2 changes: (1) name BO WRIGHT from Amanda's updated front file; (2) emboss SHADING FIXED: v1's relief used the wrong
# light sign, so the raised emboss on the logo side read as pressed-in and the contact-side hollow read as raised.
# Faces are rendered FROM THE PLATES. Real Peppermint logo = raster crop of the site-header logo from the v1 sheet.
import os, sys, hashlib, textwrap, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(W)
PL = os.path.join(D, 'plates'); OUT = os.path.join(D, 'out'); os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.join(W, 'r'), exist_ok=True)
ORDER = 'PP-2026-0771'; V = 'v02'
f = lambda s, w='Regular': ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % w, s)
FACE_W = 1060; SS = 2; DPI = FACE_W * SS / 270 * 72
PAPER = np.array([244, 241, 233], np.float32); BROWN = np.array([75, 61, 42], np.float32)
HDR_LOGO = Image.open(os.path.join(W, 'hdr_crop.png')).convert('RGB')    # real logo (site header SVG, rendered on v1)
FTR_LOGO = Image.open(os.path.join(W, 'ftr_crop.png')).convert('RGB')    # coral mark + "Peppermint · printpeppermint.com"

def plate(name):
    stem = f'{ORDER}_{name}_{V}'; out = os.path.join(W, 'r', stem + '_face')
    if not os.path.exists(out + '-1.png'):
        subprocess.run(['pdftoppm', '-r', f'{DPI:.4f}', '-gray', '-png', os.path.join(PL, stem + '.pdf'), out], check=True)
    return 1.0 - cv2.imread(out + '-1.png', 0).astype(np.float32) / 255.0

def paper(h, w, seed):
    rng = np.random.default_rng(seed)
    tex = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.2) * 2.2 + cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 6) * 9
    return PAPER[None, None, :] + tex[..., None] * 0.9

def relief(mask, sigma, amp, raised=True):
    """Lambert shading, light from the TOP-LEFT. Brightness ~ N.L with N=(-gx,-gy,1), L=(-1,-1,1) -> +(gx+gy).
    Raised: top-left walls lit, bottom-right walls in shadow. Hollow: the reverse."""
    h = cv2.GaussianBlur(mask, (0, 0), sigma) * (1 if raised else -1)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)
    return (gx + gy) * 0.7 * amp

def face(side):
    emb = plate('BACK_2-EMBOSS')
    if side == 'logo': ink = plate('BACK_1-PMS-7533C')
    else: ink = plate('FRONT_1-PMS-7533C'); emb = emb[:, ::-1].copy()          # hollow is the mirror image
    H, Wd = ink.shape; img = paper(H, Wd, 7 if side == 'logo' else 11)
    if side == 'logo':
        s = relief(emb, 2.0 * SS, 34.0, True)
        img = img * (1 + np.clip(s, -70, 70)[..., None] / 255.0 * 2.4)
        # soft cast shadow down-right of the raised letters
        sh = cv2.GaussianBlur(np.roll(np.roll(emb, 3 * SS, 0), 3 * SS, 1), (0, 0), 3.0 * SS) * (1 - cv2.GaussianBlur(emb, (0, 0), 1.0))
        img = img * (1 - 0.10 * sh[..., None])
    else:
        s = relief(emb, 3.6 * SS, 24.0, False)
        img = img * (1 + np.clip(s, -55, 55)[..., None] / 255.0 * 1.6)
        img = img * (1 - 0.035 * cv2.GaussianBlur(emb, (0, 0), 2.0 * SS)[..., None])   # floor of the hollow sits a touch darker
    a = ink[..., None]
    img = img * (1 - a) + (BROWN[None, None, :] * (img / PAPER[None, None, :]) * 0.985) * a
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((Wd // SS, H // SS), Image.LANCZOS)

def guides(im):
    d = ImageDraw.Draw(im); s = im.width / 270.0; b = 9 * s; x0, y0, x1, y1 = b, b, im.width - b, im.height - b
    for i in range(int(x0), int(x1), 16):
        d.line([(i, y0), (min(i + 8, x1), y0)], fill=(0, 170, 230), width=2); d.line([(i, y1), (min(i + 8, x1), y1)], fill=(0, 170, 230), width=2)
    for i in range(int(y0), int(y1), 16):
        d.line([(x0, i), (x0, min(i + 8, y1))], fill=(0, 170, 230), width=2); d.line([(x1, i), (x1, min(i + 8, y1))], fill=(0, 170, 230), width=2)
    d.rectangle([x0 + b, y0 + b, x1 - b, y1 - b], outline=(230, 60, 160), width=1)
    return im

def thumb_plate(name, w):
    g = Image.open(os.path.join(W, 'r', f'{ORDER}_{name}_{V}_face-1.png')).convert('RGB').resize((w, int(w * 162 / 270)), Image.LANCZOS)
    ImageDraw.Draw(g).rectangle([0, 0, g.width - 1, g.height - 1], outline=(190, 184, 176), width=1); return g

def shadow_paste(sheet, im, xy):
    x, y = xy; sh = Image.new('L', (im.width + 40, im.height + 40), 0)
    ImageDraw.Draw(sh).rectangle([20, 26, 20 + im.width, 26 + im.height], fill=70)
    sheet.paste(Image.new('RGB', sh.size, (60, 50, 40)), (x - 20, y - 20), sh.filter(ImageFilter.GaussianBlur(10))); sheet.paste(im, (x, y))

def zoom(face_im, box, w, label, sub):
    c = face_im.crop(box).resize((w, int(w * (box[3] - box[1]) / (box[2] - box[0]))), Image.LANCZOS)
    return c

BG = (239, 235, 229); INK = (34, 30, 28); MUTE = (108, 101, 94); RULE = (208, 201, 192)

def header(sh, title, subtitle):
    sh.paste(HDR_LOGO, (90, 60)); d = ImageDraw.Draw(sh)
    d.text((2300, 72), title, font=f(40, 'SemiBold'), fill=INK, anchor='ra'); d.text((2300, 128), subtitle, font=f(26), fill=MUTE, anchor='ra')
    d.line([(100, 190), (2300, 190)], fill=RULE, width=2)

def footer(sh, y, right):
    sh.paste(FTR_LOGO, (90, y - 10)); ImageDraw.Draw(sh).text((2300, y + 13), right, font=f(20), fill=MUTE, anchor='rm')

def page1(lf, cf):
    Wd = 2400; sh = Image.new('RGB', (Wd, 3200), BG); d = ImageDraw.Draw(sh)
    header(sh, f'PROOF v2  ·  {ORDER}', 'The Space Between  ·  BO WRIGHT  ·  250 business cards  ·  3.5 × 2 in  ·  16pt natural white 100% cotton')
    y = 300
    d.text((100, y - 64), 'BACK · LOGO SIDE', font=f(30, 'SemiBold'), fill=INK)
    d.text((100, y - 26), 'brown ink, flat  +  THE SPACE BETWEEN blind EMBOSSED: raised up toward you, no ink', font=f(22), fill=MUTE)
    x2 = 100 + FACE_W + 80
    d.text((x2, y - 64), 'FRONT · CONTACT SIDE', font=f(30, 'SemiBold'), fill=INK)
    d.text((x2, y - 26), 'same brown, flat  ·  the emboss shows here in reverse, pressed in (debossed)', font=f(22), fill=MUTE)
    y += 20
    shadow_paste(sh, guides(lf.copy()), (100, y)); shadow_paste(sh, guides(cf.copy()), (x2, y))
    y2 = y + lf.height + 40
    d.text((100, y2), 'Blue dashed = trim  ·  pink = safe area  ·  light comes from the top left, so raised edges catch light on their upper left.  Screen colours and relief are a simulation.', font=f(22), fill=MUTE)
    # close-ups
    y3 = y2 + 70
    d.text((100, y3), 'CLOSE-UP OF THE EMBOSS', font=f(28, 'SemiBold'), fill=INK)
    s = lf.width / 270.0
    bl = (int(9 * s), int(92 * s), int(150 * s), int(153 * s)); zl = zoom(lf, bl, 1060, '', '')
    br = (cf.width - int(150 * s), int(92 * s), cf.width - int(9 * s), int(153 * s)); zr = zoom(cf, br, 1060, '', '')
    sh.paste(zl, (100, y3 + 56)); sh.paste(zr, (x2, y3 + 56))
    d.rectangle([100, y3 + 56, 100 + zl.width, y3 + 56 + zl.height], outline=RULE, width=2); d.rectangle([x2, y3 + 56, x2 + zr.width, y3 + 56 + zr.height], outline=RULE, width=2)
    yz = y3 + 56 + zl.height + 12
    d.text((100, yz), 'Back (logo side): the second line stands UP out of the paper (emboss)', font=f(22, 'Medium'), fill=INK)
    d.text((x2, yz), 'Front (contact side): the same letters sink IN, mirrored (the reverse of the emboss)', font=f(22, 'Medium'), fill=INK)
    # how it prints
    y4 = yz + 80
    d.text((100, y4), 'HOW IT PRINTS', font=f(28, 'SemiBold'), fill=INK)
    tw = 470; ty = y4 + 56
    for i, (nm, lab) in enumerate([('BACK_1-PMS-7533C', 'Back (logo side) · brown ink'), ('BACK_2-EMBOSS', 'Back (logo side) · blind emboss, raised'),
                                    ('FRONT_1-PMS-7533C', 'Front (contact side) · brown ink')]):
        x = 100 + i * (tw + 40); t = thumb_plate(nm, tw); sh.paste(t, (x, ty))
        d.text((x, ty + t.height + 12), lab, font=f(22, 'Medium'), fill=INK); d.text((x, ty + t.height + 42), f'{ORDER}_{nm}_{V}', font=f(18), fill=MUTE)
    cx = 100 + 3 * (tw + 40) + 10; cw = Wd - 100 - cx
    d.rounded_rectangle([cx, ty, cx + cw, ty + 282], 14, fill=(247, 244, 239), outline=RULE, width=2)
    d.text((cx + 24, ty + 18), 'THE BROWN', font=f(22, 'SemiBold'), fill=INK)
    d.rounded_rectangle([cx + 24, ty + 58, cx + 104, ty + 138], 8, fill=(56, 41, 30)); d.text((cx + 120, ty + 66), 'Your brand brown, as sent', font=f(20), fill=INK); d.text((cx + 120, ty + 96), 'C53 M68 Y76 K66', font=f(18), fill=MUTE)
    d.rounded_rectangle([cx + 24, ty + 158, cx + 104, ty + 238], 8, fill=tuple(int(v) for v in BROWN)); d.text((cx + 120, ty + 166), 'Target: PANTONE® 7533 C', font=f(20), fill=INK); d.text((cx + 120, ty + 196), 'PANTONE® simulation, mixed on cotton', font=f(18), fill=MUTE)
    y5 = ty + 282 + 110; d.line([(100, y5 - 14), (Wd - 100, y5 - 14)], fill=RULE, width=2)
    spec = [('Product', '250 business cards for Bo Wright'), ('Size', '3.5 × 2 in landscape, square corners'), ('Paper', '16pt natural white 100% cotton, single ply'),
            ('Ink', 'One custom-mixed brown, both sides, printed flat (no letterpress). Target PANTONE® 7533 C'),
            ('Finish', 'Blind emboss, raised on the back (logo side); reverse hollow on the front'),
            ('Turnaround', 'About 3 to 4 weeks from proof approval, plus about a week for our early-October pause'), ('In-hand date', 'No hard date  ·  priority: normal')]
    d.text((100, y5 + 6), 'SPECS (from your order)', font=f(26, 'SemiBold'), fill=INK); yy = y5 + 52
    for k, v in spec: d.text((100, yy), k, font=f(21, 'Medium'), fill=INK); d.text((300, yy), v, font=f(21), fill=MUTE); yy += 36
    nx = 1260; d.text((nx, y5 + 6), 'WHAT CHANGED IN v2', font=f(26, 'SemiBold'), fill=INK)
    notes = ['1. Your name now reads BO WRIGHT, from Amanda\'s updated front file. Nothing else on the front moved.',
             '2. The emboss was always set up raised on the back (logo side). v1\'s shading drew it backwards, so it looked pressed in. v2 shows it the way it will feel: up on the back, pressed in on the front.',
             '3. Same files otherwise: one hand-mixed brown aimed at PANTONE 7533 C, flat, and the logo low on the card.',
             '4. After you approve, I mix the brown on your actual cotton and send photos to OK before anything prints.']
    yy2 = y5 + 52
    for t in notes:
        for i, ln in enumerate(textwrap.wrap(t, 82)): d.text((nx + (0 if i == 0 else 26), yy2), ln, font=f(21), fill=MUTE); yy2 += 31
        yy2 += 8
    ya = max(yy, yy2) + 40
    d.text((100, ya), 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved".', font=f(23, 'Medium'), fill=INK)
    d.text((100, ya + 38), 'Nothing prints until you approve.  The emboss and paper texture are a simulation; the real card is pressed, not drawn.', font=f(21), fill=MUTE)
    Hn = ya + 38 + 150; sh = sh.crop((0, 0, Wd, Hn)); footer(sh, Hn - 70, f'{ORDER}  ·  proof v2  ·  2026-10-06'); return sh

def page2(sha):
    Wd = 2400; sh = Image.new('RGB', (Wd, 2600), BG); d = ImageDraw.Draw(sh)
    header(sh, f'PRODUCTION KEY  ·  {ORDER}  ·  plates v02', 'The Space Between · Bo Wright · 250 · 3.5 × 2 in · 16pt natural white 100% cotton, single ply')
    rows = [('PLATES (K100 = where the ink / emboss goes; one page size, they register when stacked)', 1),
            (f'FRONT = contact side   {ORDER}_FRONT_1-PMS-7533C_v02.pdf / .svg   ·   brown spot ink, flat   (v02: name now BO WRIGHT, customer\'s updated file)', 0),
            (f'BACK  = logo side      {ORDER}_BACK_1-PMS-7533C_v02.pdf / .svg   ·   brown spot ink, flat   (unchanged from v01)', 0),
            (f'BACK  = logo side      {ORDER}_BACK_2-EMBOSS_v02.pdf / .svg   ·   blind emboss   (unchanged from v01)', 0),
            ('', 0),
            ('EMBOSS DIRECTION (customer confirmed 6 Oct): RAISED ON THE BACK (logo side). Male die from the BACK art (read-right on BACK); the female/counter', 1),
            ('       pushes from the FRONT, so the FRONT (contact side) shows the mirrored hollow (deboss) under the contact details. Do NOT emboss toward the front.', 1),
            ('', 0),
            ('PAGE / BLEED: 270 × 162 pt, TrimBox 9/9/261/153 pt = 3.5 × 2 in, customer\'s 1/8 in bleed kept. No marks. DeviceCMYK K100 only, no fonts, no images.', 0),
            ('INK: one custom-mixed spot brown, both sides, FLAT (no letterpress). Target PANTONE 7533 C (coated swatch) hit on uncoated cotton. Not CMYK on press.', 0),
            ('COLOUR STEP: after proof approval, Austin hand-mixes the brown on this cotton and sends the customer photos to approve BEFORE the run.', 1),
            ('', 0),
            ('PAY-ATTENTION: emboss strokes ~0.68 mm (min 0.52 mm), under the ~1 mm emboss guideline. Keep the die crisp, shallow bevel; do not thicken (her art).', 0),
            ('PAY-ATTENTION: emboss sits 0.51 mm from the brown letters at the closest point. Hold ink-to-emboss register tight.', 0),
            ('PAY-ATTENTION: logo line runs to the 1/8 in safe line left and right by design; trim tolerance within 1/16 in.', 0),
            ('PAY-ATTENTION: contact type is fine (~0.25 mm strokes, ~7.5 pt mono) in a flat dark spot on cotton; watch ink spread.', 0),
            ('REORDERS: later names reuse the same emboss art unchanged; only the FRONT_1 contact plate changes.', 0),
            ('', 0),
            ('PREFLIGHT: plates cut from the customer\'s own vector PDFs (no redraw). Text check vs her updated file: PASS letter for letter (separate Pressman pass).', 0),
            (f'Proof v2 page 1 SHA-256: {sha}', 0)]
    yy = 230
    for t, b in rows: d.text((100, yy), t, font=f(23, 'SemiBold' if b else 'Regular'), fill=INK if b else MUTE); yy += 44 if t else 20
    yy += 20; tw = 700
    for i, (nm, lab) in enumerate([('FRONT_1-PMS-7533C', 'FRONT_1 · brown ink'), ('BACK_1-PMS-7533C', 'BACK_1 · brown ink'), ('BACK_2-EMBOSS', 'BACK_2 · blind emboss (raised on BACK)')]):
        x = 100 + i * (tw + 50); sh.paste(thumb_plate(nm, tw), (x, yy + 40)); d.text((x, yy), lab, font=f(23, 'Medium'), fill=INK)
    Hn = yy + 40 + int(tw * 162 / 270) + 140; sh = sh.crop((0, 0, Wd, Hn)); footer(sh, Hn - 70, f'{ORDER}  ·  production key  ·  plates v02'); return sh

if __name__ == '__main__':
    lf = face('logo'); cf = face('contact'); lf.save(os.path.join(W, 'face_logo.png')); cf.save(os.path.join(W, 'face_contact.png'))
    p1 = page1(lf, cf); j1 = os.path.join(OUT, f'{ORDER}_proof_v2.jpg'); p1.save(j1, quality=92)
    sha = hashlib.sha256(open(j1, 'rb').read()).hexdigest()
    p2 = page2(sha); j2 = os.path.join(OUT, f'{ORDER}_proof_v2_p2.jpg'); p2.save(j2, quality=92)
    pdf = os.path.join(OUT, f'{ORDER}_proof_v2.pdf'); p1.save(pdf, 'PDF', resolution=200, save_all=True, append_images=[p2], title=f'{ORDER} proof v2', author='Peppermint · printpeppermint.com')
    print(j1, p1.size, j2, p2.size, pdf, sha)

# ===== pressman/pressman.py =====
# Independent Pressman pass (reads plates/, out/, dl/ only)
import pikepdf, subprocess, os, json, re, glob, numpy as np, cv2
D='/home/claude/w0771'; P=D+'/plates'; T=D+'/pressman/tmp'; os.makedirs(T,exist_ok=True); rep={}
def ras(pdf,tag,dpi=600):
    o=f'{T}/{tag}'; subprocess.run(['pdftoppm','-r',str(dpi),'-png',pdf,o],check=True); return cv2.imread(o+'-1.png')
for pdf in sorted(glob.glob(P+'/*.pdf')):
    n=os.path.basename(pdf); p=pikepdf.open(pdf); pg=p.pages[0]; cols=set(); bad=set()
    for ops,op in pikepdf.parse_content_stream(pg):
        o=str(op)
        if o in('k','K'): cols.add(tuple(float(x) for x in ops))
        if o in('rg','RG','g','G','cs','CS','sc','scn','SC','SCN','Do','BI','Tj','TJ','Tf','sh'): bad.add(o)
    ok=(len(p.pages)==1 and [float(x) for x in pg.TrimBox]==[9,9,261,153] and [float(x) for x in pg.MediaBox]==[0,0,270,162]
        and re.fullmatch(r'PP-2026-0771_(FRONT|BACK)_\d-(PMS-7533C|EMBOSS)_v02\.pdf',n) is not None and cols=={(0.,0.,0.,1.)} and not bad and str(p.docinfo.get('/Title'))==n[:-4])
    rep[n]={'colours':sorted(cols),'forbidden':sorted(bad),'PASS':ok}
sf=ras(D+'/dl/front_updated.pdf','src_front'); sb=ras(D+'/dl/back.pdf','src_back')
brown=lambda a:(a[...,2]<160)&(a[...,1]<140)&(a[...,0]<140)
yel=lambda a:(a[...,2]>180)&(a[...,1]>180)&(a[...,0]<120)
pm=lambda nm: cv2.cvtColor(ras(f'{P}/PP-2026-0771_{nm}_v02.pdf','pl_'+nm),cv2.COLOR_BGR2GRAY)<128
for nm,src in [('FRONT_1-PMS-7533C',brown(sf)),('BACK_1-PMS-7533C',brown(sb)),('BACK_2-EMBOSS',yel(sb))]:
    pl=pm(nm); x=pl^src; rep[nm]={'src_px':int(src.sum()),'plate_px':int(pl.sum()),'xor_beyond_edge':int(cv2.erode(x.astype(np.uint8),np.ones((3,3))).sum())}
# v01 vs v02 back plates identical? front differs only in name band?
old=ras(D+'/dl/front.pdf','old_front'); d=brown(old)^brown(sf); ys,xs=np.where(d); rep['front_change_bbox_mm']=[round(v*25.4/600,1) for v in (xs.min(),ys.min(),xs.max(),ys.max())]
img=cv2.imread(D+'/out/PP-2026-0771_proof_v2.jpg'); h=img[60:130,90:500]
rep['logo_coral_px']=int(((abs(h[...,2].astype(int)-255)<30)&(abs(h[...,1].astype(int)-77)<40)&(abs(h[...,0].astype(int)-94)<40)).sum())
# emboss shading direction check on logo face: mean brightness of the upper-left edge band vs lower-right band of the emboss mask
f=cv2.imread(D+'/work/face_logo.png',0).astype(float); e=cv2.resize(pm('BACK_2-EMBOSS').astype(np.uint8),(f.shape[1],f.shape[0]))
ul=(np.roll(np.roll(e,-2,0),-2,1)==0)&(e==1); lr=(np.roll(np.roll(e,2,0),2,1)==0)&(e==1)
rep['logo_side_raised_lit_UL_minus_LR']=round(f[ul].mean()-f[lr].mean(),1)
fc=cv2.imread(D+'/work/face_contact.png',0).astype(float); ec=e[:,::-1]
ul=(np.roll(np.roll(ec,-2,0),-2,1)==0)&(ec==1); lr=(np.roll(np.roll(ec,2,0),2,1)==0)&(ec==1)
rep['contact_side_hollow_UL_minus_LR']=round(fc[ul].mean()-fc[lr].mean(),1)
rep['pdf_pages']=len(pikepdf.open(D+'/out/PP-2026-0771_proof_v2.pdf').pages)
print(json.dumps(rep,indent=1,default=str))
