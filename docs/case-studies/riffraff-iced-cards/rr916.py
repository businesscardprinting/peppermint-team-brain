"""Round 24 RiFF RAFF: 9:16 social cut. Same timeline and song as the approved 16:9 v1 (audio lifted from it).
Hook-first (the five cards in a row), image panel over a blurred icy fill, music-video supers above the panel."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/rr'); E = 'ed9'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1080, 1920, 24
FD = '/tmp/vid/fonts/'
BLK, JOS, AIRM = FD + 'unifraktur.ttf', FD + 'josefin.ttf', FD + 'air-medium.ttf'
ICE, WHITE = (194, 227, 246), (250, 252, 255)
run = lambda *a: subprocess.run(a, check=True)
OUT = 'riffraff_iced_cards_9x16_v1.mp4'
GRADE = ("eq=contrast=1.04:saturation=1.06,curves=r='0/0.01 0.5/0.48 1/0.98':g='0/0.02 0.5/0.5 1/0.99':b='0/0.05 0.5/0.54 1/1',format=gbrp,"
         "split[g1][g2];[g2]curves=all='0/0 0.75/0 1/1',gblur=sigma=18[bl];[g1][bl]blend=all_mode=screen:all_opacity=0.22,"
         "noise=alls=3:allf=t+u,format=yuv420p")
PY, PH = 560, 880          # panel top and height (1080 wide); crop 1320x1076 of the 16:9 source
CW = 1320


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


def card(path, kicker, head, spec, y=210, hs=96, foot=True):
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    fk = ImageFont.truetype(JOS, 30); fh = ImageFont.truetype(BLK, hs); fs = ImageFont.truetype(AIRM, 36); ff = ImageFont.truetype(JOS, 24)
    yy = y
    if kicker:
        spaced(d, (W - tw(d, kicker, fk, 7)) // 2, yy, kicker, fk, 7, (214, 236, 250, 255)); yy += 52
    if head:
        for ln in wrap(d, head, fh, 980):
            d.text(((W - d.textlength(ln, font=fh)) // 2, yy), ln, font=fh, fill=WHITE + (255,)); yy += int(hs * 1.08)
    if spec:
        yy += 8
        for ln in wrap(d, spec, fs, 940):
            d.text(((W - d.textlength(ln, font=fs)) // 2, yy), ln, font=fs, fill=WHITE + (255,)); yy += 48
    if foot:
        t = 'UNOFFICIAL DESIGN EXPLORATION · MADE WITH AI'
        spaced(d, (W - tw(d, t, ff, 5)) // 2, PY + PH + 34, t, ff, 5, (214, 236, 250, 215))
    a = txt.split()[3]
    shadow = Image.new('RGBA', (W, H), (8, 18, 34, 0)); shadow.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(235, int(v * 2.4))))
    glow = Image.new('RGBA', (W, H), ICE + (0,)); glow.putalpha(a.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.55)))
    Image.alpha_composite(Image.alpha_composite(shadow, glow), txt).save(path)


def seg(n, src, a, b, dur, sup=None, cx=980, full=False, ckw=None):
    out = f'{E}/{n}.mp4'; speed = dur / (b - a)
    x0 = int(min(max(cx - CW / 2, 0), 1920 - CW))
    base = f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{speed:.4f},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},split[f][p];"
    if full:   # closing card: the whole frame blurred behind the text
        fc = base + f"[f]scale=-2:{H},crop={W}:{H},{GRADE},gblur=sigma=26,eq=brightness=-0.12[b];[p]nullsink"
    else:
        fc = base + (f"[f]scale=-2:{H},crop={W}:{H},gblur=sigma=42,eq=brightness=-0.16:saturation=0.8[bg];"
                     f"[p]crop={CW}:1076:{x0}:2,scale={W}:{PH},{GRADE}[pn];[bg][pn]overlay=0:{PY}[b]")
    args = ['-i', src]
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
        fc += f";[1:v]format=rgba,fade=in:st={t0}:d=0.25:alpha=1,fade=out:st={t1 - 0.25:.2f}:d=0.25:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        foot = f'{E}/foot.png'
        if not os.path.exists(foot): card(foot, None, None, None)
        fc += f";[1:v]format=rgba[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', foot]
    run('ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-r', str(FPS), out)
    return out


if __name__ == '__main__':
    C = lambda i: f'clips/c{i}.mp4'
    T = [0.0, 3.55, 5.9, 8.5, 11.55, 15.15, 16.9, 18.6, 20.4, 22.34, 24.9, 27.5, 30.15, 32.0, 37.85]
    d = lambda i: round(T[i + 1] - T[i], 3)
    segs = [
        seg('s00', C(2), 0.0, 3.55, d(0), ('FOR RiFF RAFF · UNOFFICIAL', 'Iced-out business cards', 'Five looks. Zero chill.', 0.15, d(0))),
        seg('s01', C(1), 0.5, 2.85, d(1), ('PEPPERMINT DESIGN EXPLORATION', 'Tip-toeing in the ice palace', None, 0.1, d(1))),
        seg('s02', C(3), 0.0, 2.6, d(2), ('LOOK 01', 'The Grill', 'Silver holographic foil teeth on pearlescent swirl paper.', 0.1, d(2))),
        seg('s03', C(5), 0.0, 3.05, d(3), ('LOOK 02', 'The Pendant', 'Punched hole, chain-link border in holo foil. Wear it.', 0.1, d(3))),
        seg('s04', C(4), 0.0, 3.6, d(4), ('LOOK 03', 'Pavé', 'Edge-to-edge raised glitter. A thousand diamonds, zero diamonds.', 0.1, d(4))),
        seg('s05', C(3), 2.6, 4.35, d(5)),
        seg('s06', C(4), 3.3, 5.0, d(6)),
        seg('s07', C(6), 0.0, 1.8, d(7)),
        seg('s08', C(7), 0.0, 1.94, d(8)),
        seg('s09', C(6), 1.8, 4.36, d(9), ('LOOK 04', 'The Drip', 'Icy-blue foil with raised clear drips that never melt.', 0.1, d(9))),
        seg('s10', C(7), 1.94, 4.54, d(10), ('LOOK 05', 'Iced Edges', 'Triple-ply, 1,050 gsm, holographic foil on every edge.', 0.1, d(10))),
        seg('s11', C(1), 2.85, 5.0, d(11), ('THE PAPER', 'Constellation Jade', 'Fedrigoni pearlescent embossed stock, E36 Riccio swirl. Born for this.', 0.1, d(11))),
        seg('s12', C(3), 0.8, 2.65, d(12)),
        seg('s13', C(1), 0.5, 5.0, d(13), ('PEPPERMINT', 'Ice on my name.',
             'An unofficial design exploration. Not affiliated with or commissioned by RiFF RAFF. Cards and scenes made with AI.',
             0.8, d(13)), full=True, ckw=dict(y=700, hs=120, foot=False)),
    ]
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_9x16.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1.6,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '16', f'{E}/end.mp4')
    segs.append(f'{E}/end.mp4')
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'riffraff_iced_cards_16x9_v1.mp4', '-map', '0:v', '-map', '1:a',
        '-c:v', 'libx264', '-b:v', '7M', '-maxrate', '8M', '-bufsize', '14M', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
