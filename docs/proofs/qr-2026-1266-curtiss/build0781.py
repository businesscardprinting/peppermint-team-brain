#!/usr/bin/env python3
"""PP-2026-0781 (QR-2026-1266) Andre @ Curtiss Construction · PROOF v4 + plates v04 (Orders Autopilot run 150, 9 Oct 2026).
Rebuilds everything from the v01/v02 plates on record (order msg da15c70c) + the v03 customer PDF (msg 6b6b8dc3):
  BACK  : v03 glyph outlines (vector-exact, no fonts needed) re-spaced: margins 4.2/4.2 mm (v03 6.51/5.16), gaps opened
          (name-owner, owner-CCB, contact pitch 4.7 -> 5.4 mm, email-diamond, diamond-foot), every word/size/alignment kept;
          phone tracked +0.80 mm per character = "5 0 3 . 9 8 4 . 9 3 1 3" as Andre wrote it (7 Oct email, 8 Oct GV text).
  GOLD  : HF-179M everywhere (his pick on record; 176-2M = closest to his photo, offered, no reply by 13:00 UTC 9 Oct).
  FRONT : byte-identical content streams, renamed: set A-WIDE = v01 cut + v01 middle, set B-ORIGINAL = v02 cut + v02 middle. Never mix.
  PROOF : v03 pages patched (back lines moved pixel-for-pixel on the v03 render, texture-filled background), real logo kept,
          approval line, no price, NEW IN v4 row; production key v04 drawn on the v01 key header.
Inputs in ROOT/dl: the v01/v02 plate PDFs + PP-2026-0781_proof_v03_customer.pdf + production-key_v01.jpg + PATINA-REF v01 + strip-choice_v03.jpg.
Run: python3 -I build0781.py  (needs pymupdf shapely? no: pymupdf numpy opencv-python-headless cairosvg pillow; Inter fonts in /usr/share/fonts/opentype/inter)."""
ROOT = '/home/claude/b0643'

# ============================== plates_lib.py ==============================
import re, numpy as np
MM = 72/25.4; BL = 4.5; TRIM_W, TRIM_H = 252.0, 144.0; PW, PH = 261.0, 153.0
def read_stream(fn):
    import pymupdf as fitz
    d = fitz.open(fn); p = d[0]; return d.xref_stream(p.get_contents()[0]).decode()
def parse_subpaths(stream):
    """returns header lines, list of subpaths (list of op lines), tail paint op"""
    lines = stream.strip().split('\n')
    head = []; i = 0
    while i < len(lines) and not lines[i].endswith(' m'):
        head.append(lines[i]); i += 1
    subs = []; cur = None; tail = []
    for ln in lines[i:]:
        if ln.endswith(' m'):
            if cur: subs.append(cur)
            cur = [ln]
        elif ln in ('f', 'f*', 'S'):
            tail.append(ln)
        else:
            cur.append(ln)
    if cur: subs.append(cur)
    return head, subs, tail
def sub_pts(sub):
    pts = []
    for ln in sub:
        t = ln.split()
        nums = [float(x) for x in t[:-1]]
        pts += list(zip(nums[0::2], nums[1::2]))
    return np.array(pts)
def bbox(sub):
    p = sub_pts(sub); return p[:,0].min(), p[:,1].min(), p[:,0].max(), p[:,1].max()   # pdf coords y up
def shift(sub, dx, dy):
    out = []
    for ln in sub:
        t = ln.split(); op = t[-1]; nums = [float(x) for x in t[:-1]]
        nums = [v + (dx if k % 2 == 0 else dy) for k, v in enumerate(nums)]
        out.append(' '.join(f'{v:.4f}' for v in nums) + ' ' + op)
    return out
def top_mm(y_pdf):  # distance from trim top in mm
    return (PH - BL - y_pdf) / MM
def write_pdf(fn, stream_text, title):
    stream = stream_text.encode(); bx = lambda a, b, c, d: f'[{a:.4f} {b:.4f} {c:.4f} {d:.4f}]'
    objs = ['<< /Type /Catalog /Pages 2 0 R >>', '<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
            f'<< /Type /Page /Parent 2 0 R /MediaBox {bx(0,0,PW,PH)} /BleedBox {bx(0,0,PW,PH)} /TrimBox {bx(BL,BL,BL+TRIM_W,BL+TRIM_H)} /Resources << >> /Contents 4 0 R >>',
            None, f'<< /Title ({title}) /Author (Print Peppermint prepress) /Creator (Peppermint plate builder) >>']
    out = bytearray(b'%PDF-1.6\n%\xe2\xe3\xcf\xd3\n'); offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += (f'{i} 0 obj\n<< /Length {len(stream)} >>\nstream\n'.encode() + stream + b'\nendstream\nendobj\n') if o is None else f'{i} 0 obj\n{o}\nendobj\n'.encode()
    x = len(out)
    out += f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode() + b''.join(f'{o:010d} 00000 n \n'.encode() for o in offs)
    out += f'trailer\n<< /Size {len(objs)+1} /Root 1 0 R /Info 5 0 R >>\nstartxref\n{x}\n%%EOF\n'.encode()
    open(fn, 'wb').write(out)
def stream_to_svgd(subs):
    """pdf ops (y up) -> svg path d (y down)"""
    out = []
    for sub in subs:
        for ln in sub:
            t = ln.split(); op = t[-1]; n = [float(x) for x in t[:-1]]
            P = lambda k: f'{n[k]:.4f},{PH - n[k+1]:.4f}'
            if op == 'm': out.append('M' + P(0))
            elif op == 'l': out.append('L' + P(0))
            elif op == 'c': out.append('C' + P(0) + ' ' + P(2) + ' ' + P(4))
            elif op == 'h': out.append('Z')
    return ' '.join(out)

# ============================== back_v04.py ==============================
import sys, json; sys.path.insert(0, ROOT + '/scripts')
D = ROOT + '/dl/'
CX = BL + TRIM_W / 2
TOP_MARGIN = BOT_MARGIN = 4.2     # mm, trim to ink; safe area is 3.0 (house spec), cut tolerance +-0.8
PHONE_TRACK = 0.80                # mm added between every phone character = one word space at this size ("5 0 3 . 9 8 4 . 9 3 1 3")
def groups_of(subs):
    bbs = [bbox(x) for x in subs]; order = sorted(range(len(subs)), key=lambda i: -bbs[i][3]); gs = []
    for i in order:
        b = bbs[i]
        for g in gs:
            if b[1] < g['y1'] + 0.3 and b[3] > g['y0'] - 0.3:
                g['ids'].append(i); g['y0'] = min(g['y0'], b[1]); g['y1'] = max(g['y1'], b[3]); g['x0'] = min(g['x0'], b[0]); g['x1'] = max(g['x1'], b[2]); break
        else: gs.append(dict(ids=[i], y0=b[1], y1=b[3], x0=b[0], x1=b[2]))
    gs.sort(key=lambda g: -g['y1']); return gs
def xclusters(subs, ids):
    bbs = {i: bbox(subs[i]) for i in ids}; cl = []
    for i in sorted(ids, key=lambda i: bbs[i][0]):
        b = bbs[i]
        for c in cl:
            if b[0] < c['x1'] - 0.05 and b[2] > c['x0'] + 0.05:
                c['ids'].append(i); c['x0'] = min(c['x0'], b[0]); c['x1'] = max(c['x1'], b[2]); break
        else: cl.append(dict(ids=[i], x0=b[0], x1=b[2]))
    return sorted(cl, key=lambda c: c['x0'])
def load():
    g = parse_subpaths(read_stream(D + 'PP-2026-0781_BACK_3-HF-104_Gold_v01.pdf'))[1]
    v = parse_subpaths(read_stream(D + 'PP-2026-0781_BACK_3-HF-P92_Ivory_v01.pdf'))[1]
    return g, v
def layout():
    gold, ivory = load(); gg = groups_of(gold); ig = groups_of(ivory)
    assert len(gg) == 4 and len(ig) == 4, (len(gg), len(ig))
    # sequence top->bottom: name, owner, CCB, phone, web, email, diamond, foot
    seq = [('NAME', 'g', gg[0]), ('OWNER', 'g', gg[1]), ('CCB', 'v', ig[0]), ('PHONE', 'v', ig[1]), ('WEB', 'v', ig[2]), ('EMAIL', 'v', ig[3]), ('DIAMOND', 'g', gg[2]), ('FOOT', 'g', gg[3])]
    old = [(n, top_mm(x['y1']), top_mm(x['y0'])) for n, _, x in seq]
    old_gaps = [round(old[k+1][1] - old[k][2], 3) for k in range(7)]
    # contact baselines keep a uniform pitch: v03 pitch 4.7 mm -> v04 5.4 mm; group gaps get the rest
    ink = sum(b - t for _, t, b in old); avail = 50.8 - TOP_MARGIN - BOT_MARGIN - ink
    extra = avail - sum(old_gaps)
    add = [0, 0, 0.7, 0.7, 0.7, 0, 0, 0]       # per gap index: 0 name-owner,1 owner-ccb,2 ccb-phone,3 phone-web,4 web-email,5 email-diamond,6 diamond-foot
    rest = extra - 2.1
    w = {0: 0.24, 1: 0.33, 5: 0.30, 6: 0.13}
    for k, f in w.items(): add[k] = rest * f
    shifts = []; y = TOP_MARGIN
    for k, (n, t, b) in enumerate(old):
        shifts.append(y - t); y = y + (b - t) + (old_gaps[k] + add[k] if k < 7 else 0)
    new = [(n, t + s, b + s) for (n, t, b), s in zip(old, shifts)]
    new_gaps = [round(new[k+1][1] - new[k][2], 3) for k in range(7)]
    G, V = [None]*len(gold), [None]*len(ivory)
    for (n, which, grp), s in zip(seq, shifts):
        src, dst = (gold, G) if which == 'g' else (ivory, V)
        dy = -s * MM
        if n == 'PHONE':
            cl = xclusters(src, grp['ids']); assert len(cl) == 12, len(cl)   # 5 0 3 . 9 8 4 . 9 3 1 3
            T = PHONE_TRACK * MM; total = (cl[-1]['x1'] - cl[0]['x0']) + 11 * T
            x_start = CX - total / 2
            for k, c in enumerate(cl):
                dx = x_start + (c['x0'] - cl[0]['x0']) + k * T - c['x0']
                for i in c['ids']: dst[i] = shift(src[i], dx, dy)
        else:
            for i in grp['ids']: dst[i] = shift(src[i], 0, dy)
    assert all(x is not None for x in G + V)
    return dict(gold=G, ivory=V, old=old, new=new, old_gaps=old_gaps, new_gaps=new_gaps, shifts=[round(s, 3) for s in shifts],
                names=[n for n, _, _ in seq])

# ============================== build_plates.py ==============================
import sys, os, io, json, shutil, numpy as np, cv2, cairosvg
from PIL import Image
ID = 'PP-2026-0781'; OUT = ROOT + '/out'; os.makedirs(OUT, exist_ok=True)
def subs_of(fn): return parse_subpaths(read_stream(D + fn))
L = layout()
PL = {}
# ---- back plates v04 (geometry = v03/v01 glyph outlines, lines re-spaced, phone tracked)
PL['BACK_3-HF-179M_Gold_v04'] = dict(subs=L['gold'], fill=True, label='Back ply: HF-179M aged gold, flat. ANDRE CURTISS, OWNER + rules, diamond rule, OREGON • LICENSED • BONDED • INSURED. v04: lines re-spaced (more air), same type size.')
PL['BACK_3-HF-P92_Ivory_v04'] = dict(subs=L['ivory'], fill=True, label='Back ply: HF-P92 ivory pigment foil, flat (bright-white pigment if the customer picks B). Four contact lines; phone tracked 5 0 3 . 9 8 4 . 9 3 1 3. Second foil hit, registered to the gold.')
# ---- front plates: art unchanged from v03 (= v01 set A, v02 set B), re-versioned only
FR = [('FRONT_3-HF-179M-PATINA_TopPly_v04', 'PP-2026-0781_FRONT_3-HF-104-PATINA_TopPly_v01.pdf', 'Face ply: wordmark hot foil HF-179M aged gold + registered deboss + patina texture, ONE combo die, face ply pressed before lamination.'),
      ('FRONT_4-DEBOSS_TopPly_v04', 'PP-2026-0781_FRONT_4-DEBOSS_TopPly_v01.pdf', 'Face ply: registered deboss, same art as the HF-179M foil plate (combo die with foil + patina).'),
      ('FRONT_6-CUT_TopPly-window_v04A-WIDE', 'PP-2026-0781_FRONT_6-CUT_TopPly-window_v01.pdf', 'SET A ONLY (widened strip ~2.35 mm). Face ply ONLY: window cut. 0.25 pt CUT line. Pair with MIDDLE v04A-WIDE, never with set B.'),
      ('FRONT_6-CUT_TopPly-window_v04B-ORIGINAL', 'PP-2026-0781_FRONT_6-CUT_TopPly-window_v02.pdf', 'SET B ONLY (customer original strip ~1.2 mm). Face ply ONLY: window cut. 0.25 pt CUT line. Pair with MIDDLE v04B-ORIGINAL, never with set A.'),
      ('MIDDLE_3-HF-179M-PATINA_RevealBlock_v04A-WIDE', 'PP-2026-0781_MIDDLE_3-HF-104-PATINA_RevealBlock_v01.pdf', 'SET A ONLY. Middle ply, face side: solid HF-179M aged gold block under the window, patina-textured die. Cut A outline + spread.'),
      ('MIDDLE_3-HF-179M-PATINA_RevealBlock_v04B-ORIGINAL', 'PP-2026-0781_MIDDLE_3-HF-104-PATINA_RevealBlock_v02.pdf', 'SET B ONLY. Middle ply, face side: solid HF-179M aged gold block under the window, patina-textured die. Cut B outline + spread.')]
for n, src, lab in FR:
    head, subs, tail = subs_of(src)
    PL[n] = dict(subs=subs, fill=(tail[0] != 'S'), rule=('evenodd' if tail[0] == 'f*' else 'nonzero'), label=lab, src=src)
for n, p in PL.items():
    p.setdefault('rule', 'nonzero')
    body = '\n'.join('\n'.join(s) for s in p['subs'])
    stream = ('0 0 0 1 k\n' + body + ('\nf*' if p['rule'] == 'evenodd' else '\nf')) if p['fill'] else ('0 0 0 1 K\n0.25 w\n' + body + '\nS')
    if 'src' in p:   # front: keep the v03 content stream byte-identical
        stream = read_stream(D + p['src'])
    write_pdf(f'{OUT}/{ID}_{n}.pdf', stream, f'{ID}_{n}')
    d = stream_to_svgd(p['subs']); p['d'] = d
    el = (f'<path d="{d}" fill="#000" fill-rule="{p["rule"]}"/>' if p['fill'] else f'<path d="{d}" fill="none" stroke="#000" stroke-width="0.25"/>')
    open(f'{OUT}/{ID}_{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW:.3f}pt" height="{PH:.3f}pt" viewBox="0 0 {PW:.3f} {PH:.3f}"><!-- {ID}_{n} · {p["label"]} · trim 3.5x2 in at (4.5,4.5) pt, bleed 1/16 in · K100 vector only, no fonts, no images --> {el}</svg>')
# masters
def master(fn, comment, layers):
    body = ''.join(layers)
    open(fn, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW:.3f}pt" height="{PH:.3f}pt" viewBox="0 0 {PW:.3f} {PH:.3f}"><!-- {comment} --><rect x="{BL}" y="{BL}" width="{TRIM_W}" height="{TRIM_H}" fill="#151515"/>{body}</svg>')
master(f'{OUT}/{ID}_BACK_master_v04.svg', 'BACK master v04: gold = HF-179M aged gold, light = HF-P92 ivory (or bright white if picked). Card shown black; trim 3.5x2 in at (4.5,4.5) pt. Layout = customer mockup, lines re-spaced, phone tracked 5 0 3 . 9 8 4 . 9 3 1 3.',
       [f'<path d="{PL["BACK_3-HF-179M_Gold_v04"]["d"]}" fill="#a8894f"/>', f'<path d="{PL["BACK_3-HF-P92_Ivory_v04"]["d"]}" fill="#ece6d6"/>'])
for S in ('A-WIDE', 'B-ORIGINAL'):
    master(f'{OUT}/{ID}_FRONT_master_v04{S}.svg', f'FRONT master v04{S}: light gold = MIDDLE HF-179M reveal block (set {S[0]}), gold = FRONT_3 HF-179M wordmark foil+deboss+patina, red = FRONT_6 window cut (set {S[0]}). Never mix sets A and B.',
           [f'<path d="{PL["MIDDLE_3-HF-179M-PATINA_RevealBlock_v04"+S]["d"]}" fill="#d9c79a" fill-rule="{PL["MIDDLE_3-HF-179M-PATINA_RevealBlock_v04"+S]["rule"]}"/>',
            f'<path d="{PL["FRONT_3-HF-179M-PATINA_TopPly_v04"]["d"]}" fill="#a8894f" fill-rule="{PL["FRONT_3-HF-179M-PATINA_TopPly_v04"]["rule"]}"/>',
            f'<path d="{PL["FRONT_6-CUT_TopPly-window_v04"+S]["d"]}" fill="none" stroke="#e0312f" stroke-width="0.25"/>'])
shutil.copy(D + 'PP-2026-0781_PATINA-REF_600dpi_v01.png', f'{OUT}/{ID}_PATINA-REF_600dpi_v04.png')
# ---------------- checks
DPI = 2400; SC = DPI / 72
def mask(d, sc, rule='nonzero', stroke=False):
    W, H = int(round(PW * sc)), int(round(PH * sc))
    body = f'<path d="{d}" fill="none" stroke="#fff" stroke-width="0.25"/>' if stroke else f'<path d="{d}" fill="#fff" fill-rule="{rule}"/>'
    png = cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {PW} {PH}"><rect width="{PW}" height="{PH}" fill="#000"/>{body}</svg>'.encode())
    return np.array(Image.open(io.BytesIO(png)).convert('L')).astype(np.float32) / 255
def widths(m):
    b = (m > 0.5).astype(np.uint8); dt = cv2.distanceTransform(b, cv2.DIST_L2, 5)
    sk = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-6) & (dt > 0)
    w = 2 * dt[sk] / (DPI / 25.4); return w[w > 0]
def margins(m, sc):
    ys, xs = np.where(m > 0.5); bl = BL * sc; f = lambda v: round(float(v) / sc / MM, 2)
    return dict(L=f(xs.min() - bl), T=f(ys.min() - bl), R=f(bl + TRIM_W * sc - xs.max()), B=f(bl + TRIM_H * sc - ys.max()))
rep = dict(plates={})
masks = {}
for n, p in PL.items():
    m = mask(p['d'], SC, p['rule'], not p['fill']); masks[n] = m
    r = dict(margins_mm=margins(m, SC))
    if p['fill']:
        w = widths(m); r['stroke_mm'] = dict(min=round(float(w.min()), 3), p1=round(float(np.percentile(w, 1)), 3), p5=round(float(np.percentile(w, 5)), 3), p50=round(float(np.percentile(w, 50)), 3))
        r['under_0.10mm_share_pct'] = round(float((w < 0.10).mean() * 100), 2)
    raw = open(f'{OUT}/{ID}_{n}.pdf', 'rb').read()
    r['pdf'] = dict(images=raw.count(b'/Image') + raw.count(b'/XObject'), fonts=raw.count(b'/Font'), text_ops=raw.count(b' Tj') + raw.count(b'BT\n'), k100=raw.count(b'0 0 0 1 k') + raw.count(b'0 0 0 1 K'), trimbox='/TrimBox [4.5000 4.5000 256.5000 148.5000]' in raw.decode('latin1'))
    rep['plates'][n] = r
# back gold <-> ivory min gap
s6 = 600 / 72
gm = mask(PL['BACK_3-HF-179M_Gold_v04']['d'], s6) > 0.5; im = mask(PL['BACK_3-HF-P92_Ivory_v04']['d'], s6) > 0.5
dt = cv2.distanceTransform((~gm).astype(np.uint8), cv2.DIST_L2, 5)
rep['back_gold_to_ivory_min_gap_mm'] = round(float(dt[im].min()) / (600 / 25.4), 2)
# strip + spread per set
def strip_and_spread(S):
    cut = mask(PL['FRONT_6-CUT_TopPly-window_v04' + S]['d'], s6, stroke=True) > 0.3
    filled = cut.copy().astype(np.uint8); h, w = filled.shape
    ff = filled.copy(); cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 1)
    win = (ff == 0) | cut          # window interior + line
    blk = mask(PL['MIDDLE_3-HF-179M-PATINA_RevealBlock_v04' + S]['d'], s6, PL['MIDDLE_3-HF-179M-PATINA_RevealBlock_v04' + S]['rule']) > 0.5
    dtb = cv2.distanceTransform(blk.astype(np.uint8), cv2.DIST_L2, 5)
    spread = float(dtb[win].min()) / (600 / 25.4)
    # strip: in the middle 21 mm band, horizontal run of non-window between the two letters around card centre x
    ys, xs = np.where(win); cx = int(round((BL + TRIM_W / 2) * s6)); runs = []
    for y in range(ys.min(), ys.max()):
        row = win[y]; l = r_ = cx
        if row[cx]: continue
        while l > 0 and not row[l]: l -= 1
        while r_ < w - 1 and not row[r_]: r_ += 1
        if (r_ - l) / (600 / 25.4) < 6: runs.append((r_ - l - 1) / (600 / 25.4))
    runs = np.array(runs)
    return dict(strip_mm_median=round(float(np.median(runs)), 2), strip_mm_min=round(float(runs.min()), 2), strip_len_mm=round(len(runs) / (600 / 25.4), 1), block_spread_min_mm=round(spread, 2))
rep['set_A_WIDE'] = strip_and_spread('A-WIDE'); rep['set_B_ORIGINAL'] = strip_and_spread('B-ORIGINAL')
def cross(cutS, blkS):
    cut = mask(PL['FRONT_6-CUT_TopPly-window_v04' + cutS]['d'], s6, stroke=True) > 0.3
    ff = cut.astype(np.uint8).copy(); h, w = ff.shape; cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 1); win = (ff == 0) | cut
    blk = mask(PL['MIDDLE_3-HF-179M-PATINA_RevealBlock_v04' + blkS]['d'], s6, 'nonzero') > 0.5
    return round(float(cv2.distanceTransform(blk.astype(np.uint8), cv2.DIST_L2, 5)[win].min()) / (600 / 25.4), 2)
rep['cross_pair_spread_mm'] = dict(cutA_blkB=cross('A-WIDE', 'B-ORIGINAL'), cutB_blkA=cross('B-ORIGINAL', 'A-WIDE'))
rep['back_layout'] = dict(lines=L['names'], v03_gaps_mm=L['old_gaps'], v04_gaps_mm=L['new_gaps'], shifts_mm=L['shifts'],
                         v03_top_bottom_margin_mm=[round(L['old'][0][1], 2), round(50.8 - L['old'][-1][2], 2)], v04_top_bottom_margin_mm=[round(L['new'][0][1], 2), round(50.8 - L['new'][-1][2], 2)])
# identity check: front pdf streams byte-identical to their v01/v02 sources
rep['front_streams_identical_to_v03_source'] = all(read_stream(D + p['src']) == read_stream(f'{OUT}/{ID}_{n}.pdf') for n, p in PL.items() if 'src' in p)
json.dump(rep, open(f'{OUT}/{ID}_pressman_checks_v04.json', 'w'), indent=1)
print(json.dumps(rep, indent=1))

# ============================== render_lib.py ==============================
import sys, io, numpy as np, cv2, cairosvg
from PIL import Image, ImageDraw, ImageFont
L = layout()
OLD_G = parse_subpaths(read_stream(D + 'PP-2026-0781_BACK_3-HF-104_Gold_v01.pdf'))[1]
OLD_V = parse_subpaths(read_stream(D + 'PP-2026-0781_BACK_3-HF-P92_Ivory_v01.pdf'))[1]
def pieces():
    out = {}
    for tag, old, new in (('g', OLD_G, L['gold']), ('v', OLD_V, L['ivory'])):
        for i, (o, n) in enumerate(zip(old, new)):
            a = [float(x) for x in o[0].split()[:2]]; b = [float(x) for x in n[0].split()[:2]]
            key = (tag, round(b[0] - a[0], 3), round(b[1] - a[1], 3)); out.setdefault(key, []).append(i)
    return out
PIECES = pieces()
def rmask(subs, s, ox, oy, W, H):
    d = stream_to_svgd(subs)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#000"/><g transform="translate({ox},{oy}) scale({s})"><path d="{d}" fill="#fff"/></g></svg>'
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('L')).astype(np.float32) / 255
def find_card(img, box):
    """img np RGB; box rough (x0,y0,x1,y1) -> tight dark card rect"""
    x0, y0, x1, y1 = box; sub = img[y0:y1, x0:x1].mean(2) < 60
    rows = np.where(sub.sum(1) > sub.shape[1] * 0.5)[0]; cols = np.where(sub.sum(0) > sub.shape[0] * 0.5)[0]
    return x0 + cols.min(), y0 + rows.min(), x0 + cols.max() + 1, y0 + rows.max() + 1
def move_back(img, rect):
    """img: np uint8 RGB page; rect: card trim rect in px. Returns new page with back lines moved to v04."""
    x0, y0, x1, y1 = rect; W, H = x1 - x0, y1 - y0; s = W / TRIM_W
    card = img[y0:y1, x0:x1].astype(np.float32); lum = card.mean(2)
    allold = OLD_G + OLD_V
    best = None
    for dx in np.arange(-6, 6.5, 1.0):
        for dy in np.arange(-6, 6.5, 1.0):
            m = rmask(allold, s, -BL * s + dx, -BL * s + dy, W, H); sc = float((m * lum).sum())
            if best is None or sc > best[0]: best = (sc, dx, dy)
    for dx in np.arange(best[1] - 0.75, best[1] + 0.8, 0.25):
        for dy in np.arange(best[2] - 0.75, best[2] + 0.8, 0.25):
            m = rmask(allold, s, -BL * s + dx, -BL * s + dy, W, H); sc = float((m * lum).sum())
            if sc > best[0]: best = (sc, dx, dy)
    ox, oy = -BL * s + best[1], -BL * s + best[2]
    mall = rmask(allold, s, ox, oy, W, H)
    hole = cv2.dilate((mall > 0.02).astype(np.uint8), np.ones((17, 17), np.uint8))
    Hbig = cv2.dilate((mall > 0.02).astype(np.uint8), np.ones((35, 35), np.uint8)).astype(np.float32)
    keep = 1 - Hbig
    low = None
    for sg in (60, 30, 14):   # coarse to fine; finer scale only where it has enough clean support
        num = cv2.GaussianBlur(card * keep[..., None], (0, 0), sg); den = cv2.GaussianBlur(keep, (0, 0), sg)[..., None]
        est = num / np.maximum(den, 1e-6)
        if low is None: low = np.where(den > 1e-4, est, card[keep > 0].mean(0))
        else: wgt = np.clip((den - 0.15) / 0.25, 0, 1); low = low * (1 - wgt) + est * wgt
    hp = card - cv2.GaussianBlur(card, (0, 0), 4)
    cw = max(20, int(10.5 * MM * s))            # clean strip: left 10.5 mm of the card has no ink on any row
    xs = np.arange(W) % cw; xs = np.where((np.arange(W) // cw) % 2 == 1, cw - 1 - xs, xs)
    tex = hp[:, xs]
    hb = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 1.5)[..., None]
    bg = card * (1 - hb) + (low + tex) * hb
    out = bg.copy(); globals()['DBG'] = (bg.copy(), hole, mall)
    for (tag, dxp, dyp), ids in PIECES.items():
        src = OLD_G if tag == 'g' else OLD_V
        m = rmask([src[i] for i in ids], s, ox, oy, W, H)
        a = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (5, 5), 1.2); a = np.clip(a * 1.3, 0, 1)
        M = np.float32([[1, 0, dxp * s], [0, 1, -dyp * s]])
        srcT = cv2.warpAffine(card, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        aT = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        out = out * (1 - aT) + srcT * aT
    new = img.copy(); new[y0:y1, x0:x1] = np.clip(out, 0, 255).astype(np.uint8)
    return new, dict(align_px=(best[1], best[2]), s=s)

# ============================== pages_lib.py ==============================
import numpy as np
from PIL import Image, ImageDraw, ImageFont
BG = (246, 245, 241)
FD = '/usr/share/fonts/opentype/inter/'
def F(w, size): return ImageFont.truetype(FD + {'r': 'Inter-Regular.otf', 'm': 'Inter-Medium.otf', 'sb': 'Inter-SemiBold.otf', 'b': 'Inter-Bold.otf'}[w] + '', int(round(size)))
def ink_box(a, box, thr=200):
    x0, y0, x1, y1 = box; sub = a[y0:y1, x0:x1].mean(2) < thr
    ys, xs = np.where(sub)
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1) if len(xs) else None
def ink_color(a, box):
    x0, y0, x1, y1 = box; px = a[y0:y1, x0:x1].reshape(-1, 3); l = px.mean(1)
    sel = px[l <= np.percentile(l, 3)]; return tuple(int(v) for v in np.median(sel, 0))
def calibrate(a, box, text, w, thr=200):
    """size so that `text` in weight w matches the ink width in box; returns size, ink box, ink colour, anchor offset"""
    ib = ink_box(a, box, thr); target = ib[2] - ib[0]; best = None
    for s10 in range(80, 900, 2):
        s = s10 / 10; f = F(w, s); bb = f.getbbox(text)
        if best is None or abs((bb[2] - bb[0]) - target) < abs(best[1]): best = (s, (bb[2] - bb[0]) - target)
    return best[0], ib, ink_color(a, ib)
def repaint(img, clear_box, text, w, size, ink_top_left, color, ref_text=None, anchor='l', right=None):
    """clear box to BG, draw text so its ink top-left matches (x, y) of the original ink (using ref_text's top offset)"""
    d = ImageDraw.Draw(img); d.rectangle(clear_box, fill=BG)
    f = F(w, size); rb = f.getbbox(ref_text or text); nb = f.getbbox(text)
    x, y = ink_top_left
    if anchor == 'r':
        d.text((right - nb[2], y - rb[1]), text, font=f, fill=color)
    else:
        d.text((x - nb[0], y - rb[1]), text, font=f, fill=color)
def wrap(text, f, width):
    words = text.split(' '); lines = []; cur = ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if f.getbbox(t)[2] <= width: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

# ============================== build_pages.py ==============================
# ---- extract the v03 pages
import pymupdf as _fz
_os = __import__('os'); _os.makedirs(ROOT + '/work', exist_ok=True)
_d = _fz.open(ROOT + '/dl/PP-2026-0781_proof_v03_customer.pdf')
for _i, _p in enumerate(_d): _fz.Pixmap(_d, _p.get_images()[0][0]).save(f'{ROOT}/work/v03_page{_i+1}.png')
import sys, os, numpy as np
W = ROOT + '/work/'; OUT = ROOT + '/out/'; ID = 'PP-2026-0781'
APPROVE = 'Review the proof. Reply with any changes and we\'ll revise. When you\'re happy, click Approve Proof on your order page, or simply reply "approved". Nothing prints until you approve.'
PHONE = '5 0 3 . 9 8 4 . 9 3 1 3'
def bands(a, x0, x1, y0, y1, thr=160):
    col = a[y0:y1, x0:x1].mean(2) < thr; rows = np.where(col.sum(1) > 0)[0] + y0; out = []; s = p = rows[0]
    for r in rows[1:]:
        if r > p + 3: out.append((s, p + 1)); s = r
        p = r
    out.append((s, p + 1)); return out
# ================= PAGE 1
a = np.array(Image.open(W + 'v03_page1.png').convert('RGB'))
a, info1 = move_back(a, find_card(a, (1300, 250, 2560, 990)))
im = Image.fromarray(a)
# title
s, ib, c = calibrate(a, (1600, 50, 2520, 125), 'PROOF v3 · PP-2026-0781', 'sb')
repaint(im, (1600, 55, 2520, 122), 'PROOF v4 · PP-2026-0781', 'sb', s, (ib[0], ib[1]), c, ref_text='PROOF v3 · PP-2026-0781', anchor='r', right=ib[2])
a = np.array(im)
# body size from the STOCK row
bs, sib, bc = calibrate(a, (320, 1065, 2520, 1103), '48pt triple-thick: three through-dyed black uncoated sheets, laminated. Black edges, square corners.', 'r')
ls_, lib_, lc = calibrate(a, (90, 1070, 320, 1095), 'STOCK', 'r', thr=215)
print('body size', bs, bc, 'label', ls_, lc)
# BACK · IVORY row (band 1316-1343)
ivory_txt = f'CCB #251823 · {PHONE} · curtissconstruction.com · info@curtissconstruction.com in ivory pigment foil (P92), or bright white. Page 3.'
if F('r', bs).getbbox(ivory_txt)[2] > 2500 - 330:
    ivory_txt = f'Your four contact lines, phone set {PHONE}, in ivory pigment foil (P92) or bright white. Your pick, page 3.'
ivb = ink_box(a, (320, 1310, 2520, 1350))
repaint(im, (325, 1308, 2540, 1352), ivory_txt, 'r', bs, (ivb[0], ivb[1]), bc, ref_text='CCB #251823')
a = np.array(im)
# phone in the TEXT CHECK list
pb = ink_box(a, (170, 1658, 700, 1692))
ps, _, pc = calibrate(a, (170, 1658, 700, 1692), '[phone removed]', 'r')
repaint(im, (175, 1655, 900, 1695), PHONE, 'r', ps, (pb[0], pb[1]), pc, ref_text='[phone removed]')
a = np.array(im)
# approve box: clear below its label, write the approval line + picks
box_inner = (1372, 1512, 2484, 1806)
d = ImageDraw.Draw(im); bgw = tuple(int(v) for v in a[1700, 2400]); d.rectangle(box_inner, fill=bgw)
f = F('r', bs); y = 1522; lh = int(bs * 1.5)
for para in (APPROVE, 'Still your call: strip A or B (page 2, A is my pick) and ivory or white (page 3). No print without your strip pick.'):
    for ln in wrap(para, f, 2440 - 1390):
        d.text((1390, y), ln, font=f, fill=pc); y += lh
    y += int(lh * 0.45)
assert y < 1812, y
a = np.array(im)
# insert a NEW IN v4 row after BACK · IVORY: shift everything from the STRIP row down by one row pitch
P = 49; y0, y1 = 1356, 1832
a[y0 + P:y1 + P] = a[y0:y1].copy(); a[y0:y0 + P] = BG
im = Image.fromarray(a); d = ImageDraw.Draw(im)
lb = F('r', ls_); d.text((lib_[0], 1356 + 14 - lb.getbbox('NEW')[1]), 'NEW IN v4', font=lb, fill=lc)
fb = F('r', bs); d.text((sib[0], 1356 + 10 - fb.getbbox('More')[1]), 'More room between every line on the back, same type size and same layout as your mockup. Phone spaced out like you wrote it.', font=fb, fill=bc)
p1 = im.convert('RGB'); p1.save(OUT + f'{ID}_proof_v04_p1.jpg', quality=92); p1.save(W + 'v04_page1.png')
# ================= PAGE 2 (strip pick) unchanged content, re-versioned file
p2 = Image.open(W + 'v03_page2.png').convert('RGB'); p2.save(OUT + f'{ID}_strip-choice_v04.jpg', quality=92); p2.save(W + 'v04_page2.png')
# ================= PAGE 3 (back foil pick): both cards re-spaced, 'proof v3' -> 'proof v4'
a = np.array(Image.open(W + 'v03_page3.png').convert('RGB'))
a, _ = move_back(a, find_card(a, (60, 270, 1300, 1000)))
a, _ = move_back(a, find_card(a, (1320, 270, 2580, 1000)))
im = Image.fromarray(a)
nb = ink_box(a, (320, 1330, 1850, 1368))
ns, _, nc = calibrate(a, (320, 1330, 1850, 1368), 'Front, aged gold 179M, patina, cut and layout stay exactly as on proof v3.', 'r')
repaint(im, (325, 1326, 1860, 1372), 'Front, aged gold 179M, patina, cut and layout stay exactly as on proof v4.', 'r', ns, (nb[0], nb[1]), nc, ref_text='Front, aged gold 179M, patina, cut and layout stay exactly as on proof v3.')
p3 = im.convert('RGB'); p3.save(OUT + f'{ID}_back-foil-choice_v04.jpg', quality=92); p3.save(W + 'v04_page3.png')
# ================= PAGE 4 (alignment sheet): title v4, back thumbnail re-spaced, no price, 'proof v4'
a = np.array(Image.open(W + 'v03_page4.png').convert('RGB'))
a, _ = move_back(a, find_card(a, (680, 740, 1290, 1100)))
im = Image.fromarray(a)
t4 = 'ALIGNMENT SHEET · v3'; s4, ib4, c4 = calibrate(a, (1600, 50, 2520, 125), t4, 'sb')
repaint(im, (1600, 55, 2520, 122), 'ALIGNMENT SHEET · v4', 'sb', s4, (ib4[0], ib4[1]), c4, ref_text=t4, anchor='r', right=ib4[2])
a = np.array(im)
o_old = '5,000 business cards · 3.5 × 2 in · 48pt black triplex · paid $3,221.25 (taxes, ground shipping, dies, proofs included)'
ob = ink_box(a, (260, 295, 2520, 325)); os_, _, oc = calibrate(a, (260, 295, 2520, 325), o_old, 'r')
repaint(im, (262, 292, 2520, 328), '5,000 business cards · 3.5 × 2 in · 48pt black triplex · taxes, ground shipping, dies and proofs included', 'r', os_, (ob[0], ob[1]), oc, ref_text=o_old)
a = np.array(im)
cb = bands(a, 1335, 2520, 1395, 1470, thr=200); print('caption bands', cb)
l2 = cb[-1]; c_old = 'gold, go by the 179M photo and page 1; proof v3 is the reference for sizes, the strip and the back.'
c2b = ink_box(a, (1335, l2[0] - 2, 2520, l2[1] + 2), thr=200); cs, _, cc = calibrate(a, (1335, l2[0] - 2, 2520, l2[1] + 2), c_old, 'r', thr=200)
repaint(im, (1336, l2[0] - 4, 2520, l2[1] + 5), c_old.replace('proof v3', 'proof v4'), 'r', cs, (c2b[0], c2b[1]), cc, ref_text=c_old)
p4 = im.convert('RGB'); p4.save(OUT + f'{ID}_alignment-sheet_v04.jpg', quality=92); p4.save(W + 'v04_page4.png')
# ================= customer PDF (4 pages, same page size as v03)
import pymupdf as fitz
doc = fitz.open(); ref = fitz.open(ROOT + '/dl/PP-2026-0781_proof_v03_customer.pdf')
for i, fn in enumerate([f'{ID}_proof_v04_p1.jpg', f'{ID}_strip-choice_v04.jpg', f'{ID}_back-foil-choice_v04.jpg', f'{ID}_alignment-sheet_v04.jpg']):
    r = ref[i].rect; pg = doc.new_page(width=r.width, height=r.height); pg.insert_image(pg.rect, filename=OUT + fn)
doc.set_metadata({'title': 'PP-2026-0781 proof v4 · Curtiss Construction', 'author': 'Peppermint', 'creator': 'Peppermint proofing'})
doc.save(OUT + f'{ID}_proof_v04_customer.pdf', deflate=True)
print('ok', info1)

# ============================== build_key.py ==============================
import sys, json, numpy as np
OUT = ROOT + '/out/'; ID = 'PP-2026-0781'
R = json.load(open(OUT + f'{ID}_pressman_checks_v04.json'))
a = np.array(Image.open(ROOT + '/dl/PP-2026-0781_production-key_v01.jpg').convert('RGB'))
im = Image.fromarray(a)
t = 'PRODUCTION KEY · PP-2026-0781 · plates v01'
s, ib, c = calibrate(a, (1300, 50, 2520, 125), t, 'sb')
repaint(im, (1300, 55, 2520, 122), 'PRODUCTION KEY · PP-2026-0781 · plates v04', 'sb', s, (ib[0], ib[1]), c, ref_text=t, anchor='r', right=ib[2])
d = ImageDraw.Draw(im); d.rectangle((90, 205, 2520, 1765), fill=BG)
fH, fD, fM, fS = F('sb', 22), F('r', 19.5), F('r', 19), F('sb', 24)
ink, mute = (24, 22, 20), (112, 106, 100)
def met(n):
    p = R['plates'][n]; m = p['margins_mm']; out = f"trim margin min {min(m.values()):.1f} mm  ·  images {p['pdf']['images']}  ·  fonts {p['pdf']['fonts']}  ·  live text {p['pdf']['text_ops']}  ·  K100 vector"
    if 'stroke_mm' in p: out += f"  ·  stroke p5 {p['stroke_mm']['p5']:.3f} / median {p['stroke_mm']['p50']:.2f} mm"
    return out
L = R['back_layout']
rows = [
 ('SHARED (every build)', None, None),
 (f'{ID}_FRONT_3-HF-179M-PATINA_TopPly_v04.pdf / .svg', 'Face ply: wordmark hot foil HF-179M aged gold + registered deboss + patina texture, ONE combo die, pressed before lamination. Art identical to v03.', 'FRONT_3-HF-179M-PATINA_TopPly_v04'),
 (f'{ID}_FRONT_4-DEBOSS_TopPly_v04.pdf / .svg', 'Face ply: registered deboss, same art as FRONT_3 (combo die with the 179M foil + patina). Art identical to v03.', 'FRONT_4-DEBOSS_TopPly_v04'),
 (f'{ID}_BACK_3-HF-179M_Gold_v04.pdf / .svg', 'Back ply: HF-179M aged gold, flat. Name, OWNER + rules, diamond rule, OREGON line. NEW v04: lines re-spaced, same type size.', 'BACK_3-HF-179M_Gold_v04'),
 (f'{ID}_BACK_3-HF-P92_Ivory_v04.pdf / .svg', 'Back ply: HF-P92 ivory pigment foil, flat (bright-white pigment roll if the customer picks B). NEW v04: re-spaced, phone tracked.', 'BACK_3-HF-P92_Ivory_v04'),
 (f'{ID}_BACK_master_v04.svg  ·  {ID}_PATINA-REF_600dpi_v04.png', 'Back master (gold + ivory on black, reference only). Patina reference for both front 179M dies (fine crackle, ~0.8-1.0 mm cells, low relief).', None),
 ('SET A · WIDENED STRIP (recommended)', None, None),
 (f'{ID}_FRONT_6-CUT_TopPly-window_v04A-WIDE.pdf / .svg  +  MIDDLE_3-HF-179M-PATINA_RevealBlock_v04A-WIDE.pdf / .svg', f"Strip {R['set_A_WIDE']['strip_mm_median']} mm median ({R['set_A_WIDE']['strip_mm_min']} min). Block covers cut A with {R['set_A_WIDE']['block_spread_min_mm']} mm min spread. Master: FRONT_master_v04A-WIDE.svg.", 'FRONT_6-CUT_TopPly-window_v04A-WIDE'),
 ('SET B · CUSTOMER ORIGINAL STRIP', None, None),
 (f'{ID}_FRONT_6-CUT_TopPly-window_v04B-ORIGINAL.pdf / .svg  +  MIDDLE_3-HF-179M-PATINA_RevealBlock_v04B-ORIGINAL.pdf / .svg', f"Strip {R['set_B_ORIGINAL']['strip_mm_median']} mm median ({R['set_B_ORIGINAL']['strip_mm_min']} min). Block covers cut B with {R['set_B_ORIGINAL']['block_spread_min_mm']} mm min spread. Master: FRONT_master_v04B-ORIGINAL.svg.", 'FRONT_6-CUT_TopPly-window_v04B-ORIGINAL'),
]
y = 225
for h, desc, key in rows:
    if desc is None:
        d.text((100, y + 8), h, font=fS, fill=(150, 60, 50) if 'SET' in h else ink); y += 50; continue
    d.text((100, y), h, font=fH, fill=ink); y += 32
    d.text((100, y), desc, font=fD, fill=mute); y += 29
    if key: d.text((100, y), met(key), font=fM, fill=ink); y += 29
    y += 18
notes = [
 f"NEVER MIX SETS. Cut A with block B (or B with A) drops the gold spread to {R['cross_pair_spread_mm']['cutA_blkB']} mm. Release only the set the customer picks; no print until he picks.",
 'Gold = HF-179M aged gold on every gold hit (middle-ply block, face wordmark, back gold); customer pick on record. If he switches to 176-2M, swap the roll only; plates do not change.',
 f"Back v04: gaps between lines v03 {', '.join(f'{g:.2f}' for g in L['v03_gaps_mm'])} mm  ->  v04 {', '.join(f'{g:.2f}' for g in L['v04_gaps_mm'])} mm. Top/bottom margin {L['v03_top_bottom_margin_mm'][0]}/{L['v03_top_bottom_margin_mm'][1]} -> {L['v04_top_bottom_margin_mm'][0]}/{L['v04_top_bottom_margin_mm'][1]} mm (safe area 3.0).",
 'Phone set exactly as the customer wrote it: 5 0 3 . 9 8 4 . 9 3 1 3 (+0.80 mm tracking between every character). Glyphs, sizes and every word unchanged from v03.',
 f"PAY-ATTENTION (House Spec v2, flag not block): back gold serif tips/hairlines p5 {R['plates']['BACK_3-HF-179M_Gold_v04']['stroke_mm']['p5']:.3f} mm, under the 0.1 mm floor; same art as v03, rules 0.30 mm. Ivory hairlines p5 {R['plates']['BACK_3-HF-P92_Ivory_v04']['stroke_mm']['p5']:.3f} mm.",
 f"Order: stamp middle ply (179M + patina) and face ply (179M + deboss + patina, one strike) BEFORE lamination; window-cut the face ply only; laminate; trim. Back: 179M then P92, min gap gold<->ivory {R['back_gold_to_ivory_min_gap_mm']} mm.",
 'Front plates are byte-identical to v03 (renamed only). Plates: K100 vector, no images, no fonts, no live text, TrimBox 3.5 x 2 in, 1/16 in bleed.',
]
y += 6
for n in notes:
    for k, ln in enumerate(wrap(n, fD, 2400)):
        if k == 0: d.text((100, y), '•', font=fD, fill=ink)
        d.text((128, y), ln, font=fD, fill=ink); y += 29
    y += 8
assert y < 1760, y
im = im.convert('RGB'); im.save(OUT + f'{ID}_production-key_v04.png')
im.save(OUT + f'{ID}_production-key_v04.pdf', resolution=250)
print('key ok', y)

# ============================== fix (coordinator, 9 Oct): TIMING line 'An estimate' -> 'A target' (banned customer word) ==============================
import sys, numpy as np
OUT = ROOT + '/out/'; W = ROOT + '/work/'; ID = 'PP-2026-0781'
a = np.array(Image.open(W + 'v04_page4.png').convert('RGB')); im = Image.fromarray(a)
old = 'About 4 weeks from proof approval to delivery. An estimate, not a promise; we\'ll keep you posted.'
box = (260, 340, 2520, 375)
ib = ink_box(a, box); s, _, c = calibrate(a, box, old, 'r'); print(ib, s, c)
repaint(im, (262, ib[1] - 4, 2520, ib[3] + 4), old.replace('An estimate', 'A target'), 'r', s, (ib[0], ib[1]), c, ref_text=old)
p4 = im.convert('RGB'); p4.save(OUT + f'{ID}_alignment-sheet_v04.jpg', quality=92); p4.save(W + 'v04_page4.png')
import pymupdf as fitz
doc = fitz.open(); ref = fitz.open(ROOT + '/dl/PP-2026-0781_proof_v03_customer.pdf')
for i, fn in enumerate([f'{ID}_proof_v04_p1.jpg', f'{ID}_strip-choice_v04.jpg', f'{ID}_back-foil-choice_v04.jpg', f'{ID}_alignment-sheet_v04.jpg']):
    r = ref[i].rect; pg = doc.new_page(width=r.width, height=r.height); pg.insert_image(pg.rect, filename=OUT + fn)
doc.set_metadata({'title': 'PP-2026-0781 proof v4 · Curtiss Construction', 'author': 'Peppermint', 'creator': 'Peppermint proofing'})
doc.save(OUT + f'{ID}_proof_v04_customer.pdf', deflate=True)
