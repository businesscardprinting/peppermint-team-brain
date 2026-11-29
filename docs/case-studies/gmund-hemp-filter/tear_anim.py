"""Hands-free tear: the top strip of the real card art peels itself off from the left corner to the right, then lies above the card.
All motion happens in the card plane (art pixel space) and is mapped into the plate by one homography."""
import cv2, numpy as np, subprocess, math
P = '/tmp/leb2/fix/'
plate = cv2.imread(P + 'endA.png')                      # 1376x768, card body + AI loose strip
art = cv2.imread(P + 'art_front.png')                  # 488x903 real card
AH, AW = art.shape[:2]; PERF = 121
H_, W_ = plate.shape[:2]
body_q = np.float32([[478.7, 273.3], [800, 198.7], [1018.7, 520], [693.3, 641.3]])
ai_strip = np.float32([[440, 218.7], [731.3, 146.7], [746.7, 181.3], [456.7, 258]])
# homography: art coords -> image, from the body rectangle
Hb = cv2.getPerspectiveTransform(np.float32([[0, PERF], [AW, PERF], [AW, AH], [0, AH]]), body_q)

bg = cv2.imread(P + 'cleanA.png')

# --- colour-match the art to the plate's card body
cm = np.zeros((H_, W_), np.uint8); cv2.fillConvexPoly(cm, body_q.astype(np.int32), 255); cm = cv2.erode(cm, np.ones((9, 9), np.uint8))
pl = cv2.cvtColor(plate, cv2.COLOR_BGR2LAB).astype(np.float32); al = cv2.cvtColor(art, cv2.COLOR_BGR2LAB).astype(np.float32)
body_art = al[PERF:]
pm, ps = pl[cm > 0].mean(0), pl[cm > 0].std(0); am, as_ = body_art.reshape(-1, 3).mean(0), body_art.reshape(-1, 3).std(0)
kk = 0.6; adj = al.copy()
for ch in range(3):
    adj[..., ch] = al[..., ch] * (1 - kk) + ((al[..., ch] - am[ch]) * (ps[ch] / as_[ch]) + pm[ch]) * kk
art2 = cv2.cvtColor(np.clip(adj, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
# shading map of the plate (low-frequency luminance relative to the card mean), sampled over the whole table area
L = cv2.cvtColor(bg, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32); Lb = cv2.GaussianBlur(L, (0, 0), 30)
shade = (Lb / (Lb[cm > 0].mean() + 1e-3)).clip(0.75, 1.25)[..., None]

# card-plane canvas with margins
OX, OY = 160, 260; CW, CH = AW + 2 * OX, AH + OY + 40
T0 = np.float32([[1, 0, -OX], [0, 1, -OY], [0, 0, 1]])
Hc = Hb @ T0                                  # canvas -> image

body = np.zeros((CH, CW, 4), np.float32)
body[OY + PERF:OY + AH, OX:OX + AW, :3] = art2[PERF:]; body[OY + PERF:OY + AH, OX:OX + AW, 3] = 1
strip_rgb = art2[:PERF].astype(np.float32)
# a soft, fuzzy torn edge on both sides of the perforation
rng = np.random.default_rng(3)
fuzz = (rng.random(AW) * 2.2).astype(np.float32)


def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)


def strip_layer(phi, tx, ty):
    """strip rotated by phi (deg) about its bottom-right corner, then translated (art px)."""
    lay = np.zeros((CH, CW, 4), np.float32)
    src = np.zeros((CH, CW, 4), np.float32)
    src[OY:OY + PERF, OX:OX + AW, :3] = strip_rgb; src[OY:OY + PERF, OX:OX + AW, 3] = 1
    for x in range(AW):  # ragged perforation edge
        cut = int(round(fuzz[x]))
        if cut: src[OY + PERF - cut:OY + PERF, OX + x, 3] = 0.0
    piv = (OX + AW, OY + PERF)
    M = cv2.getRotationMatrix2D(piv, -phi, 1.0); M[0, 2] += tx; M[1, 2] += ty
    lay = cv2.warpAffine(src, M, (CW, CH), flags=cv2.INTER_LINEAR)
    return lay


FPS, DUR = 24, 5.6
n = int(DUR * FPS)
OUTW, OUTH = 1924, 1076
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OUTW}x{OUTH}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', P + 'tear_v3.mp4'], stdin=subprocess.PIPE)
bodyw = cv2.warpPerspective(body, Hc, (W_, H_), flags=cv2.INTER_CUBIC)
cs = cv2.warpAffine(cv2.GaussianBlur(bodyw[..., 3], (0, 0), 5), np.float32([[1, 0, 3], [0, 1, 5]]), (W_, H_))
for i in range(n):
    t = i / FPS
    peel = ease((t - 0.7) / 2.9)            # 0.7 -> 3.6 s: unzip from the left corner to the right
    lift = ease((t - 3.5) / 0.9)            # 3.5 -> 4.4 s: the last bit lets go and the strip settles above the card
    phi = 11 * peel * (1 - lift) + 2.5 * lift
    tx = -14 * lift; ty = -6 * peel * (1 - lift) - 44 * lift
    sl = strip_layer(phi, tx, ty)
    height = math.sin(math.pi * min(1, peel * (1 - lift) + 0.0))  # how far off the table it is (for the shadow)
    sw = cv2.warpPerspective(sl, Hc, (W_, H_), flags=cv2.INTER_CUBIC)
    # shadow of the strip on the table: offset and blur grow with lift
    off = 2 + 7 * (peel * (1 - lift))
    sh_a = cv2.GaussianBlur(sw[..., 3], (0, 0), 3 + 5 * peel * (1 - lift))
    sh_a = cv2.warpAffine(sh_a, np.float32([[1, 0, off * 0.6], [0, 1, off]]), (W_, H_))
    frame = bg.astype(np.float32)
    frame *= (1 - 0.30 * cs[..., None])   # body contact shadow
    frame *= (1 - 0.35 * sh_a[..., None])
    a = bodyw[..., 3:4]; frame = frame * (1 - a) + (bodyw[..., :3] * shade) * a
    a = sw[..., 3:4]; frame = frame * (1 - a) + (sw[..., :3] * shade * (1 + 0.04 * peel * (1 - lift))) * a
    # gentle push-in, upscale to the film's frame size
    z = 1.0 + 0.035 * (t / DUR)
    cw_, ch_ = W_ / z, H_ / z; x0 = (W_ - cw_) * 0.55; y0 = (H_ - ch_) * 0.45
    M = np.float32([[OUTW / cw_, 0, -x0 * OUTW / cw_], [0, OUTH / ch_, -y0 * OUTH / ch_]])
    out = cv2.warpAffine(np.clip(frame, 0, 255).astype(np.uint8), M, (OUTW, OUTH), flags=cv2.INTER_LANCZOS4)
    out = cv2.GaussianBlur(out, (0, 0), 0.6).astype(np.float32) + np.random.normal(0, 3.2, out.shape)
    p.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok', n)
