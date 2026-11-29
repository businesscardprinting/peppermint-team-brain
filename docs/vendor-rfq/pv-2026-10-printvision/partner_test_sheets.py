from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import cairosvg, io, random

FD = 'fonts/instrument-sans/files/instrument-sans-latin-%d-normal.woff'
FR = 'fonts/fraunces/files/fraunces-latin-%d-%s.woff'
def sans(sz, w=400): return ImageFont.truetype(FD % w, sz)
def serif(sz, w=600, st='normal'): return ImageFont.truetype(FR % (w, st), sz)

INK = (24, 24, 27); GREY = (105, 105, 112); LINE = (214, 214, 219)
CORAL = (255, 77, 94); PAPER = (250, 249, 246)
W = 2400
CODE = 'PV-2026-10'

def logo_mask(px):
    png = cairosvg.svg2png(url='logo.svg', output_width=px)
    im = Image.open(io.BytesIO(png)).convert('RGBA')
    return im.split()[3]

LOGO_COL = Image.open(io.BytesIO(cairosvg.svg2png(url='logo.svg', output_width=120))).convert('RGBA')

def header(img, n, title, sub):
    d = ImageDraw.Draw(img)
    img.paste(LOGO_COL, (90, 70), LOGO_COL)
    d.text((230, 78), 'Peppermint', font=serif(64), fill=INK)
    d.text((232, 152), 'Very particular printing  ·  printpeppermint.com', font=sans(28), fill=GREY)
    d.text((W - 90, 80), f'{CODE}  ·  {n}', font=sans(40, 700), fill=INK, anchor='ra')
    d.text((W - 90, 134), 'Partner test specs for PrintVision', font=sans(28), fill=GREY, anchor='ra')
    d.line((90, 230, W - 90, 230), fill=LINE, width=3)
    d.text((90, 270), title, font=serif(76), fill=INK)
    d.text((90, 375), sub, font=sans(36), fill=GREY)
    return 460

def wrap(d, text, f, maxw):
    out, line = [], ''
    for w in text.split(' '):
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and line:
            out.append(line); line = w
        else:
            line = t
    if line: out.append(line)
    return out

def para(d, x, y, text, f, maxw, fill=INK, lh=1.38):
    for l in wrap(d, text, f, maxw):
        d.text((x, y), l, font=f, fill=fill); y += int(f.size * lh)
    return y

def marker(d, x, y, n, r=30, fill=CORAL):
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=(255, 255, 255))
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill)
    d.text((x, y + 1), str(n), font=sans(int(r * 1.15), 700), fill=(255, 255, 255), anchor='mm')

# ---------- surfaces & finishes ----------
def paper(w, h, base, tooth=0):
    im = Image.new('RGB', (w, h), base)
    if tooth:
        random.seed(w * h)
        n = Image.effect_noise((w, h), tooth).convert('L')
        n = n.filter(ImageFilter.GaussianBlur(0.8))
        tint = Image.new('RGB', (w, h), tuple(max(0, c - 18) for c in base))
        im = Image.composite(tint, im, n.point(lambda v: max(0, v - 128) * 2 // 3))
    return im

def gradient(w, h, stops):
    g = Image.new('RGB', (w, h))
    px = g.load()
    for x in range(w):
        t = x / max(1, w - 1)
        for i in range(len(stops) - 1):
            a, b = stops[i], stops[i + 1]
            if a[0] <= t <= b[0]:
                k = (t - a[0]) / max(1e-6, b[0] - a[0])
                c = tuple(int(a[1][j] + (b[1][j] - a[1][j]) * k) for j in range(3))
                break
        for y in range(h):
            px[x, y] = c
    return g

GOLD = [(0, (176, 132, 52)), (0.35, (242, 214, 140)), (0.55, (204, 160, 74)), (0.8, (250, 228, 160)), (1, (170, 124, 44))]
SILVER = [(0, (150, 152, 156)), (0.35, (226, 228, 232)), (0.6, (170, 172, 176)), (1, (215, 217, 221))]

def text_mask(size, xy, text, f, anchor='la'):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).text(xy, text, font=f, fill=255, anchor=anchor)
    return m

def logo_at(size, xy, px):
    m = Image.new('L', size, 0)
    lm = logo_mask(px)
    m.paste(lm, xy, lm)
    return m

def apply_ink(img, mask, col):
    img.paste(Image.new('RGB', img.size, col), (0, 0), mask)

def apply_foil(img, mask, stops=GOLD):
    g = gradient(img.size[0], img.size[1], stops)
    sh = mask.filter(ImageFilter.GaussianBlur(2))
    img.paste(Image.new('RGB', img.size, (0, 0, 0)), (2, 2), sh.point(lambda v: v // 4))
    img.paste(g, (0, 0), mask)

def apply_deboss(img, mask, depth=4):
    dark = ImageChops.offset(mask, -depth, -depth)
    light = ImageChops.offset(mask, depth, depth)
    img.paste(Image.new('RGB', img.size, (0, 0, 0)), (0, 0), ImageChops.subtract(dark, mask).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: v * 2 // 5))
    img.paste(Image.new('RGB', img.size, (255, 255, 255)), (0, 0), ImageChops.subtract(light, mask).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: v * 3 // 5))
    img.paste(Image.new('RGB', img.size, (0, 0, 0)), (0, 0), mask.point(lambda v: v // 14))

def apply_letterpress(img, mask, col):
    apply_deboss(img, mask, 2)
    apply_ink(img, mask.point(lambda v: v * 9 // 10), col)

def apply_raised_uv(img, mask):
    sh = mask.filter(ImageFilter.GaussianBlur(4)).point(lambda v: v // 3)
    img.paste(Image.new('RGB', img.size, (0, 0, 0)), (4, 5), sh)
    hl = ImageChops.offset(mask, 0, 4)
    hl = ImageChops.subtract(mask, hl).filter(ImageFilter.GaussianBlur(1))
    img.paste(Image.new('RGB', img.size, (255, 255, 255)), (0, 0), hl.point(lambda v: v * 4 // 5))
    img.paste(Image.new('RGB', img.size, (255, 255, 255)), (0, 0), mask.point(lambda v: v // 9))

def edge_frame(face, col, t=10):
    d = ImageDraw.Draw(face)
    w, h = face.size
    d.rectangle((0, 0, w - 1, h - 1), outline=col, width=t)

FW, FH = 1000, int(1000 * 51 / 89)

def contact_back(face, ink, f1=None, f2=None, method='ink', stops=GOLD):
    w, h = face.size
    f1 = f1 or serif(46); f2 = f2 or sans(28)
    lines = [('Firstname Lastname', f1), ('Title / Role', f2), ('name@company.com', f2), ('[phone removed]', f2), ('company.com', f2)]
    m = Image.new('L', face.size, 0); md = ImageDraw.Draw(m)
    y = int(h * 0.20)
    for i, (t, f) in enumerate(lines):
        md.text((int(w * 0.09), y), t, font=f, fill=255)
        y += int(f.size * (1.9 if i == 0 else 1.45))
    return m

# ---------- flats block ----------
def flats(img, y, front, back, fl='FRONT', bl='BACK', notes_front=(), notes_back=()):
    d = ImageDraw.Draw(img)
    fx, bx = 150, 1250
    d.text((fx, y), fl, font=sans(34, 700), fill=INK)
    d.text((bx, y), bl, font=sans(34, 700), fill=INK)
    fy = y + 70
    for x0, face in ((fx, front), (bx, back)):
        sh = Image.new('L', (FW + 60, FH + 60), 0)
        ImageDraw.Draw(sh).rectangle((30, 30, FW + 30, FH + 30), fill=110)
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.paste(Image.new('RGB', sh.size, (0, 0, 0)), (x0 - 22, fy - 18), sh)
        img.paste(face, (x0, fy))
        d.line((x0, fy + FH + 34, x0 + FW, fy + FH + 34), fill=GREY, width=2)
        d.text((x0 + FW // 2, fy + FH + 42), '89 mm (3.5 in)', font=sans(28), fill=GREY, anchor='ma')
        d.line((x0 - 34, fy, x0 - 34, fy + FH), fill=GREY, width=2)
        d.text((x0 - 44, fy + FH // 2), '51', font=sans(28), fill=GREY, anchor='rm')
    for (px, py, n) in notes_front: marker(d, fx + px, fy + py, n)
    for (px, py, n) in notes_back: marker(d, bx + px, fy + py, n)
    return fy + FH + 110

def legend(img, y, items):
    d = ImageDraw.Draw(img)
    for n, txt in items:
        marker(d, 120, y + 24, n, r=24)
        y = para(d, 170, y, txt, sans(32), W - 280) + 16
    return y + 10

def section(img, y, title):
    d = ImageDraw.Draw(img)
    d.line((90, y, W - 90, y), fill=LINE, width=3)
    d.text((90, y + 34), title, font=serif(50), fill=INK)
    return y + 120

def exploded(img, y, layers, extras_top=(), right_labels=()):
    """layers: list of (thickness_px, top_col, core_col, bot_col, label). extras_top: (kind, x0, x1)"""
    d = ImageDraw.Draw(img)
    X0, X1 = 180, 1300
    cur = y + 60
    rows = []
    for th, tc, cc, bc, lab in layers:
        d.rectangle((X0, cur, X1, cur + th), fill=cc, outline=(120, 120, 124), width=2)
        if tc: d.rectangle((X0 + 1, cur + 1, X1 - 1, cur + 9), fill=tc)
        if bc: d.rectangle((X0 + 1, cur + th - 9, X1 - 1, cur + th - 1), fill=bc)
        rows.append((cur + th // 2, lab))
        cur += th + 46
    bottom = cur - 46
    top = y + 60
    for kind, a, b, lab in extras_top:
        if kind == 'foil':
            d.rectangle((a, top - 12, b, top), fill=(214, 172, 86)); ly = top - 6
        elif kind == 'silverfoil':
            d.rectangle((a, bottom, b, bottom + 12), fill=(196, 198, 202)); ly = bottom + 6
        elif kind == 'uv':
            for cx in range(a + 40, b - 20, 90):
                d.chord((cx - 40, top - 40, cx + 40, top + 10), 180, 360, fill=(190, 214, 236), outline=(90, 130, 170), width=2)
            ly = top - 22
        elif kind == 'deboss_bottom':
            d.polygon([(a, bottom), (a + 20, bottom - 22), (b - 20, bottom - 22), (b, bottom)], fill=(225, 223, 218), outline=(120, 120, 124))
            ly = bottom - 10
        elif kind == 'lp_top':
            for cx in range(a, b, 70):
                d.polygon([(cx, top), (cx + 12, top + 16), (cx + 40, top + 16), (cx + 52, top)], fill=CORAL)
            ly = top + 8
        elif kind == 'lp_bottom':
            for cx in range(a, b, 70):
                d.polygon([(cx, bottom), (cx + 12, bottom - 16), (cx + 40, bottom - 16), (cx + 52, bottom)], fill=(40, 40, 44))
            ly = bottom - 8
        elif kind == 'edge':
            d.rectangle((X0 - 18, top, X0 - 2, bottom), fill=a); d.rectangle((X1 + 2, top, X1 + 18, bottom), fill=a)
            ly = None
        if lab and ly is not None:
            rows.append((ly, lab))
    LX = 1420
    rows.sort()
    last = -999
    for yy, lab in rows:
        ty = max(yy, last + 70)
        d.line((X1 + 30, yy, LX - 16, ty), fill=GREY, width=2)
        d.ellipse((LX - 22, ty - 6, LX - 10, ty + 6), fill=CORAL)
        para(d, LX, ty - 20, lab, sans(30, 500), W - LX - 90)
        last = ty + 30 * (len(wrap(d, lab, sans(30, 500), W - LX - 90)) - 1)
    return max(bottom, last) + 80

def two_col(img, y, left_title, left, right_title, right):
    d = ImageDraw.Draw(img)
    d.text((90, y), left_title, font=serif(46), fill=INK)
    d.text((1260, y), right_title, font=serif(46), fill=INK)
    ly = ry = y + 90
    for i, t in enumerate(left, 1):
        d.text((90, ly), f'{i}.', font=sans(32, 700), fill=CORAL)
        ly = para(d, 145, ly, t, sans(32), 1040) + 14
    for t in right:
        d.ellipse((1260, ry + 13, 1276, ry + 29), fill=CORAL)
        ry = para(d, 1300, ry, t, sans(32), W - 1300 - 90) + 14
    return max(ly, ry) + 30

def specs_table(img, y, rows):
    d = ImageDraw.Draw(img)
    for k, v in rows:
        d.text((90, y), k, font=sans(32, 600), fill=GREY)
        y2 = para(d, 560, y, v, sans(32), W - 560 - 90)
        d.line((90, y2 + 8, W - 90, y2 + 8), fill=(236, 236, 240), width=2)
        y = y2 + 26
    return y + 10

def finish(img, y, name):
    d = ImageDraw.Draw(img)
    y += 20
    d.text((90, y), 'Raster preview only, not print files. Contact lines are placeholders. Production files go to the shop we choose.', font=sans(26), fill=GREY)
    img = img.crop((0, 0, W, y + 80))
    img.save(name, optimize=True)
    return img

QUOTE = ['Price in USD at 250, 500 and 1,000 pcs (one design)', 'Setup, plates or dies listed separately', 'Production days after file approval', 'Paper and foil brand you would use, or your nearest substitute']

# ======================= T1 =======================
def T1():
    img = Image.new('RGB', (W, 4200), 'white')
    y = header(img, 'T1', 'T1  Soft-touch + raised spot UV', 'Our everyday card. 89 × 51 mm, single board, soft-touch laminate both sides.')
    base = (44, 52, 64)
    fr = paper(FW, FH, base)
    lm = logo_at((FW, FH), (int(FW / 2 - 110), int(FH * 0.18)), 220)
    apply_ink(fr, lm, (255, 120, 132))
    wm = text_mask((FW, FH), (FW // 2, int(FH * 0.72)), 'Peppermint', serif(78), 'mm')
    apply_ink(fr, wm, (246, 244, 240))
    apply_raised_uv(fr, lm)
    apply_raised_uv(fr, wm)
    bk = paper(FW, FH, (246, 244, 240))
    apply_ink(bk, contact_back(bk, INK), (44, 52, 64))
    bl = logo_at((FW, FH), (int(FW * 0.80), int(FH * 0.62)), 120)
    apply_ink(bk, bl, (255, 120, 132))
    y = flats(img, y, fr, bk, 'FRONT  (CMYK + raised UV)', 'BACK  (CMYK, no UV)',
              notes_front=[(int(FW * 0.5) + 150, int(FH * 0.18) + 30, 1), (int(FW * 0.5) + 300, int(FH * 0.60), 2)],
              notes_back=[(int(FW * 0.75), int(FH * 0.30), 3)])
    y = legend(img, y, [
        (1, 'Mark (~25 mm): CMYK coral C0 M75 Y50 K0, then raised spot UV ~50 microns on top, exactly registered.'),
        (2, 'Wordmark: CMYK cream on a dark CMYK flood (C75 M60 Y45 K45), raised spot UV on top.'),
        (3, 'Back: CMYK text on a light background. No UV on the back.'),
    ])
    y = section(img, y, 'How it is built (side view)')
    y = exploded(img, y, [(90, (44, 52, 64), (250, 250, 248), (246, 244, 240), 'Board ~16pt / 350–400 gsm C2S, printed 4/4 CMYK, soft-touch (velvet) laminate both sides = ~20pt finished')],
                 extras_top=[('uv', 300, 900, 'Raised spot UV ~50 microns on the front mark + wordmark only')])
    y = section(img, y, 'Spec')
    y = specs_table(img, y, [
        ('Size', '89 × 51 mm (3.5 × 2 in), square corners'),
        ('Stock', 'C2S board ~350–400 gsm + soft-touch laminate both sides (~20pt / 0.5 mm finished)'),
        ('Print', '4/4 CMYK'),
        ('Finish', 'Raised (3D) spot UV ~50 microns, front only, 2 areas'),
        ('Packing', 'Shrink-wrapped stacks, each job in its own box, labelled with our job number only'),
    ])
    y = two_col(img, y, 'Process order', ['Print CMYK both sides', 'Soft-touch laminate both sides', 'Raised spot UV (front)', 'Cut to 89 × 51 mm'], 'Please quote', QUOTE)
    return finish(img, y, 'PV-T1_soft-touch_raised-UV.png')

# ======================= T2 =======================
def T2():
    img = Image.new('RGB', (W, 4200), 'white')
    y = header(img, 'T2', 'T2  Thick cotton + gold hot foil + blind deboss', '89 × 51 mm, 100% cotton ~600 gsm (32pt), no ink on the front.')
    cot = (247, 244, 236)
    fr = paper(FW, FH, cot, tooth=28)
    lm = logo_at((FW, FH), (int(FW / 2 - 100), int(FH * 0.16)), 200)
    wm = text_mask((FW, FH), (FW // 2, int(FH * 0.72)), 'Peppermint', serif(74), 'mm')
    apply_foil(fr, lm); apply_foil(fr, wm)
    bk = paper(FW, FH, cot, tooth=28)
    apply_ink(bk, contact_back(bk, INK), (40, 40, 44))
    bl = logo_at((FW, FH), (int(FW * 0.70), int(FH * 0.40)), 220)
    apply_deboss(bk, bl, 4)
    y = flats(img, y, fr, bk, 'FRONT  (gold hot foil only)', 'BACK  (1 colour black + blind deboss)',
              notes_front=[(int(FW * 0.5) + 140, int(FH * 0.16) + 30, 1)],
              notes_back=[(int(FW * 0.28), int(FH * 0.14), 2), (int(FW * 0.81), int(FH * 0.30), 3)])
    y = legend(img, y, [
        (1, 'Gold hot foil, mark ~22 mm + wordmark, min. line 0.6 mm. Shiny gold (we usually use Chenhui gold; tell us yours).'),
        (2, 'Contact text: 1 colour, black, offset or letterpress (your choice, tell us which).'),
        (3, 'Blind deboss (no ink, no foil) ~25 mm, on the back only, away from the foil on the front so it does not push through.'),
    ])
    y = section(img, y, 'How it is built (side view)')
    y = exploded(img, y, [(110, None, cot, None, '100% cotton paper ~600 gsm / 32pt, bright white or natural white, single sheet')],
                 extras_top=[('foil', 380, 900, 'Gold hot foil, front'), ('deboss_bottom', 820, 1120, 'Blind deboss pressed in from the back')])
    y = section(img, y, 'Spec')
    y = specs_table(img, y, [
        ('Size', '89 × 51 mm (3.5 × 2 in), square corners'),
        ('Stock', '100% cotton ~600 gsm (32pt). Crane Lettra, Gmund Cotton or your own cotton: tell us what you can buy'),
        ('Front', 'Gold hot foil only (no ink)'),
        ('Back', '1 colour black text + blind deboss'),
        ('Packing', 'Each job boxed separately, our job number on the box, no shop branding'),
    ])
    y = two_col(img, y, 'Process order', ['Print black text on the back', 'Hot foil the front', 'Blind deboss the back', 'Cut to 89 × 51 mm'], 'Please quote', QUOTE)
    return finish(img, y, 'PV-T2_cotton_foil_deboss.png')

# ======================= T3 =======================
def T3():
    img = Image.new('RGB', (W, 4200), 'white')
    y = header(img, 'T3', 'T3  Letterpress 1/1 on thick cotton + painted edges', '89 × 51 mm, two 600 gsm cotton sheets glued together (~48pt / 1.2 mm).')
    cot = (248, 246, 240); lp = (240, 84, 96)
    fr = paper(FW, FH, cot, tooth=30)
    lm = logo_at((FW, FH), (int(FW / 2 - 100), int(FH * 0.16)), 200)
    wm = text_mask((FW, FH), (FW // 2, int(FH * 0.72)), 'Peppermint', serif(74), 'mm')
    apply_letterpress(fr, lm, lp); apply_letterpress(fr, wm, lp)
    edge_frame(fr, lp, 9)
    bk = paper(FW, FH, cot, tooth=30)
    apply_letterpress(bk, contact_back(bk, INK), (38, 38, 42))
    edge_frame(bk, lp, 9)
    y = flats(img, y, fr, bk, 'FRONT  (letterpress PMS 1787 U)', 'BACK  (letterpress Black U)',
              notes_front=[(int(FW * 0.5) + 140, int(FH * 0.16) + 30, 1), (FW - 20, FH // 2, 3)],
              notes_back=[(int(FW * 0.62), int(FH * 0.22), 2)])
    y = legend(img, y, [
        (1, 'Front: letterpress 1 Pantone (PMS 1787 U coral), line art + type, no big solid areas. A clear, even impression you can feel.'),
        (2, 'Back: letterpress 1 Pantone (Black U), text only, ~8 pt smallest.'),
        (3, 'All 4 edges painted PMS 1787 U, on the finished duplex card (both sheets the same white cotton, so the paint looks even).'),
    ])
    y = section(img, y, 'How it is built (side view)')
    y = exploded(img, y, [(90, None, cot, None, 'Top sheet: 100% cotton ~600 gsm, letterpress front'),
                          (90, None, cot, None, 'Bottom sheet: 100% cotton ~600 gsm, letterpress back. Glued to the top sheet after printing')],
                 extras_top=[('lp_top', 360, 900, 'Letterpress impression, PMS 1787 U'), ('lp_bottom', 400, 1000, 'Letterpress impression, Black U'), ('edge', lp, 0, None)])
    y = section(img, y, 'Spec')
    y = specs_table(img, y, [
        ('Size', '89 × 51 mm (3.5 × 2 in), square corners'),
        ('Stock', '2 × 100% cotton ~600 gsm white, duplexed, ~1,200 gsm / 48pt total'),
        ('Print', 'Letterpress 1/1: PMS 1787 U front, Black U back (photopolymer or metal plates)'),
        ('Edges', 'Painted PMS 1787 U, all 4 sides'),
        ('Packing', 'Each job boxed separately, our job number on the box, no shop branding'),
    ])
    y = two_col(img, y, 'Process order', ['Letterpress each sheet on its own (front sheet, back sheet)', 'Glue the two sheets (back to back)', 'Cut to 89 × 51 mm', 'Paint all 4 edges'], 'Please quote',
                QUOTE[:3] + ['Also the price at 32pt (single 600 gsm sheet), so we see the step'])
    return finish(img, y, 'PV-T3_letterpress_cotton_painted-edges.png')

# ======================= T4 =======================
def T4():
    img = Image.new('RGB', (W, 4200), 'white')
    y = header(img, 'T4', 'T4  Black triplex + foil both sides + foil edges', '89 × 51 mm, three black boards glued together (~1,000–1,200 gsm).')
    blk = (26, 26, 28)
    fr = paper(FW, FH, blk, tooth=12)
    lm = logo_at((FW, FH), (int(FW / 2 - 100), int(FH * 0.16)), 200)
    wm = text_mask((FW, FH), (FW // 2, int(FH * 0.72)), 'Peppermint', serif(74), 'mm')
    apply_foil(fr, lm); apply_foil(fr, wm)
    fr2 = Image.new('RGB', fr.size); fr2.paste(fr)
    edge_frame(fr, (214, 172, 86), 9)
    bk = paper(FW, FH, blk, tooth=12)
    apply_foil(bk, contact_back(bk, INK), SILVER)
    edge_frame(bk, (214, 172, 86), 9)
    y = flats(img, y, fr, bk, 'FRONT  (gold hot foil)', 'BACK  (matte silver hot foil)',
              notes_front=[(int(FW * 0.5) + 140, int(FH * 0.16) + 30, 1), (FW - 20, FH // 2, 3)],
              notes_back=[(int(FW * 0.62), int(FH * 0.22), 2)])
    y = legend(img, y, [
        (1, 'Front: shiny gold hot foil, mark + wordmark, min. line 0.6 mm. No ink.'),
        (2, 'Back: matte (satin) silver hot foil, text ~8 pt smallest. No ink.'),
        (3, 'Edges: gold foil on all 4 edges of the finished triplex (black stock is never painted, only foiled).'),
    ])
    y = section(img, y, 'How it is built (side view)')
    blkc = (40, 40, 44)
    y = exploded(img, y, [(70, None, blkc, None, 'Top: black board ~350–400 gsm, black all the way through (not printed black)'),
                          (70, None, blkc, None, 'Middle: same black board'),
                          (70, None, blkc, None, 'Bottom: same black board')],
                 extras_top=[('foil', 380, 900, 'Gold hot foil, front'), ('silverfoil', 420, 1000, 'Matte silver hot foil, back'), ('edge', (214, 172, 86), 0, None)])
    y = section(img, y, 'Spec')
    y = specs_table(img, y, [
        ('Size', '89 × 51 mm (3.5 × 2 in), square corners'),
        ('Stock', '3 × black-through board ~350–400 gsm, glued, ~1,000–1,200 gsm total'),
        ('Front', 'Gold hot foil'),
        ('Back', 'Matte silver hot foil'),
        ('Edges', 'Gold edge foil, all 4 sides'),
        ('Packing', 'Each job boxed separately, our job number on the box, no shop branding'),
    ])
    y = two_col(img, y, 'Process order', ['Foil the top board (gold) and the bottom board (silver), each on its own', 'Glue the 3 boards', 'Cut to 89 × 51 mm', 'Edge foil all 4 sides'], 'Please quote', QUOTE)
    return finish(img, y, 'PV-T4_black-triplex_foil_foil-edges.png')

# ======================= T5 =======================
def T5():
    img = Image.new('RGB', (W, 4200), 'white')
    y = header(img, 'T5', 'T5  Stationery set: letterhead + #10 envelopes', 'Smooth uncoated natural white paper, offset 2 Pantones.')
    d = ImageDraw.Draw(img)
    stock = (249, 247, 241)
    LW = 760; LH = int(LW * 11 / 8.5)
    lh = paper(LW, LH, stock, tooth=6)
    lm = logo_at((LW, LH), (60, 60), 90)
    apply_ink(lh, lm, CORAL)
    apply_ink(lh, text_mask((LW, LH), (170, 78), 'Peppermint', serif(48)), INK)
    ld = ImageDraw.Draw(lh)
    for i in range(14):
        ld.line((60, 260 + i * 34, LW - 60 - (i % 4) * 40, 260 + i * 34), fill=(222, 222, 226), width=6)
    apply_ink(lh, text_mask((LW, LH), (LW // 2, LH - 70), 'Street address  ·  City  ·  company.com  ·  [phone removed]', sans(19), 'mm'), CORAL)
    EW = 1300; EH = int(EW * 4.125 / 9.5)
    ev = paper(EW, EH, stock, tooth=6)
    apply_ink(ev, logo_at((EW, EH), (50, 46), 70), CORAL)
    apply_ink(ev, text_mask((EW, EH), (140, 52), 'Peppermint', serif(40)), INK)
    apply_ink(ev, text_mask((EW, EH), (140, 104), 'Street address, City, ZIP', sans(22)), INK)
    ImageDraw.Draw(ev).rectangle((EW - 170, 40, EW - 50, 170), outline=(200, 200, 204), width=3)
    x0, y0 = 150, y + 70
    d.text((x0, y), 'LETTERHEAD  US Letter 8.5 × 11 in', font=sans(32, 700), fill=INK)
    d.text((1000, y), 'ENVELOPE  #10, 4.125 × 9.5 in', font=sans(32, 700), fill=INK)
    for (px, py, face) in ((x0, y0, lh), (1000, y0, ev)):
        sh = Image.new('L', (face.size[0] + 60, face.size[1] + 60), 0)
        ImageDraw.Draw(sh).rectangle((30, 30, face.size[0] + 30, face.size[1] + 30), fill=100)
        img.paste(Image.new('RGB', sh.size, (0, 0, 0)), (px - 22, py - 18), sh.filter(ImageFilter.GaussianBlur(14)))
        img.paste(face, (px, py))
    marker(d, x0 + 40, y0 + 60, 1); marker(d, x0 + LW - 60, y0 + LH - 70, 2); marker(d, 1000 + 40, y0 + 50, 3)
    y = max(y0 + LH, y0 + EH) + 90
    y = legend(img, y, [
        (1, 'Mark in PMS 1787 U (coral), name in Black U. Offset.'),
        (2, 'Footer line in PMS 1787 U. Back of the letterhead blank.'),
        (3, 'Envelope: return address top-left, 2 Pantones like the letterhead, flap blank. Printed flat then converted, or printed on ready-made envelopes: your choice.'),
    ])
    y = section(img, y, 'Spec')
    y = specs_table(img, y, [
        ('Letterhead', 'US Letter 8.5 × 11 in, ~120 gsm smooth uncoated natural white (Mohawk Superfine type), offset 2/0 (PMS 1787 U + Black U)'),
        ('Envelope', '#10 (4.125 × 9.5 in), ~120 gsm same paper, offset 2/0, regular gummed flap, no window'),
        ('Packing', 'Letterhead in reams of 250, envelopes in boxes of 250; our job number on each box'),
    ])
    y = two_col(img, y, 'Process order', ['Print letterhead sheets 2 colours', 'Print envelope sheets (or ready-made envelopes)', 'Convert / fold / glue envelopes', 'Trim, count, pack'], 'Please quote',
                ['Price in USD for 250, 500 and 1,000 of each (letterhead and envelope separately)', 'Setup / plates listed separately', 'Production days after file approval', 'Paper brand you would use'])
    return finish(img, y, 'PV-T5_stationery_letterhead_envelopes.png')

if __name__ == '__main__':
    out = [T1(), T2(), T3(), T4(), T5()]
    print([o.size for o in out])
