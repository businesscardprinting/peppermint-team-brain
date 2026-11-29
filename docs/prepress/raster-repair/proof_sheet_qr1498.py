"""2D design proof v2: his original art, cleaned + upscaled, full color on 32pt gloss lamination."""
import sys
sys.path.insert(0, '..')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pp_brand import proof_header, proof_footer
F = '../fonts/'
W, H = 2400, 2800
BG = (244, 241, 236); INK = (32, 30, 30); MUTE = (110, 104, 98); MAG = (226, 0, 122); CY = (0, 160, 220)
sheet = Image.new('RGB', (W, H), BG)
fb = ImageFont.truetype(F + 'eb-garamond-600.ttf', 40)
fr = ImageFont.truetype(F + 'eb-garamond-500.ttf', 30)
fs = ImageFont.truetype(F + 'eb-garamond-500.ttf', 26)
fl = ImageFont.truetype(F + 'cinzel-latin-600-normal.ttf', 26)
L, R = 110, W - 110
y = proof_header(sheet, L, 70, R, 'Design proof v2  ·  QR-2026-1498',
                 'Vatican Realty Group  ·  Roberto Gariffo  ·  22 Oct 2026', fb, fr)
d = ImageDraw.Draw(sheet)
CW = 1560                       # card width on sheet = 3.5 in  -> 542.9 px/in
PPI = CW / 3.5
CH = int(2 * PPI); B = int(0.125 * PPI); R8 = int(0.125 * PPI)
x0 = (W - CW) // 2

def card(name, label, yy):
    d.text((x0 - B, yy), label, font=fl, fill=INK)
    yy += 50
    full = Image.open(f'out_{name}_RGB_preview.png').resize((CW + 2 * B, CH + 2 * B), Image.LANCZOS)
    # bleed shown faded, trim with rounded corners solid
    faded = Image.blend(full, Image.new('RGB', full.size, BG), 0.55)
    sheet.paste(faded, (x0 - B, yy))
    m = Image.new('L', (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, CW - 1, CH - 1), R8, fill=255)
    sh = Image.new('RGBA', (CW + 80, CH + 80), (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (40, 52), m)
    sh = sh.filter(ImageFilter.GaussianBlur(16)); sheet.paste(sh, (x0 - 40, yy + B - 40), sh)
    sheet.paste(full.crop((B, B, B + CW, B + CH)), (x0, yy + B), m)
    dd = ImageDraw.Draw(sheet)
    dd.rounded_rectangle((x0, yy + B, x0 + CW, yy + B + CH), R8, outline=MAG, width=2)          # trim
    sf = int(0.125 * PPI)
    for i in range(x0 + sf, x0 + CW - sf, 24):                                                   # safe (dashed)
        dd.line((i, yy + B + sf, min(i + 12, x0 + CW - sf), yy + B + sf), fill=CY, width=2)
        dd.line((i, yy + B + CH - sf, min(i + 12, x0 + CW - sf), yy + B + CH - sf), fill=CY, width=2)
    for j in range(yy + B + sf, yy + B + CH - sf, 24):
        dd.line((x0 + sf, j, x0 + sf, min(j + 12, yy + B + CH - sf)), fill=CY, width=2)
        dd.line((x0 + CW - sf, j, x0 + CW - sf, min(j + 12, yy + B + CH - sf)), fill=CY, width=2)
    return yy + CH + 2 * B + 50

y = card('FRONT', 'FRONT', y)
y = card('BACK', 'BACK', y)
spec = [('Your original artwork, cleaned up and sharpened for print. Nothing redesigned.', INK),
        ('Added: DRE 01814014 under the website, as you asked.', INK),
        ('Full color both sides  ·  32pt with high-gloss lamination  ·  3.5 x 2 in, 1/8 in rounded corners', MUTE),
        ('Pink line = card edge (1/8 in rounded corners). Blue dashes = safe zone. Faded area past the edge is trimmed off.', MUTE),
        ('Screens glow; on gloss card the golds print rich but a touch deeper than on your monitor.', MUTE),
        ('Please check every letter and number before you approve.', MUTE)]
for t, c in spec:
    d.text((x0 - B, y), t, font=fr, fill=c); y += 44
proof_footer(sheet, L, H - 80, fs)
sheet.save('QR-2026-1498_design-proof_v2.png')
sheet.convert('RGB').save('QR-2026-1498_design-proof_v2.jpg', quality=90)
print(sheet.size, y)
