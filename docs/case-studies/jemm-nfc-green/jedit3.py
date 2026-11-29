"""Jemm round 22b: Ex Machina lens (DP Rob Hardy) re-render. 16:9 case-study film, cut to the score (riser peaks 24.0 s, resolve ~36 s)."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/jm3'); E = 'ed'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1920, 1080, 24
FD = '/tmp/vid/fonts/'
KY, AIRM, MONO = FD + 'kyoto-light-pey1BWq.ttf', FD + 'air-medium.ttf', FD + 'air-mono-regular.ttf'
INK, MINT, PANEL = (244, 246, 245), (71, 215, 172), (12, 14, 14)
run = lambda *a: subprocess.run(a, check=True)
# cool, low-contrast filmic grade: lifted blacks, slight teal shadows, fine grain, soft vignette
GRADE = ("eq=contrast=0.98:saturation=0.94,curves=r='0/0.035 0.5/0.49 1/0.975':g='0/0.04 0.5/0.5 1/0.98':b='0/0.05 0.5/0.51 1/0.97',"
         "noise=alls=4:allf=t+u,vignette=PI/6,format=yuv420p")
OUT = sys.argv[1] if len(sys.argv) > 1 else 'jemm_exm_16x9_v1.mp4'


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


def card(path, kicker, head, spec, x=84, y=78, maxw=760, hs=60, center=False, cw=W, ch=H):
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    fk = ImageFont.truetype(MONO, 28); fh = ImageFont.truetype(KY, hs); fs = ImageFont.truetype(AIRM, 34)
    hl = wrap(probe, head, fh, maxw); sl = wrap(probe, spec, fs, maxw) if spec else []
    kw = sum(probe.textlength(c, font=fk) + 5 for c in kicker) if kicker else 0
    tw = max([kw] + [probe.textlength(l, font=fh) for l in hl] + [probe.textlength(l, font=fs) for l in sl])
    pad = 42
    h = pad + (54 if kicker else 0) + len(hl) * int(hs * 1.18) + (22 + len(sl) * 46 if sl else 0) + pad - 8
    w = int(tw + 2 * pad)
    if center: x = (cw - w) // 2
    img = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    sh = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 4, y + 10, x + w + 4, y + h + 10), fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rectangle((x, y, x + w, y + h), fill=PANEL + (226,))
    d.rectangle((x + 9, y + 9, x + w - 9, y + h - 9), outline=MINT + (200,), width=2)
    yy = y + pad
    if kicker:
        spaced(d, x + pad, yy, kicker, fk, 5, MINT + (255,)); yy += 54
    for ln in hl:
        d.text((x + pad, yy), ln, font=fh, fill=INK + (255,)); yy += int(hs * 1.18)
    if sl:
        yy += 22
        for ln in sl:
            d.text((x + pad, yy), ln, font=fs, fill=(196, 204, 200, 255)); yy += 46
    img.save(path)


def overlay(base_args, base_vf, n, dur, sup, ckw):
    out = f'{E}/{n}.mp4'
    if not sup:
        run('ffmpeg', '-v', 'error', '-y', *base_args, '-vf', base_vf + f',trim=duration={dur}', '-an', '-c:v', 'libx264', '-crf', '14', '-r', str(FPS), out); return out
    k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
    fc = f"[0:v]{base_vf}[b];[1:v]format=rgba,fade=in:st={t0}:d=0.5:alpha=1,fade=out:st={t1 - 0.5:.2f}:d=0.5:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur},format=yuv420p[v]"
    run('ffmpeg', '-v', 'error', '-y', *base_args, '-loop', '1', '-t', str(dur), '-i', png, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '14', '-r', str(FPS), out)
    return out


def clip(n, src, a, b, dur, sup, ckw=None):
    vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)*{dur / (b - a):.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},{GRADE}"
    return overlay(['-i', src], vf, n, dur, sup, ckw)


def still(n, img, dur, sup, ckw=None, z0=1.0, z1=1.07, cx=0.5, cy=0.5):
    N = int(round(dur * FPS))
    vf = (f"scale=7680:4320:force_original_aspect_ratio=increase,crop=7680:4320,"
          f"zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={N}:s={W}x{H}:fps={FPS},{GRADE}")
    return overlay(['-loop', '1', '-framerate', str(FPS), '-t', str(dur), '-i', img], vf, n, dur, sup, ckw)


if __name__ == '__main__':
    segs = []
    # 0.0–5.0 hero
    segs.append(clip('s0', 'clips/c1.mp4', 0.0, 5.0, 5.0,
                     ('CASE STUDY · JEMM', 'Neon green, on black plastic.', 'NFC business cards for an AI company.', 0.6, 4.9), dict(x=96, y=80, maxw=900, hs=72)))
    # 5.0–10.5 the first run
    segs.append(clip('s1', 'clips/c2.mp4', 0.0, 5.0, 5.5,
                     ('01 / THE FIRST RUN', 'UV print couldn’t reach their green.', 'Their paper cards glowed. On black PVC, a green built from CMYK dots went flat.', 0.3, 5.4), dict(x=96, y=760, maxw=1100, hs=56)))
    # 10.5–15.5 the match
    segs.append(clip('s2', 'clips/c3.mp4', 0.0, 5.0, 5.0,
                     ('02 / THE MATCH', 'Matched by eye to PANTONE 3385 C.', 'A neon spot ink mixed to the chip, not built from dots.', 0.3, 4.9), dict(x=96, y=80, maxw=820, hs=58)))
    # 15.5–20.0 the real proof
    segs.append(still('s3', 'ref/austin_swatch2.jpg', 4.5,
                      ('THE PROOF · REAL PHOTO', 'The printed sheet, checked against the chip.', None, 0.3, 4.4),
                      dict(x=96, y=760, maxw=1000, hs=56), z0=1.0, z1=1.06, cx=0.4, cy=0.5))
    # 20.0–24.0 the press (riser builds; cut on the 24.0 s hit)
    segs.append(clip('s4', 'clips/c4c.mp4', 0.0, 5.0, 4.0,
                     ('03 / THE PRESS', 'Screen printed, one spot colour at a time.', 'Black first, then the neon green straight onto white-core PVC.', 0.3, 3.95), dict(x=96, y=80, maxw=820, hs=56)))
    # 24.0–28.5 squeegee macro on the hit, no super
    segs.append(clip('s5', 'clips/c5.mp4', 0.0, 5.0, 4.5, None))
    # 28.5–33.5 the tap
    segs.append(clip('s6', 'clips/c6.mp4', 0.0, 5.0, 5.0,
                     ('04 / THE TAP', 'NFC inside every card.', 'One tap opens their link. Rewritable any time.', 0.3, 4.9), dict(x=96, y=80, maxw=760, hs=60)))
    # 33.5–38.0 outro on the hero, softened under the closing card
    o = f'{E}/s7_sup.png'
    card(o, 'PEPPERMINT × JEMM', 'A green that shows up on black.',
         'Card, press and tap scenes made with AI. The proof photo is real.', y=380, maxw=1300, hs=70, center=True)
    D7 = 4.5
    fc = (f"[0:v]trim=1.5:5,setpts=(PTS-STARTPTS)*{D7/3.5:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},split[a][b];"
          f"[a]{GRADE}[sharp];[b]gblur=sigma=24,eq=brightness=-0.08:saturation=0.85,format=rgba,fade=in:st=0.6:d=0.8:alpha=1[blur];"
          f"[sharp][blur]overlay=0:0[v0];[1:v]format=rgba,fade=in:st=0.9:d=0.6:alpha=1[t];[v0][t]overlay=0:0:shortest=1,trim=duration={D7:.3f},format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', 'clips/c1.mp4', '-loop', '1', '-t', f'{D7:.3f}', '-i', o,
        '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '14', '-r', str(FPS), f'{E}/s7.mp4')
    segs.append(f'{E}/s7.mp4')
    end = f'{E}/end.mp4'
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_16x9.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=0.6,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '14', end)
    segs.append(end)
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4'], capture_output=True, text=True).stdout)
    print('video', dur)
    af = f"atrim=0:{dur},asetpts=PTS-STARTPTS,apad,atrim=0:{dur},afade=t=out:st={dur - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.8:level=disabled"
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'aud/m3.mp3', '-filter_complex', f'[1:a]{af}[a]', '-map', '0:v', '-map', '[a]',
        '-c:v', 'libx264', '-b:v', '5M', '-maxrate', '5.5M', '-bufsize', '10M', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
