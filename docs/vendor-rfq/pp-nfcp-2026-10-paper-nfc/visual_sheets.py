from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairosvg, io

F = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
def font(sz, w='Regular'):
    w = {'Medium': 'Regular'}.get(w, w) if MED_FALLBACK else w
    return ImageFont.truetype(F % w, sz, index=2)
MED_FALLBACK = False

INK = (28, 28, 30); GREY = (110, 110, 115); LINE = (200, 200, 205)
RED = (210, 38, 48)       # PMS 485 C approx
CORAL = (255, 77, 94)
W = 2400

logo = Image.open(io.BytesIO(cairosvg.svg2png(url='logo.svg', output_width=520))).convert('RGBA')

def header(img, title, sub):
    d = ImageDraw.Draw(img)
    img.paste(logo, (90, 70), logo)
    d.text((W - 90, 62), 'RFQ PP-NFCP-2026-10', font=font(40, 'Bold'), fill=INK, anchor='ra')
    d.text((W - 90, 116), 'Print Peppermint · info@printpeppermint.com', font=font(28), fill=GREY, anchor='ra')
    d.text((90, 190), title, font=font(64, 'Bold'), fill=INK)
    d.text((90, 280), sub, font=font(36), fill=GREY)
    d.line((90, 350, W - 90, 350), fill=LINE, width=3)
    return 380

def marker(d, x, y, n, r=34, fill=CORAL):
    d.ellipse((x - r - 5, y - r - 5, x + r + 5, y + r + 5), fill=(255, 255, 255))
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill)
    d.text((x, y + 2), str(n), font=font(40, 'Bold'), fill=(255, 255, 255), anchor='mm')

def wrap(d, text, f, maxw):
    out, line = [], ''
    # CJK-aware wrap: split on spaces for latin, per char for CJK
    tokens = []
    buf = ''
    for ch in text:
        if ord(ch) > 0x2E80:
            if buf: tokens.append(buf); buf = ''
            tokens.append(ch)
        elif ch == ' ':
            buf += ' '; tokens.append(buf); buf = ''
        else:
            buf += ch
    if buf: tokens.append(buf)
    for t in tokens:
        if d.textlength(line + t, font=f) > maxw and line:
            out.append(line.rstrip()); line = t.lstrip()
        else:
            line += t
    if line: out.append(line.rstrip())
    return out

def block(d, x, y, en, zh, maxw, sz=34):
    fe, fz = font(sz, 'Medium'), font(sz - 4)
    for l in wrap(d, en, fe, maxw):
        d.text((x, y), l, font=fe, fill=INK); y += int(sz * 1.35)
    for l in wrap(d, zh, fz, maxw):
        d.text((x, y), l, font=fz, fill=GREY); y += int(sz * 1.35)
    return y

# ---------------- SHEET 1: what it looks like ----------------
r = Image.open('r2.png').convert('RGB')          # 2528x1696
r = r.resize((1500, int(1696 * 1500 / 2528)), Image.LANCZOS)  # 1500x1006
H1 = 1500
s1 = Image.new('RGB', (W, H1), 'white')
y0 = header(s1, 'What the finished card looks like  ·  成品效果图',
            'Paper NFC duplex card, 89 × 51 mm, ~0.8 mm (32pt)  ·  纸质NFC双层对裱名片')
rx, ry = 90, y0 + 20
s1.paste(r, (rx, ry))
d = ImageDraw.Draw(s1)
k = 1500 / 1400  # preview coords were 1400 wide
pts = {1: (450, 690), 2: (600, 330), 3: (800, 470), 4: (1150, 560), 5: (150, 470)}
for n, (px, py) in pts.items():
    marker(d, rx + int(px * k), ry + int(py * k), n)

items = [
    ('Raised UV ~50 µm, on the water splash only (glossy, wet look).',
     '局部立体UV约50微米，只在水花图案上（亮光、湿润效果）。'),
    ('"Mad" is laser kiss-cut through the TOP ply only and removed. The red bottom ply shows through the window.',
     '"Mad"用激光只切穿上层纸并挖掉，透过镂空露出下层红色纸。'),
    ('"SYSTEMS" = paper white (reversed out of the black, no white ink).',
     '"SYSTEMS"反白，露出纸张白色，不印白墨'),
    ('All 4 edges painted PMS 485 C red (both plies).',
     '四边染边，红色 PMS 485 C（两层都要）。'),
    ('Back = bottom ply, solid PMS 485 C, white knockout text. NFC chip inside.',
     '背面即下层纸，满版 PMS 485 C，文字反白。NFC芯片夹在中间。'),
]
lx, ly, lw = rx + 1500 + 60, ry, W - (rx + 1500 + 60) - 90
for i, (en, zh) in enumerate(items, 1):
    marker(d, lx + 34, ly + 34, i, r=28)
    ly = block(d, lx + 90, ly + 4, en, zh, lw - 90, sz=32) + 34
d.text((90, H1 - 70), 'Render = production simulation for reference. Exact files go to the chosen factory.  ·  效果图仅供参考，正式文件发给中标工厂。',
       font=font(26), fill=GREY)
s1.save('PP-NFCP-2026-10_1_what-it-looks-like.png', optimize=True)

# ---------------- SHEET 2: how it is built ----------------
H2 = 3800
s2 = Image.new('RGB', (W, H2), 'white')
y = header(s2, 'How it is built  ·  结构与工艺',
           'Two plies of white soft-touch paper bonded together, NFC chip inside  ·  两层白色触感膜纸对裱，中间夹NFC芯片')
d = ImageDraw.Draw(s2)

# --- flats ---
flat = Image.open('flat.jpg').convert('RGB')     # 2048x639
fs = 2048 / 1400
front = flat.crop((int(17 * fs), int(26 * fs), int(691 * fs), int(411 * fs)))
back = flat.crop((int(709 * fs), int(26 * fs), int(1383 * fs), int(411 * fs)))
# placeholder the contact block on the back
bd = ImageDraw.Draw(back)
bw, bh = back.size
red = back.getpixel((40, bh - 40))
bd.rectangle((int(bw * 0.48), int(bh * 0.40), bw - 10, bh - 10), fill=red)
pf = font(int(bh * 0.07), 'Medium'); pf2 = font(int(bh * 0.05))
bd.text((bw - int(bw * 0.06), int(bh * 0.50)), 'Firstname Lastname', font=pf, fill='white', anchor='ra')
yy = int(bh * 0.62)
for t in ['name@company.com', '[phone removed]', 'company.com', 'Street address, City']:
    bd.text((bw - int(bw * 0.06), yy), t, font=pf2, fill='white', anchor='ra'); yy += int(bh * 0.075)

FW = 1000
FH = int(FW * 51 / 89)
front = front.resize((FW, FH), Image.LANCZOS); back = back.resize((FW, FH), Image.LANCZOS)
fx, bx, fy = 130, 1270, y + 90
d.text((fx, y + 20), 'FRONT (top ply)  ·  正面（上层纸）', font=font(38, 'Bold'), fill=INK)
d.text((bx, y + 20), 'BACK (bottom ply)  ·  背面（下层纸）', font=font(38, 'Bold'), fill=INK)
s2.paste(front, (fx, fy)); s2.paste(back, (bx, fy))
for x0 in (fx, bx):
    d.rectangle((x0 - 1, fy - 1, x0 + FW, fy + FH), outline=(150, 150, 150), width=2)
    # dims
    d.line((x0, fy + FH + 30, x0 + FW, fy + FH + 30), fill=GREY, width=2)
    d.text((x0 + FW // 2, fy + FH + 34), '89 mm', font=font(30), fill=GREY, anchor='ma')
    d.line((x0 - 30, fy, x0 - 30, fy + FH), fill=GREY, width=2)
    d.text((x0 - 40, fy + FH // 2), '51', font=font(30), fill=GREY, anchor='rm')
# NFC positions (front view bottom-right; back view bottom-left)
def dash_circle(cx, cy, rr):
    for a in range(0, 360, 20):
        d.arc((cx - rr, cy - rr, cx + rr, cy + rr), a, a + 11, fill=(0, 160, 255), width=6)
ncx, ncy = fx + int(FW * 0.80), fy + int(FH * 0.72)
dash_circle(ncx, ncy, 95)
d.text((ncx, ncy), 'NFC', font=font(34, 'Bold'), fill=(0, 160, 255), anchor='mm')
dash_circle(bx + int(FW * 0.20), fy + int(FH * 0.72), 95)
# markers on flats
marker(d, fx + int(FW * 0.50), fy + int(FH * 0.30), 'A')
marker(d, fx + int(FW * 0.10), fy + int(FH * 0.15), 'B')
marker(d, fx + int(FW * 0.13), fy + int(FH * 0.56), 'C')
marker(d, bx + int(FW * 0.55), fy + int(FH * 0.20), 'D')
d.text((bx, fy + FH + 80), 'Contact lines are placeholders; 4 versions, final text with the files.',
       font=font(26), fill=GREY)
d.text((bx, fy + FH + 115), '联系信息为占位示意；共4个版本，正式文字随文件提供。', font=font(26), fill=GREY)

y = fy + FH + 170
legend = [
    ('A', '"Mad" = WINDOW. Laser kiss-cut through the top ply only, after bonding. Remove the letters; keep the inner islands of "a" and "d". Red = bottom ply seen through the window.',
     'A "Mad"为镂空。对裱后用激光只切穿上层纸，挖掉字母，保留"a"和"d"中间的小岛。红色是透过镂空看到的下层纸。'),
    ('B', 'Water splash: rich black C60 M40 Y40 K100 + raised UV ~50 µm on top. Background: muted black C50 M30 Y30 K100.',
     'B 水花：深黑 C60 M40 Y40 K100，上面做约50微米立体UV。背景：哑黑 C50 M30 Y30 K100。'),
    ('C', '"SYSTEMS": reversed to paper white (no ink, no white ink).', 'C "SYSTEMS"：反白，露纸白（不印墨，不印白墨）。'),
    ('D', 'Back: solid PMS 485 C, all text white knockout. NFC chip ≥ 6 mm from the "Mad" cut.',
     'D 背面：满版 PMS 485 C，文字全部反白。NFC芯片距离"Mad"切割位置至少6毫米。'),
]
for tag, en, zh in legend:
    marker(d, 130 + 30, y + 30, tag, r=26)
    y = block(d, 210, y, en, zh, W - 300, sz=32) + 22

# --- exploded cross-section ---
y += 30
d.line((90, y, W - 90, y), fill=LINE, width=3); y += 30
d.text((90, y), 'Side view, layers pulled apart  ·  侧面分层图（从上到下）', font=font(46, 'Bold'), fill=INK)
y += 100
X0, X1 = 160, 1350
win0, win1 = 520, 900        # window position in top ply
def ply(top, th, face_top, face_bot, core=(250, 250, 248), gap=None):
    segs = [(X0, X1)] if not gap else [(X0, gap[0]), (gap[1], X1)]
    for a, b in segs:
        d.rectangle((a, top, b, top + th), fill=core, outline=(120, 120, 120), width=2)
        d.rectangle((a, top, b, top + 9), fill=face_top)
        d.rectangle((a, top + th - 9, b, top + th), fill=face_bot)
TH = 70
# 1 UV domes
uv_y = y + 10
for cx in (240, 330, 1000, 1110, 1230):
    d.chord((cx - 45, uv_y, cx + 45, uv_y + 50), 180, 360, fill=(170, 200, 230), outline=(90, 130, 170), width=2)
# 2 top ply
t2 = y + 130
ply(t2, TH, (45, 45, 48), (250, 250, 248), gap=(win0, win1))
d.text(((win0 + win1) // 2, t2 + TH // 2), 'cut window  镂空', font=font(28, 'Medium'), fill=RED, anchor='mm')
# 3 NFC
t3 = t2 + TH + 60
d.rectangle((1080, t3, 1300, t3 + 22), fill=(0, 160, 255), outline=(0, 110, 200), width=2)
d.text((1190, t3 + 11), 'NFC', font=font(20, 'Bold'), fill='white', anchor='mm')
# 4 bottom ply
t4 = t3 + 22 + 60
ply(t4, TH, RED, RED)
# edge paint
for xx in (X0 - 16, X1 + 2):
    d.rectangle((xx, t2, xx + 14, t2 + TH), fill=RED)
    d.rectangle((xx, t4, xx + 14, t4 + TH), fill=RED)
# labels right
LX = 1460
labs = [
    (uv_y + 25, '1', 'Raised UV ~50 µm (water splash only)', '立体UV 约50微米（仅水花）'),
    (t2 + TH // 2, '2', 'TOP ply ~0.4 mm, white soft-touch, CMYK front',
     '上层纸 约0.4毫米 白色触感膜纸，正面四色印刷'),
    (t3 + 11, '3', 'NFC inlay NTAG213, thin, hidden between plies', 'NFC芯片 NTAG213，薄型，藏在两层之间'),
    (t4 + TH // 2, '4', 'BOTTOM ply ~0.4 mm, white soft-touch, 485 C both faces',
     '下层纸 约0.4毫米 白色触感膜纸，两面印 PMS 485 C'),
]
for ly_, n, en, zh in labs:
    d.line((X1 + 30, ly_, LX - 20, ly_), fill=GREY, width=2)
    marker(d, LX + 20, ly_, n, r=24)
    d.text((LX + 60, ly_ - 34), en, font=font(28, 'Medium'), fill=INK)
    d.text((LX + 60, ly_ + 4), zh, font=font(26), fill=GREY)
d.text((X0, t4 + TH + 30), '5  Edges painted PMS 485 C on the finished card (both plies)  ·  成品四边染红边 PMS 485 C（两层）',
       font=font(28, 'Medium'), fill=RED)
y = t4 + TH + 110

# --- colour chips ---
d.line((90, y, W - 90, y), fill=LINE, width=3); y += 30
d.text((90, y), 'Colours  ·  颜色', font=font(46, 'Bold'), fill=INK); y += 90
chips = [((58, 58, 62), 'Background / 背景', 'C50 M30 Y30 K100'),
         ((20, 20, 24), 'Water splash / 水花', 'C60 M40 Y40 K100'),
         (RED, 'Bottom ply + edges / 下层+边', 'PMS 485 C'),
         ((255, 255, 255), 'SYSTEMS + back text / 反白', 'paper white 纸白')]
cx = 90
for col, a, b in chips:
    d.rectangle((cx, y, cx + 120, y + 120), fill=col, outline=(150, 150, 150), width=2)
    d.text((cx + 140, y + 18), b, font=font(30, 'Bold'), fill=INK)
    d.text((cx + 140, y + 66), a, font=font(26), fill=GREY)
    cx += 560
y += 170

# --- process + quote ---
d.line((90, y, W - 90, y), fill=LINE, width=3); y += 30
d.text((90, y), 'Suggested process order  ·  建议工艺顺序', font=font(46, 'Bold'), fill=INK)
d.text((1300, y), 'Please quote  ·  请报价', font=font(46, 'Bold'), fill=INK)
y += 90
steps = [
    ('Top ply: print CMYK front, soft-touch, then raised UV on the water.', '上层：正面四色印刷 → 覆触感膜 → 水花立体UV'),
    ('Bottom ply: print PMS 485 C both faces (back text knocked out), soft-touch.', '下层：两面印 PMS 485 C（背面文字反白）→ 覆触感膜'),
    ('Place NFC inlay, bond the two plies.', '放NFC芯片，两层对裱'),
    ('Laser kiss-cut "Mad" through the top ply only; remove the letters.', '激光只切穿上层"Mad"，挖掉字母'),
    ('Cut to 89 × 51 mm, paint edges PMS 485 C.', '模切成 89×51 毫米，四边染红'),
    ('Write + lock 1 URL per version, 100% tap test.', '每个版本写入一个网址并加锁，100%感应测试'),
]
sy = y
for i, (en, zh) in enumerate(steps, 1):
    d.text((90, sy), f'{i}.', font=font(32, 'Bold'), fill=CORAL)
    sy = block(d, 140, sy, en, zh, 1080, sz=30) + 16
d.text((90, sy + 4), 'Tell us if your order is different. 如果您的顺序不同，请告诉我们。', font=font(26), fill=GREY)
qy = y
quote = [
    ('4 versions: 2 × 1,000 + 2 × 750 = 3,500 cards', '4个版本：2款各1000张 + 2款各750张，共3500张'),
    ('Price with NFC and without NFC', '含NFC和不含NFC两个价格'),
    ('Option B: same card on smooth white uncoated paper (no soft-touch), clear raised UV on the water',
     '方案B：同样结构，白色光滑无覆膜纸，水花做透明立体UV'),
    ('Paper brand you would use (Hyacinth?), sample book', '您使用的纸张品牌（风信子？）及样本'),
    ('Lead time + air shipping DDP to Detroit, MI 48036, USA', '交期 + 空运DDP到美国密歇根州 48036'),
]
for en, zh in quote:
    d.ellipse((1300, qy + 14, 1316, qy + 30), fill=CORAL)
    qy = block(d, 1340, qy, en, zh, W - 1340 - 90, sz=30) + 16
s2 = s2.crop((0, 0, W, max(sy, qy) + 110))
d = ImageDraw.Draw(s2)
d.text((90, s2.size[1] - 70), 'Raster preview only. Print files go to the chosen factory.  ·  仅为示意图，印刷文件发给中标工厂。',
       font=font(26), fill=GREY)
s2.save('PP-NFCP-2026-10_2_how-it-is-built.png', optimize=True)
print(s1.size, s2.size)
