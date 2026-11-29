"""Procedural die-cut beat: a violet sheet, a fine cutting line traces the REAL die contour, the waste falls away.
usage: python3 diecut.py out.mp4"""
import sys, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; W, H, FPS, DUR = 1920, 1080, 24, 5.0
cols = json.load(open('/tmp/sg/ref/colors.json'))
die = cv2.imread('/tmp/sg/ref/die_mask.png', 0)
# die is portrait 1550x2116 (15.5x21.16 in @100dpi). Show it portrait, height 860px
sc = 860 / die.shape[0]; dw, dh = int(die.shape[1] * sc), 860
die_s = cv2.resize(die, (dw, dh), interpolation=cv2.INTER_AREA)
cs, _ = cv2.findContours((die_s > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cont = max(cs, key=cv2.contourArea)[:, 0, :].astype(float)
# start trace at the top finial (min y), go clockwise
i0 = int(np.argmin(cont[:, 1])); cont = np.roll(cont, -i0, axis=0)
ox, oy = (W - dw) // 2, (H - dh) // 2
cont += [ox, oy]
seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cont, axis=0), axis=1))]; L = seg[-1]
violet = tuple(cols['violet'])
rng = np.random.default_rng(3)
# paper texture: subtle smooth-sheet tooth
tex = rng.normal(0, 3.0, (H, W)).astype(np.float32); tex = cv2.GaussianBlur(tex, (0, 0), 1.2)
# background: dark walnut-ish warm umber with vignette
yy, xx = np.mgrid[0:H, 0:W]; vig = 1 - 0.55 * (((xx - W / 2) / (W / 1.3)) ** 2 + ((yy - H / 2) / (H / 1.1)) ** 2)
import os
BGIMG = os.environ.get('DIEBG')
if BGIMG:
    b = cv2.cvtColor(cv2.imread(BGIMG), cv2.COLOR_BGR2RGB); b = cv2.resize(b, (W, H)); b = cv2.GaussianBlur(b, (0, 0), 22)
    bg = (b.astype(np.float32) * 0.62) * vig[..., None]
else:
    bg = np.stack([34 * vig, 27 * vig, 22 * vig], -1).astype(np.float32)
# full uncut sheet (rectangle a bit larger than die)
rect = np.zeros((H, W), np.float32); m = 34
rect[oy - m:oy + dh + m, ox - m:ox + dw + m] = 1
diefull = np.zeros((H, W), np.float32); diefull[oy:oy + dh, ox:ox + dw] = die_s / 255.
light = np.clip(1.06 - 0.18 * (xx / W) - 0.10 * (yy / H), 0, 1.2)[..., None]  # key from upper left
def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
T_TRACE0, T_TRACE1, T_DROP0, T_DROP1 = 0.4, 2.6, 2.8, 4.0
vcol = np.array(violet, np.float32)
for f in range(int(DUR * FPS)):
    t = f / FPS
    img = bg.copy()
    u = ease((t - T_DROP0) / (T_DROP1 - T_DROP0))
    # waste ring = rect - die; it slides down and fades
    waste = np.clip(rect - diefull, 0, 1)
    if u > 0:
        Mx = np.float32([[1, 0, 0], [0, 1, u * 140]])
        waste = cv2.warpAffine(waste, Mx, (W, H)) * (1 - u)
    # shadows
    for msk, a, off in [(diefull, 0.55, 10), (waste, 0.45, 10)]:
        sh = cv2.GaussianBlur(np.roll(np.roll(msk, off, 0), off // 2, 1), (0, 0), 14)
        img *= (1 - a * sh)[..., None]
    for msk in [waste, diefull]:
        paper = (vcol[None, None, :] * light + tex[..., None]) 
        img = img * (1 - msk[..., None]) + paper * msk[..., None]
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    # cutting line trace (thin cream line with a bright head)
    tt = ease((t - T_TRACE0) / (T_TRACE1 - T_TRACE0))
    if tt > 0 and t < T_DROP0 + 0.3:
        k = np.searchsorted(seg, tt * L)
        pts = [tuple(map(float, q)) for q in cont[:max(2, k)]]
        d = ImageDraw.Draw(out, 'RGBA'); a = int(255 * (1 - ease((t - T_DROP0) / 0.3)))
        d.line(pts, fill=(250, 240, 225, int(a * 0.85)), width=2)
        if t < T_TRACE1:
            hx, hy = pts[-1]; d.ellipse((hx - 4, hy - 4, hx + 4, hy + 4), fill=(255, 250, 240, a))
    p.stdin.write(np.asarray(out).tobytes())
p.stdin.close(); p.wait(); print('done', OUT)
