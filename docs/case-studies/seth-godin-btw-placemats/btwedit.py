"""BTW placemats v1 edit: segments -> graded 1920x1080 24fps -> supers -> music -> master.
usage: python3 btwedit.py VERSION"""
import subprocess, sys, os, json
V = sys.argv[1] if len(sys.argv) > 1 else 'v1'
D = '/tmp/sg'; E = f'{D}/edit'; os.makedirs(f'{E}/seg', exist_ok=True)
MUSIC = f'{D}/music/m2.mp3'
# (name, source, src_in, dur, speed, extra)  timeline is cumulative
SEGS = [
 ('s1', f'{D}/clips/k1.mp4', 0.3, 4.2, 1.0, ''),
 ('s2', f'{D}/clips/diecut.mp4', 0.2, 4.8, 1.0, ''),
 ('s3', f'{D}/clips/k2.mp4', 0.2, 5.0, 1.0, ''),
 ('s4', f'{D}/clips/k3.mp4', 0.2, 4.6, 1.0, ''),
 ('s5', f'{D}/clips/k4.mp4', 0.0, 4.4, 1.0, ''),
 ('s6', f'{D}/clips/k8.mp4', 0.3, 4.2, 1.0, ''),
 ('s7', f'{D}/clips/k5.mp4', 0.0, 6.2, 0.8, ''),
 ('s8', f'{D}/clips/k6.mp4', 0.2, 4.0, 1.0, ''),
 ('s9', f'{D}/clips/k7.mp4', 0.0, 4.8, 1.0, ''),
]
END = f'{E}/end_16x9.mp4'
SUP = [('A', 0.5, 3.9), ('B', 5.0, 8.7), ('C', 9.6, 13.8), ('D', 14.6, 18.4), ('E', 19.0, 22.8),
       ('F', 23.4, 27.0), ('G', 28.0, 33.1), ('H', 33.8, 37.3), ('I', 37.9, 41.9)]
# Leiter grade: muted Kodachrome, lifted blacks, warm mids, grain, gentle halation
GRADE = ("format=gbrp,split[a][b];[b]curves=all='0/0 0.70/0 1/1',gblur=sigma=18[h];"
         "[a][h]blend=all_mode=screen:all_opacity=0.18,format=yuv420p,"
         "curves=all='0/0.05 0.25/0.22 0.5/0.50 0.85/0.86 1/0.95',"
         "colorbalance=rs=0.03:gs=0.0:bs=-0.03:rm=0.02:bm=-0.02,eq=saturation=0.86:contrast=1.02,"
         "vignette=angle=PI/5,noise=alls=9:allf=t")
def run(c): subprocess.run(c, check=True)
parts = []
for name, src, tin, dur, spd, extra in SEGS:
    out = f'{E}/seg/{name}.mp4'
    if os.environ.get('SKIPSEG') and os.path.exists(out): parts.append(out); continue
    srcdur = dur * spd
    vf = (f"trim=start={tin}:duration={srcdur},setpts=(PTS-STARTPTS)/{spd},fps=24,"
          f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,{GRADE}{extra}")
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-t', str(dur), '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', out])
    parts.append(out)
parts.append(END)
with open(f'{E}/concat.txt', 'w') as f:
    for p in parts: f.write(f"file '{p}'\n")
if not os.environ.get('SKIPSEG'): run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{E}/concat.txt', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', f'{E}/picture.mp4'])
# supers overlay with fades
inputs = ['-i', f'{E}/picture.mp4']; fc = []; last = '0:v'
for i, (k, a, b) in enumerate(SUP):
    inputs += ['-loop', '1', '-t', '48', '-i', f'{E}/supers/{k}.png']
    fc.append(f"[{i+1}:v]format=rgba,fade=t=in:st={a}:d=0.45:alpha=1,fade=t=out:st={b-0.45}:d=0.45:alpha=1[s{i}]")
    fc.append(f"[{last}][s{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i}]"); last = f'v{i}'
fc.append(f"[{last}]fade=t=in:st=0:d=0.6[vout]")
total = sum(s[3] for s in SEGS) + 3.9
run(['ffmpeg', '-v', 'error', '-y', *inputs, '-i', MUSIC, '-filter_complex', ';'.join(fc) + f";[{len(SUP)+1}:a]atrim=0:{total},afade=t=out:st={total-2.5}:d=2.5,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
     '-map', '[vout]', '-map', '[aout]', '-t', str(total), '-c:v', 'libx264', '-preset', 'slow', '-b:v', '8M', '-maxrate', '10M', '-bufsize', '16M',
     '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', f'{D}/out/btw_placemats_16x9_{V}.mp4'])
print('master', f'{D}/out/btw_placemats_16x9_{V}.mp4', 'dur', total)
