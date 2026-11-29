"""Jemm round 22b: 9:16 social cut, Ex Machina lens. Music offset so the riser hit (24.0 s in the score) lands on the squeegee macro."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/jm3'); E = 'v9'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1080, 1920, 24
FD = '/tmp/vid/fonts/'
KY, AIRM, MONO = FD + 'kyoto-light-pey1BWq.ttf', FD + 'air-medium.ttf', FD + 'air-mono-regular.ttf'
INK, MINT, PANEL = (244, 246, 245), (71, 215, 172), (12, 14, 14)
run = lambda *a: subprocess.run(a, check=True)
GRADE = ("eq=contrast=0.98:saturation=0.94,curves=r='0/0.035 0.5/0.49 1/0.975':g='0/0.04 0.5/0.5 1/0.98':b='0/0.05 0.5/0.51 1/0.97',"
         "noise=alls=4:allf=t+u,vignette=PI/6,format=yuv420p")
PY0 = 600


def spaced(d, x, y, t, f, sp, fill):
    for c in t:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp


def wrap(d, t, f, maxw):
    words, lines, cur = t.split(), [], ''
    for w in words:
        nxt = (cur + ' ' + w).strip()
        if d.textlength(nxt, font=f) <= maxw: cur = nxt
        else: lines.append(cur); cur = w
    lines.append(cur); return lines


def card(path, kicker, head, spec, y=120, maxw=900, hs=64):
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    fk = ImageFont.truetype(MONO, 28); fh = ImageFont.truetype(KY, hs); fs = ImageFont.truetype(AIRM, 36)
    hl = wrap(probe, head, fh, maxw); sl = wrap(probe, spec, fs, maxw) if spec else []
    kw = sum(probe.textlength(c, font=fk) + 5 for c in kicker) if kicker else 0
    tw = max([kw] + [probe.textlength(l, font=fh) for l in hl] + [probe.textlength(l, font=fs) for l in sl])
    pad = 42
    h = pad + (54 if kicker else 0) + len(hl) * int(hs * 1.18) + (22 + len(sl) * 48 if sl else 0) + pad - 8
    w = int(tw + 2 * pad); x = (W - w) // 2
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 4, y + 10, x + w + 4, y + h + 10), fill=(0, 0, 0, 120))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rectangle((x, y, x + w, y + h), fill=PANEL + (232,))
    d.rectangle((x + 9, y + 9, x + w - 9, y + h - 9), outline=MINT + (200,), width=2)
    yy = y + pad
    if kicker:
        spaced(d, x + pad, yy, kicker, fk, 5, MINT + (255,)); yy += 54
    for ln in hl:
        d.text((x + pad, yy), ln, font=fh, fill=INK + (255,)); yy += int(hs * 1.18)
    for i, ln in enumerate(sl):
        if i == 0: yy += 22
        d.text((x + pad, yy), ln, font=fs, fill=(196, 204, 200, 255)); yy += 48
    img.save(path)


def base_vf(a, b, speed, cx, cw):
    ph = 1000 if cw <= 1162 else int(round(W * 1076 / cw / 2) * 2)
    py = PY0 + (1000 - ph) // 2
    return (f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{speed:.4f},fps={FPS},split[f][p];"
            f"[f]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.10:saturation=0.85[bg];"
            f"[p]crop={cw}:1076:{cx}-{cw}/2:0,scale={W}:{ph}:force_original_aspect_ratio=increase,crop={W}:{ph}[pn];"
            f"[pn]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1,min(Y,{ph}-Y)/50)'[pa];"
            f"[bg][pa]overlay=0:{py},{GRADE}[base]")


def finish(n, fc, inputs, dur, sup):
    out = f'{E}/{n}.mp4'
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}.png'; card(png, k, h, s)
        fin = '' if t0 == 0 else f"fade=in:st={t0}:d=0.3:alpha=1,"
        fout = '' if t1 >= dur else f"fade=out:st={t1 - 0.3:.2f}:d=0.3:alpha=1,"
        fc += f";[1:v]format=rgba,{fin}{fout}format=rgba[t];[base][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        inputs = inputs + ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        fc += f";[base]trim=duration={dur:.3f},format=yuv420p[v]"
    run('ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '15', '-r', str(FPS), out)
    return out


def shot(n, src, a, b, dur, cx, cw, sup):
    return finish(n, base_vf(a, b, dur / (b - a), cx, cw), ['-i', src], dur, sup)


def photo(n, img, dur, sup, y0=0.25, y1=0.55):
    fc = (f"[0:v]scale={W}:-2,crop={W}:{H}:0:'(ih-{H})*({y0}+({y1}-{y0})*t/{dur:.3f})',fps={FPS},{GRADE}[base]")
    return finish(n, fc, ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.3f}', '-i', img], dur, sup)


AI = 'Card, press and tap scenes made with AI. The proof photo is real.'
segs = [
    shot('a0', 'clips/c2.mp4', 0.0, 5.0, 4.4, 960, 1500,
         ('CASE STUDY · JEMM', 'Their neon green went flat on black plastic.', 'UV print builds colour from CMYK dots. This green lives outside them.', 0, 4.35)),
    shot('a1', 'clips/c3.mp4', 0.0, 5.0, 4.2, 1150, 1162,
         ('01 / THE MATCH', 'Matched by eye to PANTONE 3385 C.', 'Mixed as a neon spot ink, not built from dots.', 0.15, 4.1)),
    photo('a2', 'ref/austin_swatch1.jpg', 4.0,
          ('THE PROOF · REAL PHOTO', 'The printed sheet against the chips.', None, 0.15, 3.9), y0=0.30, y1=0.55),
    shot('a3', 'clips/c4c.mp4', 0.0, 5.0, 4.2, 960, 1500,
         ('02 / THE PRESS', 'Screen printed, one spot colour at a time.', 'Black first, then the green on white-core PVC.', 0.15, 4.1)),
    shot('a4', 'clips/c5.mp4', 0.0, 5.0, 4.0, 1000, 1162, None),
    shot('a5', 'clips/c6.mp4', 0.0, 5.0, 4.6, 960, 1300,
         ('03 / THE TAP', 'NFC inside every card.', 'One tap opens their link. Rewritable any time.', 0.15, 4.5)),
    shot('a6', 'clips/c1.mp4', 1.0, 5.0, 4.6, 960, 1500,
         ('PEPPERMINT × JEMM', 'A green that shows up on black.', AI, 0.15, 4.6)),
]
HIT_FILM = 4.4 + 4.2 + 4.0 + 4.2          # squeegee starts here
OFF = 24.0 - HIT_FILM                      # music offset so the riser peak lands on the cut
run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_9x16.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=0.5,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '15', f'{E}/end.mp4')
segs.append(f'{E}/end.mp4')
with open(f'{E}/list.txt', 'w') as f:
    for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4'], capture_output=True, text=True).stdout)
print('video', dur, 'music offset', OFF)
af = (f"atrim={OFF:.3f}:{OFF + dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.4,apad,atrim=0:{dur},"
      f"afade=t=out:st={dur - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.8:level=disabled")
run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'aud/m3.mp3', '-filter_complex', f'[1:a]{af}[a]', '-map', '0:v', '-map', '[a]',
    '-c:v', 'libx264', '-b:v', '6M', '-maxrate', '7M', '-bufsize', '12M', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', 'jemm_exm_9x16_v1.mp4')
print('done')
