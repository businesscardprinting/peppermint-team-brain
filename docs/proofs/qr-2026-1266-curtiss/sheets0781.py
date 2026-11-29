#!/usr/bin/env python3
"""PP-2026-0781 · flats, customer proof v1 (JPG+PDF), Alignment Sheet, patina reference, internal Production Key."""
import sys, os, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/andre'); sys.path.insert(0, '/home/claude/andre/src')
from build0781 import *
from pp_brand import paste_logo, FOOTER

OUT = f'{R}/out'; os.makedirs(OUT, exist_ok=True)
SC = 10.0   # px/pt for flats
GOLD104 = dict(base=(205, 160, 72), hi=(246, 214, 140), lo=(120, 86, 34))
IVORY = (226, 221, 207)

def black_stock(H, W, seed=1):
    r = np.random.default_rng(seed); base = np.ones((H, W, 3), np.float32) * np.array([23, 22, 22]) / 255
    n = sum(cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), s) * a for s, a in ((1.1, .012), (4, .010), (20, .006)))
    return np.clip(base + n[..., None], 0, 1)

def crackle(H, W, cell_px, seed=11, depth=0.85):
    """Fine weathered crackle: Voronoi cell edges (cracks) + low-frequency mottling. Returns height map 0..1 (cracks low)."""
    r = np.random.default_rng(seed)
    n = int(H * W / (cell_px ** 2)) + 1
    pts = np.c_[r.uniform(0, W, n), r.uniform(0, H, n)].astype(np.float32)
    sub = cv2.Subdiv2D((0, 0, W, H))
    for p in pts: sub.insert((float(p[0]), float(p[1])))
    facets, _ = sub.getVoronoiFacetList([])
    edges = np.zeros((H, W), np.uint8)
    for f in facets:
        f = f.astype(np.int32)
        # jitter for organic cracks
        cv2.polylines(edges, [f], True, 255, 1, cv2.LINE_AA)
    warp = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), cell_px * 0.6) * cell_px * 0.35
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    edges = cv2.remap(edges, gx + warp, gy + np.roll(warp, 7, 0), cv2.INTER_LINEAR)
    e = edges.astype(np.float32) / 255
    mott = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), cell_px * 1.5)
    mott = (mott - mott.min()) / (np.ptp(mott) + 1e-6)
    return np.clip(0.75 + 0.25 * mott - depth * e, 0, 1)

def gold_tex(H, W, seed=3, patina=True):
    r = np.random.default_rng(seed); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sheen = 0.5 + 0.42 * np.sin(xx * 0.0014 + yy * 0.0036 + 0.6) * np.cos(xx * 0.0006 - yy * 0.0010)
    t = sheen + cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.9) * 0.04
    if patina:
        h = crackle(H, W, cell_px=0.75 * MM * SC, depth=0.38)
        gy, gx = np.gradient(cv2.GaussianBlur(h, (0, 0), 1.0))
        relief = -(gx + gy) * 4.0                    # light from top-left
        t = 0.70 * t + 0.30 * h + relief             # patina breaks the mirror into low-shine facets
    t = np.clip(t, 0, 1)[..., None]
    base, hi, lo = (np.array(GOLD104[k], np.float32) / 255 for k in ('base', 'hi', 'lo'))
    return np.where(t > 0.5, base + (hi - base) * (t - 0.5) * 2, lo + (base - lo) * t * 2)

def crop(a, sc=SC): c = int(round(BL * sc)); return a[c:a.shape[0] - c, c:a.shape[1] - c]

def front_flat(sc=SC):
    cut = mask(PLATES['FRONT_6-CUT_TopPly-window']['d'].replace('stroke', ''), sc)   # fill of the window
    cut = mask(mono_path.d(), sc)
    wm = mask(PLATES['FRONT_3-HF-104-PATINA_TopPly']['d'], sc, 'evenodd')
    H, W = cut.shape; paper = black_stock(H, W); gold = gold_tex(H, W)
    s = int(0.45 * MM * sc)                                  # one ply (~0.4 mm) deep: shadow band only along top/left walls
    sh = cv2.GaussianBlur(np.clip(cut - np.roll(np.roll(cut, s, 0), s, 1), 0, 1), (0, 0), 0.2 * MM * sc)
    rec = gold * (1 - 0.70 * sh[..., None])
    wall = cv2.GaussianBlur(np.clip(cut - np.roll(np.roll(cut, -2, 0), -2, 1), 0, 1), (0, 0), 1.0)
    rec = np.clip(rec + 0.08 * wall[..., None], 0, 1)
    img = paper * (1 - cut[..., None]) + rec * cut[..., None]
    edge = cv2.GaussianBlur(np.clip(cv2.dilate(cut, np.ones((3, 3))) - cut, 0, 1), (0, 0), 1.2)
    img = img * (1 - 0.35 * edge[..., None])
    wsh = np.clip(wm - np.roll(np.roll(wm, 3, 0), 3, 1), 0, 1)
    wf = gold_tex(H, W, seed=9) * (1 - 0.45 * cv2.GaussianBlur(wsh, (0, 0), 1.2)[..., None])
    img = img * (1 - wm[..., None]) + wf * wm[..., None]
    rim = cv2.GaussianBlur(np.clip(cv2.dilate(wm, np.ones((5, 5))) - wm, 0, 1), (0, 0), 1.4)
    img = img * (1 - 0.3 * rim[..., None])
    return Image.fromarray((np.clip(crop(img, sc), 0, 1) * 255).astype(np.uint8))

def back_flat(sc=SC):
    g = mask(PLATES['BACK_3-HF-104_Gold']['d'], sc); iv = mask(PLATES['BACK_3-HF-P92_Ivory']['d'], sc)
    H, W = g.shape; img = black_stock(H, W, 2)
    img = img * (1 - g[..., None]) + gold_tex(H, W, 5, patina=False) * g[..., None]
    ivc = np.ones((H, W, 3), np.float32) * np.array(IVORY) / 255
    ivc = ivc * (1 - 0.03 * cv2.GaussianBlur(np.random.default_rng(4).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8))[..., None]
    ivm = cv2.GaussianBlur(iv, (0, 0), 0.45)
    img = img * (1 - ivm[..., None]) + ivc * ivm[..., None]
    return Image.fromarray((np.clip(crop(img, sc), 0, 1) * 255).astype(np.uint8))

# ------------------------------------------------------------------ sheet helpers
FB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; FR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
if not os.path.exists(FR): FR = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
fnt = lambda p, s: ImageFont.truetype(p, s)
INK = (34, 31, 30); MUTE = (112, 106, 100); BG = (247, 245, 241); LINE = (222, 216, 208); CORAL = (255, 77, 94)

def frame(W, H, title, sub, foot_right):
    s = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(s)
    paste_logo(s, (100, 70), 52)
    d.text((W - 100, 62), title, font=fnt(FB, 40), fill=INK, anchor='ra')
    d.text((W - 100, 120), sub, font=fnt(FR, 24), fill=MUTE, anchor='ra')
    d.line((100, 182, W - 100, 182), fill=LINE, width=2); d.line((100, H - 118, W - 100, H - 118), fill=LINE, width=2)
    paste_logo(s, (100, H - 92), 28, 'mark'); d.text((146, H - 78), FOOTER, font=fnt(FR, 22), fill=MUTE, anchor='lm')
    d.text((W - 100, H - 78), foot_right, font=fnt(FR, 22), fill=MUTE, anchor='rm')
    return s, d

def shadowed(sheet, im, xy, blur=22, alpha=110):
    x, y = xy; sh = Image.new('RGBA', (im.width + 120, im.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((60, 76, 60 + im.width, 76 + im.height), fill=(20, 16, 12, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); sheet.paste(sh, (x - 60, y - 60), sh); sheet.paste(im, (x, y))

def rows(d, x, y, items, kw=210, size=23, wrap=None):
    for k, v in items:
        d.text((x, y), k.upper(), font=fnt(FB, 18), fill=MUTE)
        lines = v.split('\n')
        for i, ln in enumerate(lines): d.text((x + kw, y - 3 + i * (size + 9)), ln, font=fnt(FR, size), fill=INK)
        y += len(lines) * (size + 9) + 16
    return y

def proof_page(ff, bf):
    W, H = 2600, 2200
    s, d = frame(W, H, f'PROOF v1  ·  {ID}', 'Curtiss Construction  ·  5,000 cards  ·  3.5 × 2 in  ·  48pt black triplex',
                 'Flat 2D proof at actual layout. Foil colour and texture are a simulation; real foil moves with the light.')
    cw = 1150; ch = int(cw * ff.height / ff.width)
    d.text((100, 232), 'FRONT', font=fnt(FB, 30), fill=INK); d.text((100 + cw, 238), 'CC cut through the top layer over warm gold', font=fnt(FR, 22), fill=MUTE, anchor='ra')
    shadowed(s, ff.resize((cw, ch), Image.LANCZOS), (100, 290))
    x2 = 100 + cw + 100
    d.text((x2, 232), 'BACK', font=fnt(FB, 30), fill=INK); d.text((x2 + cw, 238), 'gold + ivory white, laid out from your mockup', font=fnt(FR, 22), fill=MUTE, anchor='ra')
    shadowed(s, bf.resize((cw, ch), Image.LANCZOS), (x2, 290))
    y = 290 + ch + 70
    d.text((100, y), 'WHAT GETS MADE', font=fnt(FB, 26), fill=INK); y += 52
    y = rows(d, 100, y, [
        ('Stock', '48pt triple-thick: three through-dyed black uncoated sheets, laminated. Black edges, square corners.'),
        ('Front · CC', 'Your CC monogram cut through the top sheet only, so the warm gold layer underneath shows through.'),
        ('Front · gold', 'Warm gold foil 104, stamped with an aged, crackled patina texture pressed into the gold.'),
        ('Front · name', 'Curtiss Construction in the same warm gold 104 with the same patina, debossed into the face in one strike.'),
        ('Back · gold', 'Andre Curtiss, OWNER with its rules, the diamond rule and OREGON • LICENSED • BONDED • INSURED in warm gold 104.'),
        ('Back · ivory', 'CCB #251823 · [phone removed] · curtissconstruction.com · info@curtissconstruction.com in ivory white foil (P92).'),
        ('Logo', 'Your monogram as drawn. The black strip between the two C\'s is about 2 mm so the cut layer holds up for years.'),
    ], kw=230)
    y += 20
    d.text((100, y), 'TEXT CHECK (please read every line)', font=fnt(FB, 26), fill=INK); y += 52
    for t in ['Curtiss Construction', 'ANDRE CURTISS', 'OWNER', 'CCB #251823', '[phone removed]', 'curtissconstruction.com',
              'info@curtissconstruction.com', 'OREGON • LICENSED • BONDED • INSURED']:
        d.rectangle((130, y + 4, 152, y + 26), outline=MUTE, width=2); d.text((180, y), t, font=fnt(FR, 24), fill=INK); y += 40
    bx = x2; by = y - 8 * 40 - 52
    d.rounded_rectangle((bx, by, bx + cw, by + 330), 18, fill=(255, 255, 255), outline=LINE, width=2)
    d.text((bx + 40, by + 36), 'TO APPROVE', font=fnt(FB, 22), fill=MUTE)
    for i, ln in enumerate(['Click Approve Proof on your order page, or reply "approved".',
                            'Changes? Reply with them and we\'ll send v2.',
                            'Nothing goes to print until you approve',
                            'this proof and the one-page plan that comes with it.']):
        d.text((bx + 40, by + 86 + i * 46), ln, font=fnt(FR, 26), fill=INK)
    return s

def alignment_page(ff, bf, sim):
    W, H = 2600, 2300
    s, d = frame(W, H, f'ALIGNMENT SHEET  ·  {ID}', 'One page so we agree on the card before anything is made',
                 'Approve the proof and this plan together.')
    y = 230
    d.text((100, y), '1  ·  WHAT YOU\'RE GETTING', font=fnt(FB, 26), fill=INK); y += 50
    y = rows(d, 100, y, [('Order', '5,000 business cards · 3.5 × 2 in · 48pt black triplex · paid $3,221.25 (taxes, ground shipping, dies, proofs included)'),
                         ('Timing', 'About 4 weeks from proof approval to delivery. An estimate, not a promise; we\'ll keep you posted.')], kw=170)
    y += 14
    d.text((100, y), '2  ·  HOW WE\'LL MAKE IT', font=fnt(FB, 26), fill=INK); y += 50
    y = rows(d, 100, y, [('1', 'Middle sheet: a solid block of warm gold foil 104 is stamped where the CC sits, with the crackled patina pressed into it.'),
                         ('2', 'Top sheet: Curtiss Construction is foil-stamped in gold 104 and debossed with the patina, all in one strike.'),
                         ('3', 'Top sheet: the CC is cut out of the top sheet only (the two letter shapes drop away).'),
                         ('4', 'Back sheet: one pass in gold 104, then one pass in ivory white P92, both flat.'),
                         ('5', 'The three sheets are laminated into one 48pt card and cut to size. Black edges, square corners.')], kw=60)
    y += 14
    # 3 proof + 4 simulation side by side
    d.text((100, y), '3  ·  YOUR PROOF', font=fnt(FB, 26), fill=INK); d.text((1340, y), '4  ·  THE SIMULATION', font=fnt(FB, 26), fill=INK); y += 52
    tw = 560; th = int(tw * ff.height / ff.width)
    shadowed(s, ff.resize((tw, th), Image.LANCZOS), (100, y), blur=14, alpha=90)
    shadowed(s, bf.resize((tw, th), Image.LANCZOS), (100 + tw + 40, y), blur=14, alpha=90)
    sw = 1160; sim_c = sim.crop((230, 250, 1720, 1060)); shh = int(sw * sim_c.height / sim_c.width)
    s.paste(sim_c.resize((sw, shh), Image.LANCZOS), (1340, y))
    d.text((1340, y + shh + 12), 'AI production simulation (6 Oct): shows the cut and its one-layer depth. The patina, sizes and back are as on your proof.', font=fnt(FR, 20), fill=MUTE)
    # foils
    fy = y + th + 60
    d.text((100, fy), 'YOUR FOILS', font=fnt(FB, 22), fill=MUTE)
    for i, (c, lab) in enumerate([('104', 'Warm Gold 104 · front + back gold'), ('p92', 'P92 · reads ivory white on black')]):
        im = Image.open(f'{R}/chips/{c}.jpg').resize((300, 300), Image.LANCZOS); x = 100 + i * 600
        s.paste(im, (x, fy + 40)); d.text((x, fy + 356), lab, font=fnt(FR, 21), fill=INK)
    y = max(fy + 420, y + shh + 60)
    d.text((100, y), '5  ·  WHERE THE REAL CARD WILL READ DIFFERENTLY', font=fnt(FB, 26), fill=INK); y += 50
    y = rows(d, 100, y, [('Patina', 'The crackle is pressed into the gold, so you see it as the light moves across it, as fine relief, not as dark painted cracks.'),
                         ('Pattern', 'It comes from one engraved die, so every card carries the same pattern in the same place.'),
                         ('Gold 104', 'A bright warm gold. The patina breaks up the mirror so it reads richer and lower-shine than the flat chip.'),
                         ('Ivory', 'P92 is a solid, non-metallic foil. On black it reads soft ivory white, a touch warmer than bright paper white.'),
                         ('Cut edges', 'The walls of the cut CC are the black core of the sheet; a laser can leave them a hair darker or slightly smoky.'),
                         ('Fine points', 'The sharpest spike tips and hairline serifs round off a little in foil and deboss. Normal, and it reads crisp.')], kw=200, size=22)
    return s

def patina_ref():
    h = crackle(1600, 2400, cell_px=0.9 * 600 / 25.4)           # 600 dpi, ~0.9 mm cells
    return Image.fromarray((h * 255).astype(np.uint8))

def key_page(st):
    W, H = 2600, 1900
    s, d = frame(W, H, f'PRODUCTION KEY  ·  {ID}  ·  plates {V}', 'INTERNAL / vendor packet only (never to the customer)',
                 'Plates: K100 vector, no images, no live fonts, 1/16 in bleed, TrimBox set.')
    y = 230
    for n, p in PLATES.items():
        r = st[n]; m = r['margins_mm']
        d.text((100, y), f'{ID}_{n}_{V}.pdf / .svg', font=fnt(FB, 22), fill=INK)
        d.text((100, y + 30), p['label'], font=fnt(FR, 20), fill=MUTE)
        ln = f'trim margin min {min(m.values()):.1f} mm  ·  images {r["pdf"]["images"]}  ·  fonts {r["pdf"]["fonts"]}'
        if 'stroke_mm_p5_p50' in r: ln += f'  ·  stroke p5 {r["stroke_mm_p5_p50"][0]:.2f} / median {r["stroke_mm_p5_p50"][1]:.2f} mm'
        d.text((100, y + 60), ln, font=fnt(FR, 19), fill=INK); y += 112
    L = st['layout_mm']
    for t in [f'Front lockup: monogram {L["monogram_h"]} mm tall × {L["monogram_w"]} mm, wordmark {L["wordmark_w"]} × {L["wordmark_h"]} mm, gap {L["gap"]} mm (sized to the customer mockup).',
              'PATINA: both gold dies on the front (middle-ply block + face-ply wordmark combo die) carry an engraved fine crackle/aged texture, ~0.8-1.0 mm cells, low relief. See PATINA-REF png. No hammer marks.',
              'Order: stamp middle ply (104 + patina) and face ply (104 + deboss + patina, one strike) BEFORE lamination; then window-cut the face ply; laminate; trim.',
              'Window cut: face ply only. Laser or steel die, vendor\'s call. Centre column 1.97 mm. Middle-ply block = cut + 1.2 mm spread for ±0.5 mm lamination drift.',
              f'Back: two flat foil hits, 104 then P92. Min gap gold↔ivory {st["back_gold_to_ivory_min_gap_mm"]} mm.',
              'PAY-ATTENTION: back rules 0.30 mm (customer mockup hairlines) and Cinzel serif tips < 0.15 mm. Below the 0.6 mm design target; thin foil rules ~0.3 mm print fine. Vendor may fatten to 0.35 mm if needed.',
              'Text: exactly as the customer wrote it; phone [phone removed] (his 7 Oct change). Back layout = his mockup (image2), fonts Cinzel + EB Garamond outlined.',
              'Laminate: confirm the window gold survives lamination pressure (recess ~0.4 mm protects it); report if the patina flattens.']:
        d.text((100, y), '•  ' + t, font=fnt(FR, 21), fill=INK); y += 44
    return s

if __name__ == '__main__':
    st = json.load(open(f'{R}/plates/{ID}_pressman_checks_{V}.json'))
    ff = front_flat(); bf = back_flat()
    ff.save(f'{OUT}/{ID}_front_flat_{V}.png'); bf.save(f'{OUT}/{ID}_back_flat_{V}.png')
    sim = Image.open(f'{R}/in/sim_v02_clean.jpg').convert('RGB')
    p1 = proof_page(ff, bf); p2 = alignment_page(ff, bf, sim)
    p1.save(f'{OUT}/{ID}_proof_{V}_p1.jpg', quality=92); p2.save(f'{OUT}/{ID}_alignment-sheet_{V}.jpg', quality=92)
    p1.save(f'{OUT}/{ID}_proof_{V}_customer.pdf', save_all=True, append_images=[p2], resolution=200)
    patina_ref().save(f'{R}/plates/{ID}_PATINA-REF_600dpi_{V}.png')
    key_page(st).save(f'{R}/plates/{ID}_production-key_{V}.jpg', quality=92)
    print('ok')
