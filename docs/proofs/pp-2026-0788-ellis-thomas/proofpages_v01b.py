"""Rebuild ONLY the proof pages for PP-2026-0788 v01 (Pressman must-fix): honest change wording + side-by-side panel on p1.
Plates are read, never written."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build0788 as b
from PIL import Image, ImageDraw
O = b.O; P = b.P; V = b.V; Fnt = b.Fnt; INK, MUTE, LINE, BG = b.INK, b.MUTE, b.LINE, b.BG
H_ALL = 2330


def page1(FRimg, DONimg):
    W, H = 2400, H_ALL; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh); b.header(sh, W)
    d.line((90, 190, W - 90, 190), fill=LINE, width=2)
    cw = 1050
    d.text((90, 222), 'FRONT  ·  same for all 7', font=Fnt(28, 600), fill=INK); d.text((90 + cw, 226), 'gold foil, monogram + firm name raised', font=Fnt(22), fill=MUTE, anchor='ra')
    ch = b.card(sh, FRimg, (90, 276), cw, guides=True)
    x2 = 90 + cw + 120
    d.text((x2, 222), 'BACK  ·  Don Thomas, II', font=Fnt(28, 600), fill=INK); d.text((x2 + cw, 226), 'gold foil, flat', font=Fnt(22), fill=MUTE, anchor='ra')
    b.card(sh, DONimg, (x2, 276), cw, guides=True)
    y = 276 + ch + 36
    d.text((90, y), 'Dashed blue line = 3 mm safe area (guide only, not printed). Every name\'s back follows the same layout: see page 2.', font=Fnt(21), fill=MUTE)
    # ---- side-by-side: approved layout vs what prints (same scale: card width = 800 px each)
    y += 70; pw = 800
    d.text((90, y), 'YOUR APPROVED LAYOUT  vs  WHAT PRINTS  (Don\'s back, same scale)', font=Fnt(28, 600), fill=INK); y += 54
    lay = Image.open(os.path.join(b.D, 'in', 'layout.jpg')).convert('RGB').crop((150, 1110, 1450, 1851))
    d.text((90, y), 'Your approved layout', font=Fnt(23, 600), fill=INK)
    d.text((90 + pw + 70, y), 'What prints (proof v1)', font=Fnt(23, 600), fill=INK); y += 40
    b.card(sh, lay, (90, y), pw); hh = b.card(sh, DONimg, (90 + pw + 70, y), pw)
    tx = 90 + 2 * pw + 140; ty = y
    for ln, bold in [('What changed', True), ('ATTORNEYS AT LAW and the job title', False), ('are noticeably larger (7 pt).', False),
                     ('The contact lines are a touch larger.', False), ('', False), ('What stayed the same', True),
                     ('Fonts, positions, wording, gold', False), ('on deep navy, the layout itself.', False)]:
        d.text((tx, ty), ln, font=Fnt(23, 600 if bold else 400), fill=INK if bold else MUTE); ty += 38
    y += hh + 60
    d.text((90, y), 'SPECS', font=Fnt(28, 600), fill=INK); y += 50
    for k, v in b.SPEC:
        d.text((90, y), k, font=Fnt(23, 600), fill=INK); d.text((300, y), v, font=Fnt(23), fill=INK); y += 42
    y += 26; d.text((90, y), 'CHANGES FROM THE LAYOUT YOU APPROVED', font=Fnt(28, 600), fill=INK); y += 50
    for ln in ['• The smallest lines (ATTORNEYS AT LAW and the job titles) are set at 7 pt, which is noticeably larger than in the layout you approved:',
               '   under 7 pt, gold foil starts to fill in and break up. Same fonts, same positions.',
               '• The two short gold rules are a hair heavier so they print solid.']:
        d.text((90, y), ln, font=Fnt(22), fill=INK); y += 38
    y += 26
    for ln in [b.APPROVE[:b.APPROVE.index('Reply')].strip(), b.APPROVE[b.APPROVE.index('Reply'):]]:
        d.text((90, y), ln, font=Fnt(24, 500), fill=INK); y += 42
    assert y < H - 130, y
    b.footer(sh, W, H, 'Screen colours are approximate. Real foil catches the light and changes as you tilt the card.')
    return sh


def pad(im, H=H_ALL, color=None):
    if im.height == H: return im
    out = Image.new('RGB', (im.width, H), color or im.getpixel((5, 5))); out.paste(im.crop((0, 0, im.width, min(im.height, H - 130))), (0, 0))
    # move footer band to the bottom
    out.paste(im.crop((0, im.height - 130, im.width, im.height)), (0, H - 130)); return out


if __name__ == '__main__':
    sc = json.load(open(os.path.join(O, '_selfcheck.json')))
    FRimg = b.card_img(os.path.join(O, b.FILES['FRONT_foil']), os.path.join(O, b.FILES['FRONT_emboss']), seed=3)
    BKimgs = {k: b.card_img(os.path.join(O, b.FILES[f'{k}_foil']), None, dpi=450, seed=7 + i) for i, (k, *_) in enumerate(b.PEOPLE)}
    p1 = page1(FRimg, BKimgs['DON-THOMAS']); p2 = b.page2(BKimgs, FRimg); p3 = pad(b.page3(sc))
    print('sizes', p1.size, p2.size, p3.size)
    for i, im in enumerate((p1, p2, p3), 1): im.save(os.path.join(O, f'{P}proof_{V}_p{i}.jpg'), quality=92)
    p1.save(os.path.join(O, f'{P}proof_{V}.pdf'), save_all=True, append_images=[p2, p3], resolution=200)
    p1.save(os.path.join(O, f'{P}proof_{V}_customer.pdf'), save_all=True, append_images=[p2], resolution=200)
