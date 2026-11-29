"""Peppermint end card, new wordmark (Oct 2026): the asterisk swirl spins in, then lands as the dot of the i.
usage: python3 wm_end.py out.mp4 W H"""
import sys, io, re, subprocess, math
import cairosvg, numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
FPS, DUR = 24, 3.9
BG, CREAM = (8, 8, 8), '#F3EFE6'
src = open('/tmp/vid/logo/peppermint-wordmark.svg').read()
VX, VY, VW, VH = 0.0, 0.0, 1000.60, 186.28
# swirl bbox in wordmark units (from its transform): x 1000.03..1054.03, y -16.58..29.18
DOT_CX, DOT_CY, DOT_W = 799.63, 24.88, 54.0

word_svg = re.sub(r'<path fill="#FF4F5E".*?</path>', '', src, flags=re.S).replace('currentColor', CREAM)
landscape = W >= H
WW = int(W * (0.50 if landscape else 0.74))           # wordmark width on screen
k = WW / VW
word = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=word_svg.encode(), output_width=WW))).convert('RGBA')
wx, wy = (W - WW) // 2, int(H * (0.46 if landscape else 0.45)) - word.height // 2
dot_x, dot_y, dot_w = wx + (DOT_CX - VX) * k, wy + (DOT_CY - VY) * k, DOT_W * k

S = min(W, H)
big_w = int(S * 0.30)
swirl = Image.open(io.BytesIO(cairosvg.svg2png(url='/tmp/vid/logo/swirl.svg', output_width=big_w * 2))).convert('RGBA')
bb = swirl.getbbox(); swirl = swirl.crop(bb)                # tight to the ink
f = ImageFont.truetype('/tmp/vid/fonts/kyoto-light-italic.ttf', int(S * (0.046 if landscape else 0.05)))


def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def back_out(t, s=1.9):
    t = max(0.0, min(1.0, t)) - 1; return t * t * ((s + 1) * t + s) + 1


def paste_swirl(im, cx, cy, w, ang, alpha):
    h = w * swirl.height / swirl.width
    m = swirl.resize((max(1, int(w)), max(1, int(h))), Image.LANCZOS).rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1: m.putalpha(m.getchannel('A').point(lambda a: int(a * alpha)))
    im.paste(m, (int(round(cx - m.width / 2)), int(round(cy - m.height / 2))), m)


p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
T1, T2, T3 = 1.25, 2.15, 2.75          # spin ends, landing, tagline
for i in range(int(DUR * FPS)):
    t = i / FPS
    im = Image.new('RGBA', (W, H), BG + (255,))
    # wordmark rises in while the swirl travels
    a = ease((t - 1.05) / 0.6)
    if a > 0:
        L = word.copy(); L.putalpha(L.getchannel('A').point(lambda x: int(x * a)))
        im.alpha_composite(L, (wx, wy + int((1 - a) * S * 0.025)))
    if t < T1:   # 1) swirl spins in at centre
        u = t / T1
        paste_swirl(im, W / 2, H / 2, big_w * (0.55 + 0.45 * ease_out(u)), -200 * ease_out(u), min(1, t / 0.3))
    else:        # 2) arcs into the i and lands as its dot, with a little overshoot
        u = ease((t - T1) / (T2 - T1))
        sx, sy = W / 2 + (dot_x - W / 2) * u, H / 2 + (dot_y - H / 2) * u - math.sin(math.pi * u) * S * 0.10
        if t < T2:
            w = big_w + (dot_w - big_w) * u
            ang = -200 - 160 * u
        else:
            v = (t - T2) / 0.35
            w = dot_w * (1 + 0.22 * math.sin(math.pi * min(1, v)) * (1 - min(1, v)))
            ang = -360 + 12 * (1 - back_out(v))
        paste_swirl(im, sx, sy, w, ang, 1.0)
    if t > T3:
        d = ImageDraw.Draw(im); b = ease((t - T3) / 0.4)
        d.text((W // 2, wy + word.height + int(S * 0.035)), 'Very particular printing.', font=f,
               fill=(int(243 * b), int(239 * b), int(230 * b), 255), anchor='ma')
    p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
p.stdin.close(); p.wait()
print('done', OUT)
