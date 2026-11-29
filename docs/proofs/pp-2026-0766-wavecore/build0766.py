#!/usr/bin/env python3
"""PP-2026-0766 WaveCore · proof v2 + plates v03 from Andy's own revised SVGs (Oct 7 01:26 UTC).
Build: 16pt, 4/4 CMYK + silver cold foil both sides + spot UV over the front foil, 3.5x2 in, 1/16 in bleed.
Foil = the white/colour faces of his art (vector, from his paths). Ink over foil = his colours (tints over silver).
Glow + black = CMYK ink, no foil. Front UV = front foil silhouette."""
import re, io, os, sys, subprocess, json
import numpy as np, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from scipy import ndimage
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
sys.path.insert(0, '/home/claude/w/brand')
from pp_brand import paste_logo, proof_footer

ON = 'PP-2026-0766'; V = 'v03'; OUT = 'out'; os.makedirs(OUT, exist_ok=True)
PPI = 600; BL = 1/16; TW, TH = 3.5 + 2*BL, 2 + 2*BL
PXW, PXH = int(round(TW*PPI)), int(round(TH*PPI))      # 2175 x 1275

FRONT = open('WaveCore-Card-Front.svg').read(); BACK = open('WaveCore-Card-Back.svg').read()

def bleedify(svg, upi, bg='#000'):
    """Re-root to 3.625x2.125 in with 1/16 in bleed (black flood extends)."""
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    b = BL*upi; nvb = f'{-b:.4f} {-b:.4f} {vb[2]+2*b:.4f} {2*upi+2*b:.4f}'
    svg = re.sub(r'<\?xml[^>]*>', '', svg)
    svg = re.sub(r'width="3\.5in" height="2in" viewBox="[^"]+"', f'width="{TW}in" height="{TH}in" viewBox="{nvb}" preserveAspectRatio="none"', svg, count=1)
    if bg:
        i = svg.find('<rect width='); svg = svg[:i] + f'<rect x="{-b}" y="{-b}" width="{vb[2]+2*b}" height="{2*upi+2*b}" fill="{bg}"/>' + svg[i:]
    return svg

def front_foil_svg():
    s = FRONT
    defs = s[s.find('<defs>'):s.find('</defs>')+7]
    body = ('<g transform="translate(153.563148 272.381352) scale(0.859891465)">'
            '<use xlink:href="#front-outline" fill="#000"/>'
            '<path d="M664 516 C700 502 741 473 777 436" fill="none" stroke="#000" stroke-width="4.8"/>'
            '<path d="M29 432 H2056" fill="none" stroke="#000" stroke-width="3.3"/></g>')
    head = s[:s.find('<defs>')]
    head = re.sub(r'<title>.*?</desc>', '', head, flags=re.S)
    return head + defs + body + '</svg>'

def back_foil_svg():
    s = BACK
    defs = s[s.find('<defs>'):s.find('</defs>')+7]
    defs = re.sub(r'<filter id="option-C-glow".*?</filter>', '', defs, flags=re.S)
    tail = s[s.find('<path id="name"'):s.rfind('</svg>')]
    tail = tail.replace('fill="#fff"', 'fill="#000"')
    body = ('<g transform="translate(1587 245) scale(1.15) translate(-1587 -463)"><g fill="#000">'
            '<use xlink:href="#symbol" color="#000"/><use xlink:href="#wordmark"/></g></g>' + tail)
    head = s[:s.find('<defs>')]; head = re.sub(r'<title>.*?</desc>', '', head, flags=re.S)
    return head + defs + body + '</svg>'

SIDES = {
 'FRONT': dict(art=bleedify(FRONT, 600), foil=bleedify(front_foil_svg(), 600, bg=None), upi=600, uv=True),
 'BACK':  dict(art=bleedify(BACK, 1660/3.5), foil=bleedify(back_foil_svg(), 1660/3.5, bg=None), upi=1660/3.5, uv=False),
}
for k, d in SIDES.items():
    open(f'{OUT}/_{k}_art.svg', 'w').write(d['art']); open(f'{OUT}/_{k}_foil.svg', 'w').write(d['foil'])

# --- Chromium renders at 600 ppi (filters need a browser) ---
js = """
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:%d,height:%d}});
 for (const f of %s) { await p.setContent('<html><body style="margin:0;background:#fff">'+require('fs').readFileSync(f+'.svg','utf8').replace(/width="[0-9.]+in" height="[0-9.]+in"/,'width="%d" height="%d"')+'</body></html>');
   await p.waitForTimeout(150); await p.screenshot({path:f+'.png', clip:{x:0,y:0,width:%d,height:%d}}); }
 await b.close(); })();
""" % (PXW, PXH, json.dumps([f'{OUT}/_{k}_{t}' for k in SIDES for t in ('art', 'foil')]), PXW, PXH, PXW, PXH)
open('_r.js', 'w').write(js)
subprocess.run(['node', '_r.js'], check=True, env={**os.environ, 'NODE_PATH': subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()})

def rgb_to_cmyk(rgb):
    r, g, b = [rgb[..., i] / 255.0 for i in range(3)]
    k = 1 - np.maximum(np.maximum(r, g), b)
    den = np.where(k < 1, 1 - k, 1)
    c = (1 - r - k) / den; m = (1 - g - k) / den; y = (1 - b - k) / den
    return np.stack([c, m, y, k], -1).clip(0, 1)

MMPX = PPI / 25.4
results = {}
for side, d in SIDES.items():
    art = np.array(Image.open(f'{OUT}/_{side}_art.png').convert('RGB')).astype(float)
    foilA = np.array(Image.open(f'{OUT}/_{side}_foil.png').convert('L')) < 128
    cmyk = rgb_to_cmyk(art)
    # rich black: where K>=0.9 outside foil -> C60 M40 Y40 K100 (house), blended in by K
    kk = cmyk[..., 3]; w = np.clip((kk - 0.85) / 0.15, 0, 1)[..., None]
    rich = np.array([0.60, 0.40, 0.40, 1.0])
    cm = cmyk * (1 - w) + rich * w
    # under foil: ink = his colour over silver (tint), white -> no ink; never black over the foil
    tint = rgb_to_cmyk(art); tint[..., 3] = 0
    cm[foilA] = tint[foilA]
    # choke CMY of the rich-black flood 0.17 mm away from the foil (K stays to the edge)
    near = ndimage.binary_dilation(foilA, iterations=int(round(0.17 * MMPX))) & ~foilA
    flood = cm[..., 3] >= 0.5
    sel = near & flood
    cm[sel, 0:3] = 0
    tac = cm.sum(-1).max() * 100
    img = Image.fromarray((cm * 255).round().astype(np.uint8), 'CMYK')
    p = f'{OUT}/{ON}_{side}_1-CMYK_{V}.pdf'; img.save(p, resolution=PPI)
    results[side] = dict(tac=round(tac, 1), foil_px=int(foilA.sum()))
    # foil (and UV) vector plates via cairosvg (no filters involved)
    for plate in (['2-COLD-FOIL-SILVER'] + (['3-SPOT-UV'] if d['uv'] else [])):
        pp = f'{OUT}/{ON}_{side}_{plate}_{V}.pdf'
        open(pp.replace('.pdf', '.svg'), 'w').write(d['foil'])
        cairosvg.svg2pdf(bytestring=d['foil'].encode(), write_to=pp)
    # simulated customer view: silver foil with his colours multiplied on top
    rng = np.random.default_rng(3)
    yy = np.linspace(0, 1, PXH)[:, None]; xx = np.linspace(0, 1, PXW)[None, :]
    silver = 175 + 55 * np.cos((xx * 2.2 + yy * 1.3) * np.pi) ** 2 + rng.normal(0, 4, (PXH, PXW))
    silver = np.clip(silver, 0, 255)[..., None] * np.ones(3)
    sim = art.copy()
    sim[foilA] = (silver * (art / 255.0))[foilA]
    if d['uv']:
        sim[foilA] = np.clip(sim[foilA] * 1.06 + 6, 0, 255)
    Image.fromarray(sim.astype(np.uint8)).save(f'{OUT}/_{side}_sim.png')
    Image.fromarray(np.where(foilA, 0, 255).astype(np.uint8)).save(f'{OUT}/_{side}_foilmask.png')

# set boxes on every plate PDF: Media 3.625x2.125, Trim inset 1/16 in
for f in sorted(os.listdir(OUT)):
    if f.endswith(f'_{V}.pdf'):
        rd = PdfReader(f'{OUT}/{f}'); wr = PdfWriter()
        for pg in rd.pages:
            W_, H_ = float(pg.mediabox.width), float(pg.mediabox.height); b = BL * 72
            pg.trimbox = RectangleObject((b, b, W_ - b, H_ - b)); pg.bleedbox = RectangleObject((0, 0, W_, H_))
            wr.add_page(pg)
        wr.add_metadata({'/Title': f})
        with open(f'{OUT}/{f}', 'wb') as fh: wr.write(fh)

# ---------- proof sheet (customer page) ----------
FB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; FR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'; FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def font(p, s): return ImageFont.truetype(p, s)
INK, MUTE, LINE = (32, 30, 30), (110, 104, 98), (225, 222, 218)
PW, PH = 2400, 1640
sh = Image.new('RGB', (PW, PH), (245, 242, 238)); dr = ImageDraw.Draw(sh)
paste_logo(sh, (90, 62), 58)
dr.text((PW - 90, 70), f'PROOF v2  ·  {ON}', font=font(FB, 44), fill=INK, anchor='ra')
dr.text((PW - 90, 132), 'Andy Biller  ·  WaveCore  ·  500 business cards  ·  16pt, cold foil both sides, spot UV front', font=font(FR, 28), fill=MUTE, anchor='ra')
dr.line([90, 182, PW - 90, 182], fill=LINE, width=3)
cw = (PW - 180 - 100) // 2; ch = int(cw * 2 / 3.5)
def trimmed(side):
    im = Image.open(f'{OUT}/_{side}_sim.png'); b = int(BL * PPI)
    return im.crop((b, b, im.width - b, im.height - b)).resize((cw, ch), Image.LANCZOS)
def card(img, x, y):
    s = Image.new('RGBA', (cw + 60, ch + 60), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle([30, 36, 30 + cw, 36 + ch], fill=(0, 0, 0, 90))
    s = s.filter(ImageFilter.GaussianBlur(12)); sh.paste(s, (x - 30, y - 30), s); sh.paste(img, (x, y))
y0 = 220
dr.text((90, y0), 'FRONT', font=font(FB, 32), fill=INK); dr.text((90 + cw, y0 + 4), 'Your file, as you sent it', font=font(FR, 26), fill=MUTE, anchor='ra')
dr.text((90 + cw + 100, y0), 'BACK', font=font(FB, 32), fill=INK); dr.text((PW - 90, y0 + 4), 'Your file, as you sent it', font=font(FR, 26), fill=MUTE, anchor='ra')
card(trimmed('FRONT'), 90, y0 + 50); card(trimmed('BACK'), 90 + cw + 100, y0 + 50)
# what prints where
y1 = y0 + 50 + ch + 80
dr.text((90, y1), 'WHAT PRINTS WHERE', font=font(FB, 32), fill=INK)
mw = (cw - 40) // 2; mh = int(mw * 2 / 3.5)
for i, side in enumerate(['FRONT', 'BACK']):
    m = Image.open(f'{OUT}/_{side}_foilmask.png'); b = int(BL * PPI); m = m.crop((b, b, m.width - b, m.height - b)).resize((mw, mh), Image.LANCZOS)
    tile = Image.new('RGB', (mw, mh), 'white'); g = Image.new('RGB', (mw, mh), (90, 220, 40))
    tile.paste(g, (0, 0), ImageChops.invert(m))
    x = 90 + i * (mw + 40); sh.paste(tile, (x, y1 + 56)); dr.rectangle([x, y1 + 56, x + mw, y1 + 56 + mh], outline=(255, 0, 255), width=3)
    dr.text((x, y1 + 70 + mh), 'Front' if side == 'FRONT' else 'Back', font=font(FR, 24), fill=MUTE)
lx = 90 + cw + 100; ly = y1 + 60
legend = [((90, 220, 40), 'Silver cold foil (your blue and cyan print over the foil, so they shine metallic)'),
          ((250, 215, 0), 'Spot UV gloss over all the front foil'),
          ((40, 40, 44), 'Black background and the blue glow: printed ink, no shine'),
          ((255, 0, 255), 'Trim: 3.5 × 2 in, square corners')]
for col, t in legend:
    dr.rectangle([lx, ly + 4, lx + 30, ly + 34], fill=col)
    words = t.split(' '); line = ''; yy = ly
    for wd in words:
        tst = (line + ' ' + wd).strip()
        if dr.textlength(tst, font=font(FR, 27)) > (PW - 90 - lx - 50): dr.text((lx + 48, yy), line, font=font(FR, 27), fill=INK); yy += 36; line = wd
        else: line = tst
    dr.text((lx + 48, yy), line, font=font(FR, 27), fill=INK); ly = yy + 54
dr.text((lx, ly + 10), 'Copy check (from your file):', font=font(FR, 24), fill=MUTE); dr.text((lx, ly + 44), 'ANDY BILLER · FOUNDER · [phone removed] · ANDY@WAVECORE.TECH', font=font(FR, 24), fill=MUTE)
dr.line([90, PH - 170, PW - 90, PH - 170], fill=LINE, width=3)
dr.text((90, PH - 140), 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.', font=font(FR, 25), fill=INK)
proof_footer(sh, 90, PH - 80, font(FR, 24))
dr.text((PW - 90, PH - 69), 'Colours on screen are a simulation; foil and ink shift with light.', font=font(FR, 24), fill=MUTE, anchor='rm')
sh.save(f'{OUT}/{ON}_proof_v2.jpg', quality=92, dpi=(250, 250))
sh.save(f'{OUT}/{ON}_proof_v2.pdf', resolution=250)
json.dump(results, open(f'{OUT}/_results.json', 'w')); print(results)
