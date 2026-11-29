"""Gmund hemp filter-tip card: 16:9 homage film (lens: The Big Lebowski, DP Roger Deakins; Austin's pick).
Warm amber grade, teal-leaning shadows, halation, grain. Cut to vo_w2 word timings (VO starts at 1.5 s), score m3 offset so its lift lands on the payoff."""
import subprocess, os, sys
sys.path.insert(0, '/tmp/jm3')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/leb'); E = 'ed'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1920, 1080, 24
FD = '/tmp/vid/fonts/'
KY, AIRM, MONO = FD + 'kyoto-light-pey1BWq.ttf', FD + 'air-medium.ttf', FD + 'air-mono-regular.ttf'
INK, MINT, PANEL = (246, 240, 228), (71, 215, 172), (20, 14, 10)
run = lambda *a: subprocess.run(a, check=True)
VO0 = 1.5          # VO start in film time
MUS_OFF = 6.0      # music offset into m3
OUT = sys.argv[1] if len(sys.argv) > 1 else 'gmund_hemp_16x9_v1.mp4'

# warm 35mm: amber highs, teal-leaning lifted shadows, soft halation, grain, vignette
GRADE = ("curves=r='0/0.03 0.5/0.53 1/0.98':g='0/0.04 0.5/0.49 1/0.95':b='0/0.06 0.5/0.43 1/0.86',eq=contrast=1.03:saturation=1.04,format=gbrp,"
         "split[g1][g2];[g2]curves=all='0/0 0.72/0 1/1',gblur=sigma=14,colorchannelmixer=rr=1:gg=0.5:bb=0.22[hal];"
         "[g1][hal]blend=all_mode=screen:all_opacity=0.28,noise=alls=7:allf=t+u,vignette=PI/5,format=yuv420p")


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


def card(path, kicker, head, spec, x=96, y=80, maxw=900, hs=60, center=False):
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    fk = ImageFont.truetype(MONO, 28); fh = ImageFont.truetype(KY, hs); fs = ImageFont.truetype(AIRM, 34)
    hl = wrap(probe, head, fh, maxw) if head else []; sl = wrap(probe, spec, fs, maxw) if spec else []
    kw = sum(probe.textlength(c, font=fk) + 5 for c in kicker) if kicker else 0
    tw = max([kw] + [probe.textlength(l, font=fh) for l in hl] + [probe.textlength(l, font=fs) for l in sl])
    pad = 42
    h = pad + (54 if kicker else 0) + len(hl) * int(hs * 1.18) + ((22 if hl else 0) + len(sl) * 46 if sl else 0) + pad - 8
    w = int(tw + 2 * pad)
    if center: x = (W - w) // 2
    if y < 0: y = H + y - h
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 4, y + 10, x + w + 4, y + h + 10), fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(img)
    d.rectangle((x, y, x + w, y + h), fill=PANEL + (222,))
    d.rectangle((x + 9, y + 9, x + w - 9, y + h - 9), outline=MINT + (200,), width=2)
    yy = y + pad
    if kicker:
        spaced(d, x + pad, yy, kicker, fk, 5, MINT + (255,)); yy += 54
    for ln in hl:
        d.text((x + pad, yy), ln, font=fh, fill=INK + (255,)); yy += int(hs * 1.18)
    if sl:
        if hl: yy += 22
        for ln in sl:
            d.text((x + pad, yy), ln, font=fs, fill=(214, 204, 188, 255)); yy += 46
    img.save(path)


def render(base_args, base_vf, n, dur, sup, ckw):
    out = f'{E}/{n}.mp4'
    fc = f"[0:v]{base_vf},{GRADE}[b]"
    args = list(base_args)
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
        fc += f";[1:v]format=rgba,fade=in:st={t0}:d=0.4:alpha=1,fade=out:st={t1 - 0.4:.2f}:d=0.4:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        fc += f";[b]trim=duration={dur:.3f},format=yuv420p[v]"
    run('ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '15', '-r', str(FPS), out)
    return out


def clip(n, src, a, b, dur, sup=None, ckw=None):
    vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)*{dur / (b - a):.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
    return render(['-i', src], vf, n, dur, sup, ckw)


def still(n, img, dur, sup=None, ckw=None, z0=1.0, z1=1.06, cx=0.5, cy=0.5):
    N = int(round(dur * FPS))
    vf = (f"scale=7680:4320:force_original_aspect_ratio=increase,crop=7680:4320,"
          f"zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={N}:s={W}x{H}:fps={FPS}")
    return render(['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.3f}', '-i', img], vf, n, dur, sup, ckw)


if __name__ == '__main__':
    T = [0.0, 3.2, 9.9, 13.9, 16.4, 18.3, 20.2, 26.2, 31.6]   # cut points
    d = lambda i: round(T[i + 1] - T[i], 3)
    segs = []
    segs.append(clip('s0', 'clips/c7.mp4', 0.0, 3.2, d(0),
                     ('CASE STUDY · 2020', 'The filter-tip business card.', None, 0.5, d(0)), dict(maxw=1000, hs=68)))
    segs.append(clip('s1', 'clips/c1.mp4', 0.0, 5.0, d(1)))
    segs.append(clip('s2', 'clips/c2.mp4', 0.0, 5.0, d(2),
                     ('THE PAPER', 'Gmund Bio Cycle Cannabis', 'Hemp-fibre laid paper from Gmund, Bavaria · 300 gsm · seven perforated lines', 0.2, d(2)),
                     dict(y=-80, maxw=1050, hs=56)))
    segs.append(clip('s3', 'clips/c4.mp4', 1.6, 4.6, d(3), ('STEP 1', 'Tear off the edge.', None, 0.1, d(3)), dict(y=-80, maxw=700, hs=50)))
    segs.append(still('s4', 'kf/k5b.png', d(4), ('STEP 2', 'Wrap it round a pencil.', None, 0.1, d(4)), dict(y=-80, maxw=800, hs=50), z0=1.0, z1=1.08, cx=0.35, cy=0.4))
    segs.append(still('s5', 'kf/k6b.png', d(5), ('STEP 3', 'Use it as a filter tip.', 'Soy-based inks on uncoated hemp-fibre paper.', 0.1, d(5)), dict(y=-80, maxw=820, hs=50), z0=1.04, z1=1.12, cx=0.33, cy=0.55))
    segs.append(still('s6', 'kf/k3.png', d(6), None, None, z0=1.0, z1=1.14, cx=0.5, cy=0.62))
    # closing: wide room tail, softened under the closing card
    o = f'{E}/s7_sup.png'
    card(o, 'PEPPERMINT', 'Slow afternoons. Serious paper.',
         'The card is real, printed in 2020. Scenes made with AI. An unofficial homage, not affiliated with any film.',
         y=360, maxw=1300, hs=70, center=True)
    D7 = d(7)
    fc = (f"[0:v]trim=1.6:5,setpts=(PTS-STARTPTS)*{D7 / 3.4:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},{GRADE}[g];"
          f"[g]split[a][b];[b]gblur=sigma=22,eq=brightness=-0.08:saturation=0.85,format=rgba,fade=in:st=0.5:d=0.8:alpha=1[blur];"
          f"[a][blur]overlay=0:0[v0];[1:v]format=rgba,fade=in:st=0.7:d=0.6:alpha=1[t];[v0][t]overlay=0:0:shortest=1,trim=duration={D7:.3f},format=yuv420p[v]")
    run('ffmpeg', '-v', 'error', '-y', '-i', 'clips/c7.mp4', '-loop', '1', '-t', f'{D7:.3f}', '-i', o,
        '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '15', '-r', str(FPS), f'{E}/s7.mp4')
    segs.append(f'{E}/s7.mp4')
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_16x9.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=0.4,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '15', f'{E}/end.mp4')
    segs.append(f'{E}/end.mp4')
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4'], capture_output=True, text=True).stdout)
    print('video', dur)
    ms = int(VO0 * 1000)
    fc = (f"[1:a]aresample=48000,adelay={ms}|{ms},apad,atrim=0:{dur:.3f},loudnorm=I=-16:TP=-2,asplit[vo][sc];"
          f"[2:a]aresample=48000,atrim={MUS_OFF}:{MUS_OFF + dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.6,apad,atrim=0:{dur:.3f},"
          f"afade=t=out:st={dur - 2.0:.2f}:d=2.0,volume=0.55[mu];"
          f"[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[duck];"
          f"[duck][vo]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled[a]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'aud/vo_w2.mp3', '-i', 'aud/m3.mp3', '-filter_complex', fc,
        '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-b:v', '6M', '-maxrate', '7M', '-bufsize', '12M',
        '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
