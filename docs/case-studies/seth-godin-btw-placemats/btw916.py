"""BTW placemats 9:16 social cut (hook-first). Panel 1080x880 at y=560 over a blurred fill; house-font supers above."""
import subprocess, os, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/sg'; E = f'{D}/edit/v916'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1080, 1920, 24
FD = '/tmp/vid/fonts/'
F_KICK, F_HEAD, F_SPEC = FD + 'air-mono-regular-ClIo6c7t.ttf', FD + 'air-medium-CkpJ3KbY.ttf', FD + 'kyoto-light-italic.ttf'
CREAM = (243, 239, 230)
run = lambda *a: subprocess.run(a, check=True)
src = open(f'{D}/tools/btwedit2.py').read()
GRADE = eval('(' + re.search(r'GRADE = \((.*?)\)\n', src, re.S).group(1) + ')')
PY, PH, CW = 560, 880, 1320

def tw(d, t, f, sp=0): return sum(d.textlength(c, font=f) + sp for c in t) - sp if sp else d.textlength(t, font=f)
def spaced(d, x, y, t, f, sp, fill):
    for c in t: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp
def wrap(d, t, f, maxw):
    lines, cur = [], ''
    for w_ in t.split():
        nxt = (cur + ' ' + w_).strip()
        if d.textlength(nxt, font=f) <= maxw: cur = nxt
        else: lines.append(cur); cur = w_
    return lines + [cur]

def card(path, kicker, head, spec, hs=62):
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    fk = ImageFont.truetype(F_KICK, 26); fh = ImageFont.truetype(F_HEAD, hs); fs = ImageFont.truetype(F_SPEC, 42)
    blocks = []
    if kicker: blocks.append(('k', [kicker], fk, 50))
    if head: blocks.append(('h', wrap(d, head, fh, 940), fh, int(hs * 1.2)))
    if spec: blocks.append(('s', wrap(d, spec, fs, 920), fs, 56))
    total = sum(len(b[1]) * b[3] for b in blocks) + (10 if spec else 0)
    yy = PY - 60 - total
    for kind, lines, f, lh in blocks:
        if kind == 's': yy += 10
        for ln in lines:
            if kind == 'k': spaced(d, (W - tw(d, ln, f, 6)) // 2, yy, ln, f, 6, CREAM + (215,))
            else: d.text(((W - d.textlength(ln, font=f)) // 2, yy), ln, font=f, fill=CREAM + (255,))
            yy += lh
    a = txt.split()[3]
    sh = Image.new('RGBA', (W, H), (8, 6, 4, 0)); sh.putalpha(a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(200, int(v * 2))))
    Image.alpha_composite(sh, txt).save(path)

def seg(n, clip, a, dur, sup, cx=960, speed=1.0, reverse=False):
    out = f'{E}/{n}.mp4'; srcdur = dur * speed
    x0 = int(min(max(cx - CW / 2, 0), 1920 - CW))
    rv = 'reverse,' if reverse else ''
    base = (f"[0:v]{rv}trim=start={a}:duration={srcdur},setpts=(PTS-STARTPTS)/{speed},fps={FPS},"
            f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,{GRADE},split[f][p];")
    fc = base + (f"[f]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.20:saturation=0.85[bg];"
                 f"[p]crop={CW}:1076:{x0}:2,scale={W}:{PH}[pn];[bg][pn]overlay=0:{PY}[b]")
    k, h, s = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s)
    fc += (f";[1:v]format=rgba,fade=in:st=0.15:d=0.3:alpha=1,fade=out:st={dur - 0.35:.2f}:d=0.3:alpha=1[t];"
           f"[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', clip, '-loop', '1', '-t', f'{dur:.3f}', '-i', png, '-filter_complex', fc,
        '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-r', str(FPS), out)
    return out

C = f'{D}/clips'
segs = [
    seg('s0', f'{C}/v18.mp4', 0.0, 2.8, ('BY THE WAY BAKERY  ×  PEPPERMINT', 'Seth Godin ordered 250 placemats.', 'For his wife, Helene.'), cx=980),
    seg('s1', f'{C}/v11.mp4', 0.0, 4.0, (None, 'No ink. No printing.', 'Just paper, cut to one shape.'), cx=760),
    seg('s2', f'{C}/diecut_v2.mp4', 0.2, 4.2, (None, '15.5 × 21 inches.', 'Die-cut to the exact file Seth sent.'), cx=960),
    seg('s3', f'{C}/v12.mp4', 0.2, 4.6, ('NEENAH ASTROBRIGHTS', 'Five colours. Fifty of each.', 'Eclipse Black · Blast-Off Blue · Gamma Green · Venus Violet · Orbit Orange'), cx=1150),
    seg('s4', f'{C}/v14.mp4', 0.0, 4.2, ('HELENE GODIN', 'Twenty-two years a lawyer.', 'A baker since 2011.'), cx=1180),
    seg('s5', f'{C}/v15.mp4', 0.3, 4.0, ('BY THE WAY BAKERY', 'Gluten-free. Dairy-free. Kosher.', 'Everything from scratch.'), cx=820),
    seg('s6', f'{C}/v16.mp4', 0.0, 5.0, (None, '“…bring more people to the table – literally.”', '— Helene Godin'), cx=760, speed=0.8),
    seg('s7', f'{C}/v17r.mp4', 0.2, 3.6, ('BY THE WAY BAKERY', 'Hastings-on-Hudson · Upper West Side · Upper East Side · Greenwich', None), cx=760),
    seg('s8', f'{C}/v18.mp4', 1.4, 3.6, (None, 'Made for Helene. Ordered by Seth.', 'Cut by Peppermint.'), cx=1000),
]
run('ffmpeg', '-v', 'error', '-y', '-i', f'{D}/edit/end_9x16.mp4', '-vf', f'scale={W}:{H},fps={FPS},format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '16', f'{E}/end.mp4')
segs.append(f'{E}/end.mp4')
with open(f'{E}/list.txt', 'w') as f:
    for s in segs: f.write(f"file '{s}'\n")
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', f'{E}/silent.mp4')
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4']).decode())
run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', f'{D}/music/m2.mp3', '-filter_complex',
    f"[1:a]atrim=0:{dur},afade=t=in:st=0:d=0.3,afade=t=out:st={dur - 2.5}:d=2.5,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-b:v', '5M', '-maxrate', '6M', '-bufsize', '10M', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
    '-t', f'{dur}', '-movflags', '+faststart', f'{D}/out/btw_placemats_9x16_v1.mp4')
print('done', dur)
