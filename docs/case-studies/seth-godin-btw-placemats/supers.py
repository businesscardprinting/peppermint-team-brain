"""Supers for the BTW placemats film. Leiter-style: cream classic serif, lower left, soft shadow, no panel."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, os, sys
W, H = (1920, 1080) if len(sys.argv) < 2 else map(int, sys.argv[1].split('x'))
OUT = '/tmp/sg/edit/supers' + ('' if W == 1920 else f'_{W}x{H}')
os.makedirs(OUT, exist_ok=True)
F = '/tmp/vid/fonts/'
S = H / 1080 if W > H else W / 1080 * 1.0
def font(n, s): return ImageFont.truetype(F + n, int(s * S))

KICK = font('air-mono-regular-ClIo6c7t.ttf', 19)
MAIN = font('air-medium-CkpJ3KbY.ttf', 44)
ITAL = font('kyoto-light-italic.ttf', 36)
SMALL = font('air-regular-CKRA5pRG.ttf', 28)
CREAM = (243, 239, 230, 255)
SUPERS = {
 'A': [('main', 'Seth Godin ordered 250 placemats.'), ('ital', 'For his wife.')],
 'B': [('main', 'No ink. No printing.'), ('ital', 'Just paper, die-cut to one shape.')],
 'C': [('kick', 'NEENAH ASTROBRIGHTS'), ('small', 'Eclipse Black · Blast-Off Blue · Gamma Green · Venus Violet · Orbit Orange')],
 'D': [('main', 'Fifty of each colour.'), ('ital', '15.5 × 21 inches, cut to her file.')],
 'E': [('kick', 'HELENE GODIN'), ('main', 'Twenty-two years a lawyer.'), ('ital', 'A baker since 2011.')],
 'F': [('kick', 'BY THE WAY BAKERY'), ('main', 'Gluten-free. Dairy-free. Kosher.'), ('ital', 'Everything from scratch.')],
 'G': [('main', '“…bring more people to the table – literally.”'), ('ital', '— Helene Godin')],
 'H': [('kick', 'BY THE WAY BAKERY'), ('small', 'Hastings-on-Hudson · Upper West Side · Upper East Side · Greenwich')],
 'I': [('main', 'Made for Helene. Ordered by Seth.'), ('ital', 'Cut by Peppermint.')],
}
FONTS = {'kick': KICK, 'main': MAIN, 'ital': ITAL, 'small': SMALL}
GAP = {'kick': 16, 'main': 12, 'ital': 8, 'small': 8}
def wrap(text, f, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines
for k, rows in SUPERS.items():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = int(110 * S) if W > H else int(80 * S)
    maxw = W - 2 * x
    items = []
    for kind, text in rows:
        f = FONTS[kind]
        if kind == 'kick': text = '\u2002\u2002'.join('\u2009'.join(w) for w in text.split(' '))  # letterspace, wide word gap
        for ln in wrap(text, f, maxw):
            bb = d.textbbox((0, 0), ln, font=f); items.append((kind, ln, f, bb[3] - bb[1] + int(GAP[kind] * S)))
    total = sum(i[3] for i in items)
    y = int(H - (150 * S if W > H else 520 * S) - total)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for kind, ln, f, h in items:
        col = (243, 239, 230, 210) if kind == 'kick' else CREAM
        dl.text((x, y), ln, font=f, fill=col); y += h
    a = lay.getchannel('A')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(8 * S)).point(lambda v: int(v * 0.55)))
    import numpy as _np
    g = _np.zeros((H, W), _np.float32); top = int(H * 0.52)
    ramp = _np.linspace(0, 1, H - top) ** 1.6
    g[top:, :] = ramp[:, None] * 120
    xs = _np.linspace(1.0, 0.35, W) if W > H else _np.ones(W)
    g = g * xs[None, :]
    scrim = Image.new('RGBA', (W, H), (0, 0, 0, 0)); scrim.putalpha(Image.fromarray(g.astype(_np.uint8)))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(8 * S)).point(lambda v: int(v * 0.7)))
    im = Image.alpha_composite(Image.alpha_composite(scrim, sh), lay)
    im.save(f'{OUT}/{k}.png')
print('ok', OUT)
