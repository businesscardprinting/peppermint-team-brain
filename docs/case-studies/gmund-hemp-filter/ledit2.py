"""Gmund hemp filter-tip card, v2 (Lebowski lens, rebuilt from Austin's 99 reference stills).
Changes vs v1: naturalistic bright 90s 35mm look (no amber crush), real-film sets (Venice bungalow + high-key bowling alley),
new tear shot (top icon strip peeled slowly left to right), captions styled for the film (warm off-white serif, no panel),
VO lines re-spaced so the tear and roll get time."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/leb2'); E = 'ed'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1920, 1080, 24
FD = '/tmp/vid/fonts/'
SERIF, SERIF_I, JOS = FD + 'kyoto-regular.ttf', FD + 'kyoto-light-italic.ttf', FD + 'josefin.ttf'
WARM = (244, 236, 218)
run = lambda *a: subprocess.run(a, check=True)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'gmund_hemp_16x9_v2.mp4'
# gentle 35mm: slight warm mids, soft highlight roll-off, light halation, fine grain, soft vignette
GRADE = ("curves=r='0/0.02 0.5/0.51 1/0.98':g='0/0.02 0.5/0.5 1/0.97':b='0/0.03 0.5/0.47 1/0.94',eq=contrast=1.02:saturation=1.03,format=gbrp,"
         "split[g1][g2];[g2]curves=all='0/0 0.8/0 1/1',gblur=sigma=12,colorchannelmixer=rr=1:gg=0.55:bb=0.3[hal];"
         "[g1][hal]blend=all_mode=screen:all_opacity=0.16,noise=alls=6:allf=t+u,vignette=PI/7,format=yuv420p")


def card(path, kicker, head, spec, x=100, y=-90, hs=58, center=False, maxw=1250):
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    fk = ImageFont.truetype(JOS, 26); fh = ImageFont.truetype(SERIF, hs); fs = ImageFont.truetype(SERIF_I, 34)
    lines = []
    if kicker: lines.append(('k', kicker, fk, 40))
    if head: lines.append(('h', head, fh, int(hs * 1.2)))
    if spec:
        cur = ''
        for w_ in spec.split():
            nxt = (cur + ' ' + w_).strip()
            if probe.textlength(nxt, font=fs) <= maxw: cur = nxt
            else: lines.append(('s', cur, fs, 44)); cur = w_
        lines.append(('s', cur, fs, 44))
    th = sum(l[3] for l in lines)
    if y < 0: y = H + y - th
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    yy = y
    for kind, t, f, lh in lines:
        sp = 6 if kind == 'k' else 0
        tw = sum(d.textlength(c, font=f) + sp for c in t) if sp else d.textlength(t, font=f)
        xx = (W - tw) // 2 if center else x
        if sp:
            for c in t:
                d.text((xx, yy), c, font=f, fill=WARM + (235,)); xx += d.textlength(c, font=f) + sp
        else:
            d.text((xx, yy), t, font=f, fill=WARM + (255,))
        yy += lh
    a = txt.split()[3]
    sh = Image.new('RGBA', (W, H), (20, 12, 6, 0)); sh.putalpha(a.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(210, int(v * 2.0))))
    Image.alpha_composite(sh, txt).save(path)


def seg(n, src, a, b, dur, sup=None, ckw=None, blur_out=False, still=False):
    out = f'{E}/{n}.mp4'
    if still:
        N = int(round(dur * FPS))
        base = (f"[0:v]scale=7680:4320:force_original_aspect_ratio=increase,crop=7680:4320,"
                f"zoompan=z='1.0+0.06*on/{N}':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*0.5':d={N}:s={W}x{H}:fps={FPS},{GRADE}[g]")
        args = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.3f}', '-i', src]
    else:
        base = f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{dur / (b - a):.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},{GRADE}[g]"
        args = ['-i', src]
    fc = base
    if blur_out:
        fc += ";[g]split[s1][s2];[s2]gblur=sigma=20,eq=brightness=-0.12:saturation=0.85,format=rgba,fade=in:st=0.5:d=0.9:alpha=1[bb];[s1][bb]overlay=0:0[b]"
    else:
        fc += ";[g]null[b]"
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
        fc += f";[1:v]format=rgba,fade=in:st={t0}:d=0.4:alpha=1,fade=out:st={t1 - 0.4:.2f}:d=0.4:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        fc += f";[b]trim=duration={dur:.3f},format=yuv420p[v]"
    run('ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '15', '-r', str(FPS), out)
    return out


if __name__ == '__main__':
    T = [0.0, 3.2, 9.9, 14.0, 19.5, 22.3, 25.3, 31.5, 37.5]
    d = lambda i: round(T[i + 1] - T[i], 3)
    ROLL = os.path.exists('clips/roll.mp4')
    segs = [
        seg('s0', 'clips/room.mp4', 0.0, 3.2, d(0), ('PEPPERMINT CASE STUDY · 2020', 'The filter-tip business card.', None, 0.4, d(0))),
        seg('s1', 'clips/table.mp4', 0.0, 5.0, d(1)),
        seg('s2', '/tmp/leb/clips/c2.mp4', 0.0, 5.0, d(2), ('THE PAPER', 'Gmund Bio Cycle Cannabis',
             'Hemp-fibre laid paper from Gmund, Bavaria · 300 gsm · seven perforated lines', 0.2, d(2))),
        seg('s3', 'clips/tear.mp4', 0.2, 5.9, d(3)),
        (seg('s4', 'clips/roll.mp4', 0.0, 4.0, d(4)) if ROLL else seg('s4', 'kf/r1.png', 0, 0, d(4), still=True)),
        seg('s5', 'clips/tip.mp4', 0.0, 4.0, d(5), (None, None, 'Soy-based inks on uncoated hemp-fibre paper.', 0.3, d(5))),
        seg('s6', 'clips/bowl.mp4', 0.0, 5.0, d(6)),
        seg('s7', 'clips/room.mp4', 1.0, 5.0, d(7), ('PEPPERMINT', 'Slow afternoons. Serious paper.',
             'The card is real, printed in 2020. Scenes made with AI. An unofficial homage, not affiliated with any film.', 0.8, d(7)),
            dict(center=True, y=380, hs=72, maxw=1400), blur_out=True),
    ]
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_16x9.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=0.4,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '15', f'{E}/end.mp4')
    segs.append(f'{E}/end.mp4')
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4'], capture_output=True, text=True).stdout)
    print('video', dur)
    # VO lines: (src_start, src_end, film_start)
    V = [(0.0, 8.0, 1.5), (8.4, 10.0, 10.0), (10.6, 12.6, 12.0), (13.05, 14.38, 14.6), (14.40, 15.95, 19.7), (15.98, 18.1, 22.5), (18.7, 24.3, 25.8), (24.9, 29.3, 32.0)]
    vparts, labels = [], []
    for i, (a, b, t) in enumerate(V):
        ms = int(t * 1000)
        vparts.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.05:.3f}:d=0.05,adelay={ms}|{ms}[v{i}]")
        labels.append(f'[v{i}]')
    MOFF = 6.0
    fc = (';'.join(vparts) + f";{''.join(labels)}amix=inputs={len(V)}:normalize=0,apad,atrim=0:{dur:.3f},loudnorm=I=-16:TP=-2,asplit[vo][sc];"
          f"[2:a]atrim={MOFF}:{MOFF + dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.6,apad,atrim=0:{dur:.3f},afade=t=out:st={dur - 2.0:.2f}:d=2.0,volume=0.55[mu];"
          f"[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[duck];"
          f"[duck][vo]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled[a]")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', '/tmp/leb/aud/vo_w2.mp3', '-i', '/tmp/leb/aud/m3.mp3', '-filter_complex', fc,
        '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-b:v', '6M', '-maxrate', '7M', '-bufsize', '12M',
        '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
