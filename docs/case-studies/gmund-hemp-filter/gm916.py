"""Round 23 Gmund hemp filter-tip card: 9:16 social cut of v3. Same timeline, VO and score (audio lifted from the 16:9 v3).
Image panel over a blurred fill of the same shot, warm serif supers above the panel (film's own caption style)."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/leb2'); E = 'ed9'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1080, 1920, 24
FD = '/tmp/vid/fonts/'
SERIF, SERIF_I, JOS = FD + 'kyoto-regular.ttf', FD + 'kyoto-light-italic.ttf', FD + 'josefin.ttf'
WARM = (244, 236, 218)
run = lambda *a: subprocess.run(a, check=True)
OUT = 'gmund_hemp_9x16_v1.mp4'
GRADE = ("curves=r='0/0.02 0.5/0.51 1/0.98':g='0/0.02 0.5/0.5 1/0.97':b='0/0.03 0.5/0.47 1/0.94',eq=contrast=1.02:saturation=1.03,format=gbrp,"
         "split[g1][g2];[g2]curves=all='0/0 0.8/0 1/1',gblur=sigma=12,colorchannelmixer=rr=1:gg=0.55:bb=0.3[hal];"
         "[g1][hal]blend=all_mode=screen:all_opacity=0.16,noise=alls=6:allf=t+u,vignette=PI/7,format=yuv420p")
PY, PH, CW = 560, 880, 1320


def spaced(d, x, y, t, f, sp, fill):
    for c in t:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp


def tw(d, t, f, sp=0):
    return sum(d.textlength(c, font=f) + sp for c in t) - sp if sp else d.textlength(t, font=f)


def wrap(d, t, f, maxw):
    lines, cur = [], ''
    for w_ in t.split():
        nxt = (cur + ' ' + w_).strip()
        if d.textlength(nxt, font=f) <= maxw: cur = nxt
        else: lines.append(cur); cur = w_
    return lines + [cur]


def card(path, kicker, head, spec, y=230, hs=78, foot=True):
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    fk = ImageFont.truetype(JOS, 28); fh = ImageFont.truetype(SERIF, hs); fs = ImageFont.truetype(SERIF_I, 40); ff = ImageFont.truetype(JOS, 23)
    yy = y
    if kicker:
        spaced(d, (W - tw(d, kicker, fk, 7)) // 2, yy, kicker, fk, 7, WARM + (235,)); yy += 54
    if head:
        for ln in wrap(d, head, fh, 960):
            d.text(((W - d.textlength(ln, font=fh)) // 2, yy), ln, font=fh, fill=WARM + (255,)); yy += int(hs * 1.15)
    if spec:
        yy += 6
        for ln in wrap(d, spec, fs, 920):
            d.text(((W - d.textlength(ln, font=fs)) // 2, yy), ln, font=fs, fill=WARM + (255,)); yy += 52
    if foot:
        t = 'REAL CARD, PRINTED 2020 · SCENES MADE WITH AI'
        spaced(d, (W - tw(d, t, ff, 5)) // 2, PY + PH + 34, t, ff, 5, WARM + (205,))
    a = txt.split()[3]
    sh = Image.new('RGBA', (W, H), (20, 12, 6, 0)); sh.putalpha(a.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(220, int(v * 2.2))))
    Image.alpha_composite(sh, txt).save(path)


def seg(n, src, a, b, dur, sup=None, cx=960, full=False, ckw=None):
    out = f'{E}/{n}.mp4'; speed = dur / (b - a)
    x0 = int(min(max(cx - CW / 2, 0), 1920 - CW))
    base = f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{speed:.4f},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},split[f][p];"
    if full:
        fc = base + f"[f]scale=-2:{H},crop={W}:{H},{GRADE},gblur=sigma=24,eq=brightness=-0.12[b];[p]nullsink"
    else:
        fc = base + (f"[f]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.18:saturation=0.85[bg];"
                     f"[p]crop={CW}:1076:{x0}:2,scale={W}:{PH},{GRADE}[pn];[bg][pn]overlay=0:{PY}[b]")
    args = ['-i', src]
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
        fc += f";[1:v]format=rgba,fade=in:st={t0}:d=0.3:alpha=1,fade=out:st={t1 - 0.3:.2f}:d=0.3:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        foot = f'{E}/foot.png'
        if not os.path.exists(foot): card(foot, None, None, None)
        fc += f";[1:v]format=rgba[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', foot]
    run('ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-r', str(FPS), out)
    return out


if __name__ == '__main__':
    T = [0.0, 3.2, 9.9, 14.0, 19.5, 22.3, 25.3, 31.5, 37.5]
    d = lambda i: round(T[i + 1] - T[i], 3)
    ROLL = os.path.exists('clips/roll.mp4')
    segs = [
        seg('s0', 'clips/room.mp4', 0.0, 3.2, d(0), ('PEPPERMINT CASE STUDY · 2020', 'The filter-tip business card.', None, 0.1, d(0))),
        seg('s1', 'fix/table_fix.mp4', 0.0, 5.0, d(1), (None, 'Tear off the edge. Roll it round a pencil.', None, 0.4, d(1)), cx=1230),
        seg('s2', '/tmp/leb/clips/c2.mp4', 0.0, 5.0, d(2), ('THE PAPER', 'Gmund Bio Cycle Cannabis',
             'Hemp-fibre laid paper from Gmund, Bavaria. 300 gsm, seven perforated lines.', 0.2, d(2))),
        seg('s3', 'fix/tear_v3.mp4', 0.05, 5.55, d(3), ('STEP 1', 'Tear off one strip.', None, 0.3, d(3)), cx=1060),
        seg('s4', 'clips/roll.mp4', 0.0, 4.0, d(4), ('STEP 2', 'Wrap it round a pencil.', None, 0.2, d(4)), cx=860),
        seg('s5', 'fix/tip_v3.mp4', 0.0, 4.0, d(5), ('STEP 3', 'A filter tip.', 'Soy-based inks on uncoated hemp-fibre paper.', 0.2, d(5)), cx=1000),
        seg('s6', 'clips/bowl.mp4', 0.0, 5.0, d(6), (None, 'A business card nobody throws away.', None, 0.5, d(6)), cx=1120),
        seg('s7', 'clips/room.mp4', 1.0, 5.0, d(7), ('PEPPERMINT', 'Slow afternoons. Serious paper.',
             'The card is real, printed in 2020. Scenes made with AI. An unofficial homage, not affiliated with any film.', 0.8, d(7)),
            full=True, ckw=dict(y=680, hs=92, foot=False)),
    ]
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_9x16.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=0.4,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '16', f'{E}/end.mp4')
    segs.append(f'{E}/end.mp4')
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'gmund_hemp_16x9_v3.mp4', '-map', '0:v', '-map', '1:a',
        '-c:v', 'libx264', '-b:v', '5M', '-maxrate', '6M', '-bufsize', '10M', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
