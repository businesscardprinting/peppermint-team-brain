"""Track a flat card on a table plane through a clip and composite the real card art over it.
usage: track_card.py in.mp4 art.jpg out.mp4 x0,y0 x1,y1 x2,y2 x3,y3 [blur]
corners TL,TR,BR,BL in frame-0 pixels. Homography from LK features on the table plane (card + nearby wood)."""
import sys, cv2, numpy as np, subprocess
src, art_p, out = sys.argv[1:4]
Q0 = np.float32([list(map(float, c.split(','))) for c in sys.argv[4:8]])
BLUR = float(sys.argv[8]) if len(sys.argv) > 8 else 1.2
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
H_, W_ = frames[0].shape[:2]
art = cv2.imread(art_p); ah, aw = art.shape[:2]
A = np.float32([[0, 0], [aw, 0], [aw, ah], [0, ah]])
# feature ROI: the card quad grown by 60%
c = Q0.mean(0); roi = ((Q0 - c) * 1.6 + c).astype(np.int32)
mask = np.zeros((H_, W_), np.uint8); cv2.fillConvexPoly(mask, roi, 255)
g0 = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY)
p0 = cv2.goodFeaturesToTrack(g0, 400, 0.01, 6, mask=mask)
Hcum = np.eye(3); quads = [Q0.copy()]
prev = g0
for f in frames[1:]:
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(31, 31), maxLevel=4)
    good0, good1 = p0[st[:, 0] == 1], p1[st[:, 0] == 1]
    Hs, inl = cv2.findHomography(good0, good1, cv2.RANSAC, 2.0)
    Hcum = Hs @ Hcum
    q = cv2.perspectiveTransform(Q0[None], Hcum)[0]; quads.append(q)
    # refresh features inside the current quad region
    c = q.mean(0); roi = ((q - c) * 1.6 + c).astype(np.int32)
    mask = np.zeros((H_, W_), np.uint8); cv2.fillConvexPoly(mask, roi, 255)
    p0 = cv2.goodFeaturesToTrack(g, 400, 0.01, 6, mask=mask)
    Hcum_q = q  # keep chain consistent: re-anchor on current quad
    Q0 = q.astype(np.float32); Hcum = np.eye(3)
    prev = g
# temporal smoothing of corners (reduce jitter)
Qs = np.array(quads)
k = 5
Qsm = np.copy(Qs)
for i in range(len(Qs)):
    a, b = max(0, i - k), min(len(Qs), i + k + 1)
    Qsm[i] = Qs[a:b].mean(0)
# colour match art to frame-0 card region (LAB mean/std), keep art's structure
M0 = cv2.getPerspectiveTransform(A, Qsm[0])
cm = np.zeros((H_, W_), np.uint8); cv2.fillConvexPoly(cm, Qsm[0].astype(np.int32), 255)
cm = cv2.erode(cm, np.ones((7, 7), np.uint8))
plate_lab = cv2.cvtColor(frames[0], cv2.COLOR_BGR2LAB).astype(np.float32)
art_lab = cv2.cvtColor(art, cv2.COLOR_BGR2LAB).astype(np.float32)
pm, ps = plate_lab[cm > 0].mean(0), plate_lab[cm > 0].std(0)
am, as_ = art_lab.reshape(-1, 3).mean(0), art_lab.reshape(-1, 3).std(0)
kk = 0.6
adj = art_lab.copy()
for ch in range(3):
    t = (art_lab[..., ch] - am[ch]) * (ps[ch] / as_[ch]) + pm[ch]
    adj[..., ch] = art_lab[..., ch] * (1 - kk) + t * kk
art2 = cv2.cvtColor(np.clip(adj, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', str(fps), '-i', '-',
                      '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for f, q in zip(frames, Qsm):
    M = cv2.getPerspectiveTransform(A, q.astype(np.float32))
    w = cv2.warpPerspective(art2, M, (W_, H_), flags=cv2.INTER_CUBIC)
    m = np.zeros((H_, W_), np.float32); cv2.fillConvexPoly(m, q.astype(np.int32), 1.0, lineType=cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.0)[..., None]
    # shading from the plate: low-frequency luminance ratio inside the card
    L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    Lb = cv2.GaussianBlur(L * m[..., 0], (0, 0), 25) / (cv2.GaussianBlur(m[..., 0], (0, 0), 25) + 1e-3)
    sh = (Lb / (pm[0] + 1e-3)).clip(0.7, 1.3)[..., None]
    w = cv2.GaussianBlur(w, (0, 0), BLUR).astype(np.float32) * sh
    noise = np.random.normal(0, 3.0, w.shape).astype(np.float32)
    comp = f.astype(np.float32) * (1 - m) + (w + noise) * m
    p.stdin.write(np.clip(comp, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok', len(frames))
