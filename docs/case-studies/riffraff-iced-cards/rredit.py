"""Round 24: RiFF RAFF iced business cards, unofficial design exploration. 16:9 cut to the edited original song (song_edit.wav).
Lens: the 2014 icy 'winter palace' rap video look (steel-blue grade, white fur, ice throne, fluorescent tubes).
Supers follow the lens: blackletter headline + letterspaced caps, white with an icy glow, no panel (not the house template)."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/tmp/rr'); E = 'ed'; os.makedirs(E, exist_ok=True)
W, H, FPS = 1920, 1080, 24
FD = '/tmp/vid/fonts/'
BLK, JOS, AIRM = FD + 'unifraktur.ttf', FD + 'josefin.ttf', FD + 'air-medium.ttf'
ICE, WHITE = (194, 227, 246), (250, 252, 255)
run = lambda *a: subprocess.run(a, check=True)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'riffraff_iced_cards_16x9_v1.mp4'
GRADE = ("eq=contrast=1.04:saturation=1.06,curves=r='0/0.01 0.5/0.48 1/0.98':g='0/0.02 0.5/0.5 1/0.99':b='0/0.05 0.5/0.54 1/1',format=gbrp,"
         "split[g1][g2];[g2]curves=all='0/0 0.75/0 1/1',gblur=sigma=18[bl];[g1][bl]blend=all_mode=screen:all_opacity=0.22,"
         "noise=alls=3:allf=t+u,vignette=PI/6,format=yuv420p")


def spaced(d, x, y, t, f, sp, fill):
    for c in t:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp


def tw(d, t, f, sp=0):
    return sum(d.textlength(c, font=f) + sp for c in t) if sp else d.textlength(t, font=f)


def card(path, kicker, head, spec, x=110, y=-110, hs=88, center=False, maxw=1300):
    """Lower-left music-video title super: letterspaced kicker, blackletter head, small caps spec. No panel; dark soft shadow + icy glow."""
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    fk = ImageFont.truetype(JOS, 32); fh = ImageFont.truetype(BLK, hs); fs = ImageFont.truetype(AIRM, 34)
    lines = []
    if kicker: lines.append(('k', kicker, fk, 44))
    if head: lines.append(('h', head, fh, int(hs * 1.12)))
    if spec:
        words, cur = spec.split(), ''
        for w_ in words:
            nxt = (cur + ' ' + w_).strip()
            if probe.textlength(nxt, font=fs) <= maxw: cur = nxt
            else: lines.append(('s', cur, fs, 46)); cur = w_
        lines.append(('s', cur, fs, 46))
    th = sum(l[3] for l in lines) + 8
    if y < 0: y = H + y - th
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    yy = y
    for kind, t, f, lh in lines:
        sp = 7 if kind == 'k' else 0
        xx = (W - tw(d, t, f, sp)) // 2 if center else x
        col = (214, 236, 250, 255) if kind == 'k' else WHITE + (255,)
        if sp: spaced(d, xx, yy, t, f, sp, col)
        else: d.text((xx, yy), t, font=f, fill=col)
        yy += lh
    a = txt.split()[3]
    shadow = Image.new('RGBA', (W, H), (8, 18, 34, 0)); shadow.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(235, int(v * 2.4))))
    glow = Image.new('RGBA', (W, H), ICE + (0,)); glow.putalpha(a.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.55)))
    out = Image.alpha_composite(Image.alpha_composite(shadow, glow), txt)
    out.save(path)


def seg(n, src, a, b, dur, sup=None, ckw=None, blur_out=False):
    out = f'{E}/{n}.mp4'
    speed = dur / (b - a)
    fc = f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{speed:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},{GRADE}[g]"
    if blur_out:
        fc += f";[g]split[s1][s2];[s2]gblur=sigma=20,eq=brightness=-0.10,format=rgba,fade=in:st=0.6:d=0.9:alpha=1[bb];[s1][bb]overlay=0:0[b]"
    else:
        fc += ";[g]null[b]"
    args = ['-i', src]
    if sup:
        k, h, s, t0, t1 = sup; png = f'{E}/{n}_sup.png'; card(png, k, h, s, **(ckw or {}))
        fc += f";[1:v]format=rgba,fade=in:st={t0}:d=0.25:alpha=1,fade=out:st={t1 - 0.25:.2f}:d=0.25:alpha=1[t];[b][t]overlay=0:0:shortest=1,trim=duration={dur:.3f},format=yuv420p[v]"
        args += ['-loop', '1', '-t', f'{dur:.3f}', '-i', png]
    else:
        fc += f";[b]trim=duration={dur:.3f},format=yuv420p[v]"
    run('ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '15', '-r', str(FPS), out)
    return out


if __name__ == '__main__':
    C = lambda i: f'clips/c{i}.mp4'
    T = [0.0, 3.55, 5.9, 8.5, 11.55, 15.15, 16.9, 18.6, 20.4, 22.34, 24.9, 27.5, 30.15, 32.0, 37.85]
    d = lambda i: round(T[i + 1] - T[i], 3)
    segs = [
        seg('s00', C(1), 0.0, 3.55, d(0), ('PEPPERMINT DESIGN EXPLORATION · FOR RiFF RAFF', 'The Iced-Out Business Card', 'Unofficial. Not commissioned. Extremely extra.', 0.3, d(0))),
        seg('s01', C(2), 0.0, 2.35, d(1)),
        seg('s02', C(3), 0.0, 2.6, d(2), ('LOOK 01', 'The Grill', 'Silver holographic foil teeth on pearlescent swirl paper.', 0.1, d(2))),
        seg('s03', C(5), 0.0, 3.05, d(3), ('LOOK 02', 'The Pendant', 'Punched hole, chain-link border in holo foil. Wear it.', 0.1, d(3))),
        seg('s04', C(4), 0.0, 3.6, d(4), ('LOOK 03', 'Pavé', 'Edge-to-edge raised glitter. A thousand diamonds, zero diamonds.', 0.1, d(4))),
        seg('s05', C(3), 2.6, 4.35, d(5)),
        seg('s06', C(4), 3.3, 5.0, d(6)),
        seg('s07', C(6), 0.0, 1.8, d(7)),
        seg('s08', C(7), 0.0, 1.94, d(8)),
        seg('s09', C(6), 1.8, 4.36, d(9), ('LOOK 04', 'The Drip', 'Icy-blue foil with raised clear drips that never melt.', 0.1, d(9))),
        seg('s10', C(7), 1.94, 4.54, d(10), ('LOOK 05', 'Iced Edges', 'Triple-ply, 1,050 gsm, holographic foil on every edge.', 0.1, d(10))),
        seg('s11', C(2), 2.35, 5.0, d(11), ('THE PAPER', 'Constellation Jade', 'Fedrigoni pearlescent embossed stock, E36 Riccio swirl. Born for this.', 0.1, d(11))),
        seg('s12', C(3), 0.8, 2.65, d(12)),
        seg('s13', C(1), 0.5, 5.0, d(13), ('PEPPERMINT', 'Ice on my name.',
             'An unofficial design exploration. Not affiliated with or commissioned by RiFF RAFF. Cards and scenes made with AI.',
             0.8, d(13)), dict(center=True, y=380, hs=110, maxw=1500), blur_out=True),
    ]
    run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/vid/edit/wm_end_16x9.mp4', '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1.6,format=yuv420p', '-an', '-c:v', 'libx264', '-crf', '15', f'{E}/end.mp4')
    segs.append(f'{E}/end.mp4')
    with open(f'{E}/list.txt', 'w') as f:
        for s in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/list.txt', '-c', 'copy', f'{E}/silent.mp4')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{E}/silent.mp4'], capture_output=True, text=True).stdout)
    print('video', dur)
    af = (f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,apad,atrim=0:{dur:.3f},afade=t=out:st={dur - 1.8:.2f}:d=1.8,"
          f"loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled")
    run('ffmpeg', '-v', 'error', '-y', '-i', f'{E}/silent.mp4', '-i', 'aud/song_edit.wav', '-filter_complex', f'[1:a]{af}[a]', '-map', '0:v', '-map', '[a]',
        '-c:v', 'libx264', '-b:v', '6M', '-maxrate', '7M', '-bufsize', '12M', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT)
    print('done')
