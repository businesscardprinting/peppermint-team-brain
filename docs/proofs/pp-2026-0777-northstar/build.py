# PP-2026-0777 Noa @ NDC Studios (client Northstar NV) · 35 stainless NFC cards with QR pocket · proof v1 + files v01
# Orders Autopilot run 98 · 2026-10-07. Logos = the customer's vector SVGs (her zips, as extracted for the Oct 5 tech sheet),
# placed where her mockups put them (positions measured from the to-scale tech sheet, 0.16 mm/px; Horizon snapped to centre).
import re, io, os, csv, subprocess, numpy as np, cv2, segno
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Group, Shape
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen import canvas as rlc
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, 'out'); T = os.path.join(D, 'tmp'); os.makedirs(O, exist_ok=True); os.makedirs(T, exist_ok=True)
IN = '/home/claude/r98/in0777'; FT = '/home/claude/r98/fonts'; LOGO = '/home/claude/r98/logo_dark.svg'
CW, CH, R = 85.5, 54.0, 3.0
P = 'PP-2026-0777_'; V = 'v01'
MM = 72/25.4; K100 = CMYKColor(0, 0, 0, 1); WHITE = CMYKColor(0, 0, 0, 0)
POCKET = (46.5, 12.0, 30.0, 30.0)          # x, y, w, h mm on the BACK (right side, vertically centred), corner r 1.0 (end mill)
TILE = 29.6; QRW = 24.0                     # tile 0.2 mm clearance each side; QR 24 mm, quiet zone 2.8 mm
URLS = [('NORTHSTAR', i, f'https://ndcstudios.be/northstar/{i}') for i in range(1, 26)] + [('HORIZON', i, f'https://ndcstudios.be/horizon/{i}') for i in range(1, 11)]

def paths(fn, ymin=None):
    s = open(os.path.join(IN, fn)).read()
    return re.findall(r'<path [^>]*?d="[^"]+"[^>]*/>', s)
def place(fn, x, y, w, content):
    """content = (cx0, cy0, cw, ch) in the file's units; place so content box starts at (x,y) mm with width w mm."""
    cx0, cy0, cw, ch = content; s = w/cw
    ps = ''.join(re.sub(r'fill="#[0-9A-Fa-f]+"', 'fill="#000"', p) for p in paths(fn))
    return f'<g transform="translate({x - cx0*s:.4f} {y - cy0*s:.4f}) scale({s:.6f})">{ps}</g>'
B_WORD_W = 58.1
ART = {
    'A': place('A_mark.svg', 4.07, 15.03, 48.08, (0, 0, 386, 209)) + place('A_word.svg', 48.2, 39.0, 32.9, (0, 0, 268, 40)),
    'B': place('B_mark.svg', CW/2 - 38.05/2, 6.89, 38.05, (0, 0, 314, 163)) + place('B_word.svg', CW/2 - B_WORD_W/2, 32.1, B_WORD_W, (0, 130.9, 457, 120.1)),
}
def card_outline(fill='none', stroke='#000', sw=0.1):
    return f'<rect x="0" y="0" width="{CW}" height="{CH}" rx="{R}" ry="{R}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def svgdoc(inner, w=CW, h=CH, px=None):
    wh = f'width="{px}" height="{int(round(px*h/w))}"' if px else f'width="{w}mm" height="{h}mm"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {wh} viewBox="0 0 {w} {h}">{inner}</svg>'
def rast(svg, name):
    p = os.path.join(T, name + '.svg'); open(p, 'w').write(svg)
    subprocess.run(['rsvg-convert', p, '-o', os.path.join(T, name + '.png')], check=True)
    return Image.open(os.path.join(T, name + '.png'))
def qr_path(url):
    q = segno.make(url, error='m', version=3, micro=False); m = np.array(q.matrix, dtype=bool)
    n = m.shape[0]; u = QRW/n; d = []
    for r in range(n):
        c = 0
        while c < n:
            if m[r, c]:
                c0 = c
                while c < n and m[r, c]: c += 1
                d.append(f'M{c0*u:.4f} {r*u:.4f}h{(c-c0)*u:.4f}v{u:.4f}h{-(c-c0)*u:.4f}z')
            else: c += 1
    return ''.join(d), n
# ---------------- plates ----------------
def pdf_from_svg(svgtxt, path, w=CW, h=CH):
    sp = path.replace('.pdf', '.svg'); open(sp, 'w').write(svgtxt)
    d = svg2rlg(sp)
    def walk(n):
        if isinstance(n, Group):
            for x in n.contents: walk(x)
        elif isinstance(n, Shape):
            if getattr(n, 'fillColor', None) is not None:
                fc = n.fillColor; n.fillColor = WHITE if (fc.red > .9 and fc.green > .9 and fc.blue > .9) else K100
            if getattr(n, 'strokeColor', None) is not None: n.strokeColor = K100
    walk(d)
    cv = rlc.Canvas(path, pagesize=(w*MM, h*MM), pageCompression=1); cv.setTrimBox((0, 0, w*MM, h*MM)); cv.setBleedBox((0, 0, w*MM, h*MM))
    cv.setAuthor('Peppermint · printpeppermint.com'); cv.setTitle(os.path.basename(path)); renderPDF.draw(d, cv, 0, 0); cv.showPage(); cv.save()
def plates():
    out = []
    for k, nm in (('A', 'FRONT-A-NORTHSTAR'), ('B', 'FRONT-B-HORIZON')):
        f = os.path.join(O, f'{P}{nm}_1-LASER-ETCH-TONAL_{V}.pdf'); pdf_from_svg(svgdoc(ART[k]), f); out.append(f)
    x, y, w, h = POCKET
    f = os.path.join(O, f'{P}BACK_1-POCKET-MILL-30x30_{V}.pdf'); pdf_from_svg(svgdoc(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" ry="1" fill="#000"/>'), f); out.append(f)
    f = os.path.join(O, f'{P}CARD_DIELINE-85.5x54-R3_{V}.pdf'); pdf_from_svg(svgdoc(card_outline('none', '#000', 0.1)), f); out.append(f)
    # QR tiles: one page per card, 29.6 mm square, QR K100 vector centred; plus CSV
    cvp = os.path.join(O, f'{P}BACK_2-QR-TILES-35_{V}.pdf'); cv = rlc.Canvas(cvp, pagesize=(TILE*MM, TILE*MM), pageCompression=1)
    cv.setAuthor('Peppermint · printpeppermint.com'); cv.setTitle(os.path.basename(cvp))
    rows = []
    for seq, (design, i, url) in enumerate(URLS, 1):
        d, n = qr_path(url); off = (TILE-QRW)/2
        svg = svgdoc(f'<g transform="translate({off} {off})"><path d="{d}" fill="#000"/></g>', TILE, TILE)
        sp = os.path.join(T, f'tile_{seq:02d}.svg'); open(sp, 'w').write(svg); dr = svg2rlg(sp)
        def walk(nd):
            if isinstance(nd, Group):
                for x in nd.contents: walk(x)
            elif isinstance(nd, Shape): nd.fillColor = K100; nd.strokeColor = None
        walk(dr); cv.setTrimBox((0, 0, TILE*MM, TILE*MM)); renderPDF.draw(dr, cv, 0, 0); cv.showPage()
        rows.append({'page': seq, 'design': design, 'card_no': i, 'url': url, 'tile_file_page': seq})
    cv.save(); out.append(cvp)
    with open(os.path.join(O, f'{P}QR-URL-LIST-35_{V}.csv'), 'w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
    return out
# ---------------- renders ----------------
def steel(w, h, seed=1, base=(196, 199, 203)):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h, w)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), 0.8)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    light = 1.0 + 0.06*np.cos((xx/w - 0.25)*2.2) - 0.05*(yy/h)
    a = np.stack([np.full((h, w), c, np.float32) for c in base], -1) * light[..., None] + n[..., None]*7
    return a
def card_img(face, w, url=None):
    h = int(round(w*CH/CW)); s = w/CW
    a = steel(w, h, seed={'A': 1, 'B': 2, 'BACK': 3}[face])
    if face in ('A', 'B'):
        m = np.array(rast(svgdoc('<rect width="100%" height="100%" fill="#fff"/>' + ART[face], px=w), f'etch_{face}_{w}').convert('L')) < 128
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.6)
        etch = a*0.0 + np.array([150, 153, 158], np.float32) + cv2.GaussianBlur(np.random.default_rng(9).normal(0, 1, (h, w)).astype(np.float32), (0, 0), 0.6)[..., None]*3
        a = a*(1-mf[..., None]) + etch*mf[..., None]
    else:
        x, y, pw, ph = POCKET; X0, Y0, X1, Y1 = int(x*s), int(y*s), int((x+pw)*s), int((y+ph)*s)
        a[Y0:Y1, X0:X1] = a[Y0:Y1, X0:X1]*0.55                                     # gap shadow
        g = int(0.2*s); t = (X0+g, Y0+g, X1-g, Y1-g)
        tile = steel(t[2]-t[0], t[3]-t[1], seed=7, base=(214, 216, 219))
        tile += (np.sin(np.arange(t[2]-t[0])/1.3)[None, :, None]*2.5)                  # faux brushed
        d, n = qr_path(url); off = (TILE-QRW)/2
        q = np.array(rast(svgdoc('<rect width="100%" height="100%" fill="#fff"/>' + f'<g transform="translate({off} {off})"><path d="{d}" fill="#000"/></g>', TILE, TILE, px=t[2]-t[0]), f'qr_{t[2]-t[0]}').convert('L').resize((t[2]-t[0], t[3]-t[1]))) < 128
        tile[q] = np.array([28, 28, 30], np.float32)
        a[t[1]:t[3], t[0]:t[2]] = tile
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w-1, h-1), radius=int(R*s), fill=255)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); out.paste(im, (0, 0), mask)
    ImageDraw.Draw(out).rounded_rectangle((0, 0, w-1, h-1), radius=int(R*s), outline=(150, 152, 156, 255), width=2)
    return out
def F(sz, wt=400): return ImageFont.truetype(f'{FT}/montserrat-{wt}.ttf', sz)
def logo(h):
    subprocess.run(['rsvg-convert', '-h', str(h), LOGO, '-o', os.path.join(T, 'logo.png')], check=True)
    return Image.open(os.path.join(T, 'logo.png')).convert('RGBA')
def shadow(sh, im, xy):
    s = Image.new('RGBA', (im.width+80, im.height+80), (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle((40, 52, 40+im.width, 52+im.height), radius=30, fill=(0, 0, 0, 80))
    s = s.filter(ImageFilter.GaussianBlur(16)); sh.paste(s, (xy[0]-40, xy[1]-40), s); sh.paste(im, xy, im)
INK = (35, 31, 32); MUTE = (110, 104, 98); LINE = (215, 208, 200); BG = (245, 242, 238)
def sheet():
    W, H = 2400, 1900; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); lg = logo(56); sh.paste(lg, (90, 66), lg)
    d.text((W-90, 70), 'PROOF v1  ·  PP-2026-0777', font=F(40, 600), fill=INK, anchor='ra')
    d.text((W-90, 128), 'NDC Studios for Northstar NV  ·  35 stainless steel NFC cards  ·  25 Northstar + 10 Horizon', font=F(26), fill=MUTE, anchor='ra')
    d.line((90, 180, W-90, 180), fill=LINE, width=2); cw = 680
    cols = [('A', 'FRONT  ·  NORTHSTAR', '25 cards'), ('B', 'FRONT  ·  HORIZON', '10 cards'), ('BACK', 'BACK  ·  both designs', 'QR tile shown: Northstar 1')]
    for i, (face, t, sub) in enumerate(cols):
        x = 90 + i*(cw+80); d.text((x, 212), t, font=F(28, 600), fill=INK); d.text((x+cw, 216), sub, font=F(22), fill=MUTE, anchor='ra')
        shadow(sh, card_img(face, cw, URLS[0][2] if face == 'BACK' else None), (x, 266))
    y = 266 + int(cw*CH/CW) + 80
    d.text((90, y), 'WHAT YOU GET', font=F(28, 600), fill=INK); yy = y + 54
    spec = [('Card', 'Stainless steel, matte sandblasted, 85.5 × 54 mm, 3 mm corners'),
            ('Front', 'Your logo laser etched, tonal (darker satin steel, no fill)'),
            ('Back', '30 × 30 mm milled pocket, QR tile set flush, chip behind it'),
            ('QR', 'Unique static QR on every card, from your numbered list'),
            ('NFC', 'Chip ships blank, ready for you to program'),
            ('Nothing else', 'No text on the back, nothing printed on the steel')]
    for k, v in spec:
        d.text((90, yy), k, font=F(23, 600), fill=INK); d.text((300, yy), v, font=F(23), fill=INK); yy += 44
    # QR list column
    x = 1420; d.text((x, y), 'YOUR 35 QR CODES', font=F(28, 600), fill=INK)
    lines = ['Northstar cards 1 to 25 (N1–N25):', 'https://ndcstudios.be/northstar/1  …  /25', '', 'Horizon cards 1 to 10 (H1–H10):', 'https://ndcstudios.be/horizon/1  …  /10', '',
             'We added https:// in front of each address so every', 'phone camera opens it straight as a link.', 'Each tile is checked by scanning before it prints.']
    yy = y + 54
    for t in lines:
        d.text((x, yy), t, font=F(23, 600 if t.endswith(':') else 400), fill=INK if t.endswith(':') else MUTE); yy += 40 if t else 16
    ty = 1395; d.text((90, ty-58), 'ALL 35 QR TILES, IN ORDER', font=F(28, 600), fill=INK); ts = 104
    for k, (design, i, url) in enumerate(URLS):
        dd, n = qr_path(url); tl = rast(svgdoc('<rect width="100%" height="100%" fill="#e3e5e8"/>' + f'<g transform="translate({(TILE-QRW)/2} {(TILE-QRW)/2})"><path d="{dd}" fill="#1c1c1e"/></g>', TILE, TILE, px=ts), f'mini_{k}').convert('RGB')
        cx = 90 + (k % 18)*(ts+12); cy = ty + (k//18)*(ts+46)
        sh.paste(tl, (cx, cy)); d.text((cx+ts//2, cy+ts+6), ('N' if design == 'NORTHSTAR' else 'H') + str(i), font=F(18), fill=MUTE, anchor='ma')
    d.line((90, H-110, W-90, H-110), fill=LINE, width=2)
    d.text((90, H-150), 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing is made until you approve.', font=F(23), fill=INK)
    mk = logo(30).crop((0, 0, 32, 30)); sh.paste(mk, (90, H-84), mk)
    d.text((132, H-69), 'Peppermint  ·  printpeppermint.com', font=F(22), fill=MUTE, anchor='lm')
    d.text((W-90, H-69), 'Steel finish on screen is a simulation; the etch reads darker or lighter as the light moves.', font=F(22), fill=MUTE, anchor='rm')
    sh.save(os.path.join(O, P + 'proof_v1_p1.jpg'), quality=92); return sh
def key_page():
    W, H = 2400, 1900; pg = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(pg); lg = logo(52); pg.paste(lg, (90, 66), lg)
    d.text((W-90, 70), f'PRODUCTION KEY  ·  PP-2026-0777  ·  proof v1  ·  files {V}', font=F(38, 600), fill=INK, anchor='ra'); d.line((90, 180, W-90, 180), fill=LINE, width=2)
    rows = [('Order', 'PP-2026-0777 · 35 cards = Design A NORTHSTAR 25 + Design B HORIZON 10 · ship to Antwerp (via Berlin)'), ('In-hand date', 'No hard date · priority: standard'),
            ('Blank', 'CR80 85.5 × 54 mm, R3, stainless, matte sandblasted both sides (not brushed), 0.8 mm (1.0 mm if the pocket needs it)'),
            ('Front', 'LASER ETCH, TONAL: darker satin etch, NO black fill (customer mockups + quote). Vector K100 = etch area. Files FRONT-A / FRONT-B.'),
            ('Back', 'POCKET MILL 30 × 30 mm, r1 corners, at x 46.5 / y 12 mm from the top-left card corner (right side, centred vertically).'),
            ('QR tile', '29.6 mm square, corners R0.8 (pocket R1 + 0.2 clearance), faux brushed silver, QR K100 24 mm (v3-M, 29 modules, 0.83 mm module, 2.8 mm quiet zone), set flush.'),
            ('', 'One tile per card, in list order: tile PDF page n = CSV row n (Northstar 1–25, then Horizon 1–10). Variable data, no ID printed.'),
            ('NFC', 'NTAG215 (on-metal) behind the tile, shipped blank, tap-test every card. Chip never visible.'),
            ('Pay attention', 'Vendor RFQ of 5 Oct said "black logo": WRONG for this order. Tonal etch only.'),
            ('', 'Every QR decoded and checked against the CSV before export. Scan-check the first card of each design.'),
            ('Files', 'FRONT-A/B_1-LASER-ETCH-TONAL, BACK_1-POCKET-MILL-30x30, BACK_2-QR-TILES-35 (35 pages), CARD_DIELINE, QR-URL-LIST-35.csv')]
    y = 230
    for k, v in rows: d.text((90, y), k, font=F(27, 600), fill=INK); d.text((420, y), v, font=F(23), fill=INK); y += 56
    y += 30
    for i, face in enumerate(('A', 'B')):
        m = rast(svgdoc('<rect width="100%" height="100%" fill="#fff"/>' + ART[face] + card_outline('none', '#FF00FF', 0.25), px=640), f'key_{face}').convert('RGB')
        pg.paste(m, (90 + i*720, y)); d.text((90 + i*720, y+m.height+10), {'A': 'Front A Northstar: etch', 'B': 'Front B Horizon: etch'}[face], font=F(22), fill=MUTE)
    x, yy, pw, ph = POCKET
    m = rast(svgdoc('<rect width="100%" height="100%" fill="#fff"/>' + f'<rect x="{x}" y="{yy}" width="{pw}" height="{ph}" rx="1" fill="#000"/>' + card_outline('none', '#FF00FF', 0.25), px=640), 'key_back').convert('RGB')
    pg.paste(m, (90 + 2*720, y)); d.text((90 + 2*720, y+m.height+10), 'Back: pocket mill 30 × 30', font=F(22), fill=MUTE)
    pg.save(os.path.join(O, P + 'proof_v1_p2.jpg'), quality=90); return pg
def verify_qr():
    det = cv2.QRCodeDetector(); bad = []
    for seq, (_, _, url) in enumerate(URLS, 1):
        d, n = qr_path(url)
        im = np.array(rast(svgdoc('<rect width="100%" height="100%" fill="#fff"/>' + f'<g transform="translate({(TILE-QRW)/2} {(TILE-QRW)/2})"><path d="{d}" fill="#000"/></g>', TILE, TILE, px=600), f'v_{seq}').convert('L'))
        txt, _, _ = det.detectAndDecode(im)
        if txt != url: bad.append((seq, url, txt))
    return bad
if __name__ == '__main__':
    print('plates', [os.path.basename(p) for p in plates()])
    print('qr mismatches', verify_qr())
    a = sheet(); b = key_page(); a.save(os.path.join(O, P + 'proof_v1.pdf'), save_all=True, append_images=[b], resolution=200)
    a.save(os.path.join(O, P + 'proof_v1_customer.pdf'), resolution=200); print('ok')
