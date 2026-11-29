#!/usr/bin/env python3
"""Proof v3 sheets for PP-2026-0768: page 1 customer proof (with v2 -> v3 Rotunda comparison), page 2 production key.
Card simulation identical to sheet0768_v2.py. Real Peppermint logo via pp_brand."""
import io, re, json, hashlib, cairosvg, numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_brand import paste_logo
W, H, BL = 88.9, 50.8, 25.4 / 16
FI = '/usr/share/fonts/opentype/inter/'
def F(w, s): return ImageFont.truetype(FI + {'r': 'Inter-Regular.otf', 'm': 'Inter-Medium.otf', 'b': 'Inter-SemiBold.otf'}[w], s)
INK = (32, 30, 30); MUTE = (110, 104, 98); BG = (244, 240, 234); PAPER = (247, 243, 236); NAVY = (31, 42, 85); CORAL = (255, 77, 94)
SW = 2000; SH = 3360
P = 'PP-2026-0768_'
def d_of(path): return re.search(r'<path d="([^"]+)"', open(path).read()).group(1)
D = {'F_TXT': d_of(f'out/{P}FRONT_1-LP-PANTONE-289U_v03.svg'), 'B_TXT': d_of(f'out/{P}BACK_1-LP-PANTONE-289U_v03.svg'),
     'F3': d_of(f'out/{P}FRONT_2-DEBOSS-BLIND_v03.svg'), 'F2': d_of(f'dl/{P}FRONT_2-DEBOSS-BLIND_v02.svg'),
     'B3': d_of(f'out/{P}BACK_2-DEBOSS-BLIND_v03.svg')}
PLATES = ['FRONT_1-LP-PANTONE-289U', 'FRONT_2-DEBOSS-BLIND', 'BACK_1-LP-PANTONE-289U', 'BACK_2-DEBOSS-BLIND']

def plate_mask(body, w):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{w}" height="{int(w*H/W)}">'
         f'<rect width="{W}" height="{H}" fill="white"/>{body}</svg>')
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('L')) < 128

def card(ink_d, deb_d, w=1400, pad=True):
    h = int(w * H / W)
    ink = plate_mask(f'<path d="{ink_d}" fill="black"/>', w); deb = plate_mask(f'<path d="{deb_d}" fill="black" fill-rule="evenodd"/>', w)
    rng = np.random.default_rng(7)
    base = np.ones((h, w, 3)) * np.array(PAPER) / 255.0
    base *= (1 + rng.normal(0, 0.012, (h, w, 1)))
    base = np.asarray(Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))) / 255.0
    d = deb.astype(float); k = max(2, w // 600)
    sh = np.roll(np.roll(d, k, 0), k, 1); hi = np.roll(np.roll(d, -k, 0), -k, 1)
    shade = 1 - 0.07 * d - 0.16 * np.clip(d - sh, 0, 1) + 0.07 * np.clip(d - hi, 0, 1)
    shade = np.asarray(Image.fromarray((np.clip(shade, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))) / 255.0
    base = base * shade[..., None]
    i = np.asarray(Image.fromarray((ink * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))) / 255.0
    base = base * (1 - i[..., None]) + (np.array(NAVY) / 255.0) * (0.96 + 0.04 * rng.random((h, w, 1))) * i[..., None]
    img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    if not pad: return img
    out = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    sh_l = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); sh_l.paste(Image.new('RGBA', (w, h), (0, 0, 0, 70)), (24, 26))
    out = Image.alpha_composite(out, sh_l.filter(ImageFilter.GaussianBlur(10))); out.paste(img, (14, 14), img)
    return out

def header(sheet, title, sub):
    d = ImageDraw.Draw(sheet); paste_logo(sheet, (110, 80), 52, 'dark')
    d.text((SW - 110, 78), title, font=F('b', 34), fill=INK, anchor='ra'); d.text((SW - 110, 128), sub, font=F('r', 24), fill=MUTE, anchor='ra')
def footer(sheet):
    d = ImageDraw.Draw(sheet); paste_logo(sheet, (110, SH - 90), 26, 'mark')
    d.text((150, SH - 77), 'Peppermint  ·  printpeppermint.com', font=F('r', 22), fill=MUTE, anchor='lm')

def rotunda_compare(geo, cw=660):
    """v2 vs v3 Rotunda crops (simulated deboss), same scale, guide line at the v2 dome top."""
    x0, x1, y0, y1 = 31.0, 57.9, 22.6, 43.4                 # mm window around the Rotunda
    big = 3600; pxmm = big / W
    tiles = []
    for lab, dd in (('v2', D['F2']), ('v3', D['F3'])):
        im = card(D['F_TXT'], dd, big, pad=False).convert('RGB')
        c = im.crop((int(x0 * pxmm), int(y0 * pxmm), int(x1 * pxmm), int(y1 * pxmm)))
        c = c.resize((cw, int(cw * (y1 - y0) / (x1 - x0))), Image.LANCZOS)
        dr = ImageDraw.Draw(c); s = cw / (x1 - x0)
        yg = (geo['dome_top_v02_mm'] - y0) * s
        for xx in range(0, cw, 18): dr.line((xx, yg, xx + 9, yg), fill=CORAL, width=2)
        tiles.append(c)
    return tiles

def page1(geo):
    s = Image.new('RGBA', (SW, SH), BG + (255,)); d = ImageDraw.Draw(s)
    header(s, 'Proof v3  ·  PP-2026-0768', 'Michael J. Kennedy  ·  University of Virginia  ·  3.5 × 2 in, 250 cards')
    y = 220
    for ink_d, deb_d, lab in ((D['F_TXT'], D['F3'], 'FRONT  ·  name in navy letterpress  ·  the Lawn, pavilions and the Rotunda, blind debossed'),
                              (D['B_TXT'], D['B3'], 'BACK  ·  email and mobile in navy letterpress  ·  the Serpentine Wall with bricks, blind debossed')):
        d.text((110, y), lab, font=F('m', 24), fill=MUTE); y += 44
        c = card(ink_d, deb_d, 1400); s.alpha_composite(c, ((SW - c.width) // 2, y)); y += c.height + 30
    pct = round((geo['height_v03_mm'] / geo['height_v02_mm'] - 1) * 100)
    d.text((110, y), f'WHAT CHANGED  ·  the Rotunda only, about {pct}% taller from its base so the dome clears the ranges on either side', font=F('m', 24), fill=MUTE); y += 46
    t2, t3 = rotunda_compare(geo)
    gx = (SW - 2 * t2.width - 60) // 2
    for i, (t, lab) in enumerate(((t2, 'Proof v2'), (t3, f'Proof v3  ·  Rotunda about {pct}% taller'))):
        x = gx + i * (t.width + 60)
        s.paste(t, (x, y + 36)); d.rectangle((x, y + 36, x + t.width, y + 36 + t.height), outline=(214, 206, 196), width=2)
        d.text((x, y), lab, font=F('b' if i else 'm', 24), fill=INK)
    d.text((gx, y + 36 + t2.height + 10), f'Dashed line = top of the dome in v2. Both at the same scale, about {t2.width / 26.9 / (1400 / W):.1f}× the card above.', font=F('r', 21), fill=MUTE)
    y += 36 + t2.height + 56
    d.rounded_rectangle((110, y, SW - 110, y + 480), 18, fill=(250, 247, 242), outline=(222, 214, 204), width=2)
    lines = [('New in v3', f'The Rotunda stands about {pct}% taller (dome, drum, portico and steps), same line weight. Nothing else changed.'),
             ('Paper', '32pt soft white cotton, two plies glued (each side pressed on its own ply)'),
             ('Ink', 'One navy letterpress ink, both sides (PANTONE 289 U reference, colour confirmed before press)'),
             ('Deboss', 'Blind (no ink), pressed in on both sides: the Lawn on the front, the Wall on the back'),
             ('Size / qty', '3.5 × 2 in, square corners  ·  250 cards'),
             ('Type', 'EB Garamond: name 13 pt, title and university 8 pt, email and mobile 9.5 pt'),
             ('Lines', 'Every pressed line about 0.55 mm with clear space around it, so it presses clean into cotton'),
             ('Check', 'Michael J. Kennedy  ·  Commonwealth Professor of Education  ·  MKennedy@Virginia.edu  ·  [phone removed]')]
    yy = y + 26
    for k, v in lines:
        d.text((150, yy), k, font=F('b', 24), fill=INK); d.text((400, yy), v, font=F('r', 24), fill=INK); yy += 55
    y += 510
    d.text((110, y), 'Shown as a print simulation on cotton. The pressed depth and the exact navy will vary slightly on the real card.', font=F('r', 22), fill=MUTE)
    d.text((110, y + 36), 'Nothing prints until you approve. Click Approve Proof on your order page, or reply "approved".', font=F('m', 22), fill=INK)
    footer(s); return s.convert('RGB')

def render_plate(svg, w):
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=w))).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return bg

def page2(pm, geo):
    s = Image.new('RGBA', (SW, SH), BG + (255,)); d = ImageDraw.Draw(s)
    header(s, 'Production key  ·  PP-2026-0768  ·  plates v03', 'Plates are K100 on white; the PANTONE / process is in the file name')
    y = 230
    pct = round((geo['height_v03_mm'] / geo['height_v02_mm'] - 1) * 100)
    rows = [('In-hand date', 'No hard date given  ·  priority: standard'),
            ('Stock', '32pt duplex: 2 × 16pt soft white cotton, glued after pressing'),
            ('Size', '88.9 × 50.8 mm trim, 1/16 in bleed (nothing bleeds; all art ≥ 3.2 mm inside trim)'),
            ('Press order', 'F_1 letterpress navy → F_2 blind deboss · B_1 letterpress navy → B_2 blind deboss → duplex → trim'),
            ('Ink', 'PANTONE 289 U (navy) reference; colour step photo before press'),
            ('v03 change', f'FRONT_2 only: Rotunda stretched {pct}% vertically from its base line ({geo["height_v02_mm"]:.2f} → {geo["height_v03_mm"]:.2f} mm), re-stroked 0.55 mm'),
            ('', 'FRONT_1, BACK_1, BACK_2 = the v02 / v02b art unchanged (same SVG bytes, same PDF content), renamed v03 to travel as one set'),
            ('Pay attention', 'Deboss lines 0.55 mm, gaps ≥ 0.5 mm; light even pressure; no emboss (raised would show through)'),
            ('Preflight', f'0 rasters, 0 fonts, K100 only; front deboss min line {pm["front2"]["line_width_mm_p01"]:.2f} mm; '
                          f'art inset front {pm["front2"]["min_inset_mm"]:.2f} mm; type ↔ deboss ≥ {pm["front_type_to_deboss_mm"]:.1f} mm')]
    for k, v in rows:
        d.text((110, y), k, font=F('b', 24), fill=INK); d.text((400, y), v, font=F('r', 23), fill=INK); y += 50
    y += 30; tw = 840
    for i, name in enumerate(PLATES):
        col = i % 2; row = i // 2; x0 = 110 + col * (tw + 100); y0 = y + row * 640
        im = render_plate(open(f'out/{P}{name}_v03.svg').read(), tw); s.paste(im, (x0, y0))
        d.rectangle((x0, y0, x0 + im.width, y0 + im.height), outline=(200, 190, 180), width=2)
        d.text((x0, y0 + im.height + 14), f'{P}{name}_v03.pdf', font=F('m', 22), fill=INK)
    footer(s); return s.convert('RGB')

if __name__ == '__main__':
    geo = json.load(open('out/geom_v03.json')); pm = json.load(open('out/pressman_v03.json'))
    p1 = page1(geo); p2 = page2(pm, geo)
    p1.save(f'out/{P}proof_v3.jpg', quality=92); p2.save(f'out/{P}proof_v3_p2.jpg', quality=90)
    p1.save(f'out/{P}proof_v3.pdf', save_all=True, append_images=[p2], resolution=200)
    print(hashlib.sha256(open(f'out/{P}proof_v3.jpg', 'rb').read()).hexdigest())
