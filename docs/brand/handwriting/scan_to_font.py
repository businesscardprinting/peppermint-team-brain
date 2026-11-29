"""Peppermint Hand: photos of the filled template -> OTF + WOFF2.
usage: python3 scan_to_font.py out_dir photo1.jpg photo2.jpg [...]
Pages are recognised from their corner markers, so photo order doesn't matter."""
import sys, os, numpy as np, cv2
from PIL import Image, ImageOps
from scipy import ndimage as ndi
import potrace
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from charset import PAGES, COLS
import make_template as T

S = 4.0                                   # px per pt in the rectified page
PW, PH = int(T.W*S), int(T.H*S)
CAP_UNITS = 700                           # cap line height in font units

def corners_pt():
    M, MS, W, H = T.M, T.MS, T.W, T.H
    # outer corner of each marker, in PDF points (origin bottom-left) -> image coords (origin top-left)
    pts = [(M, H-M), (W-M, H-M), (W-M, M), (M, M)]
    return np.float32([(x*S, (H-y)*S) for x, y in pts])

def rectify(path):
    img = np.asarray(ImageOps.exif_transpose(Image.open(path)).convert('RGB'))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    det = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50))
    cs, ids, _ = det.detectMarkers(gray)
    if ids is None or len(ids) < 4: raise SystemExit(f"{path}: found {0 if ids is None else len(ids)} of 4 corner markers; retake with all four corners in frame")
    ids = ids.flatten(); page = int(ids.min()) // 4
    src = []
    for mi in range(4):
        k = list(ids).index(page*4+mi)
        src.append(cs[k][0][mi])          # aruco corner order TL,TR,BR,BL matches marker position
    Hm = cv2.getPerspectiveTransform(np.float32(src), corners_pt())
    return page, cv2.warpPerspective(img, Hm, (PW, PH), flags=cv2.INTER_CUBIC, borderValue=(255,255,255))

def ink(cell):
    a = cell.astype(np.float32)
    bg = np.stack([ndi.maximum_filter(ndi.uniform_filter(a[..., c], 9), 61) for c in range(3)], -1) + 1
    r = a[..., 0]/bg[..., 0]             # guides are light red, so the red channel ignores them
    m = (1-r) > 0.38
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    if n == 0: return m
    sizes = ndi.sum(m, lab, range(1, n+1))
    keep = np.zeros(n+1, bool); keep[1:] = sizes >= 25
    edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    for e in edge: keep[e] = False
    return keep[lab]

def outline(mask):
    return potrace.Bitmap(~mask).trace(turdsize=20, alphamax=1.0, opticurve=True, opttolerance=0.25)

GLYPHNAMES = {}
def gname(ch, alt=False):
    import unicodedata
    base = {' ':'space'}.get(ch) or (ch if ch.isalnum() and ch.isascii() else 'uni%04X' % ord(ch))
    return base + ('.alt' if alt else '')

def harvest(photos):
    glyphs = {}
    unit = CAP_UNITS / (0.42*T.CH*S)      # font units per rectified px
    for p in photos:
        page, img = rectify(p)
        for k, ch in enumerate(PAGES[page]):
            if ch is None: continue
            alt = page == 1 and 28 <= k < 54
            r, col = divmod(k, COLS)
            x0 = (T.GX0 + col*T.CW + 7)*S; x1 = (T.GX0 + (col+1)*T.CW - 7)*S
            ytop = (T.H - (T.GY0 + T.GH - r*T.CH) + 15)*S      # skip the label strip
            ybot = (T.H - (T.GY0 + T.GH - (r+1)*T.CH) - 7)*S
            base_y = (T.H - (T.GY0 + T.GH - (r+1)*T.CH + T.CH*0.30))*S
            cell = img[int(ytop):int(ybot), int(x0):int(x1)]
            m = ink(cell)
            if m.sum() < 30: continue
            ys, xs = np.where(m)
            glyphs[gname(ch, alt)] = dict(ch=ch, alt=alt, paths=outline(m), xmin=xs.min(), xmax=xs.max(),
                                          ox=x0, oy=ytop, base=base_y, unit=unit)
    return glyphs

def draw(g, pen, lsb=45):
    u = g['unit']
    def P(pt):   # cell px -> font units, baseline at y=0, xmin at lsb
        return (lsb + (pt.x - g['xmin'])*u, (g['base'] - (g['oy'] + pt.y))*u)
    for c in g['paths']:
        pen.moveTo(P(c.start_point))
        for s in c.segments:
            if s.is_corner: pen.lineTo(P(s.c)); pen.lineTo(P(s.end_point))
            else: pen.curveTo(P(s.c1), P(s.c2), P(s.end_point))
        pen.closePath()
    return int(round(2*lsb + (g['xmax']-g['xmin'])*u))

def build(glyphs, out, family="Peppermint Hand"):
    order = ['.notdef', 'space'] + sorted(glyphs)
    fb = FontBuilder(1000, isTTF=False)
    fb.setupGlyphOrder(order)
    cmap = {ord(g['ch']): n for n, g in glyphs.items() if not g['alt']}; cmap[32] = 'space'
    fb.setupCharacterMap(cmap)
    cs, metrics = {}, {}
    for n in order:
        pen = T2CharStringPen(0, None)
        if n in glyphs: w = draw(glyphs[n], pen)
        else: w = 280 if n == 'space' else 500
        if n == '.notdef':
            pen.moveTo((50,0)); pen.lineTo((450,0)); pen.lineTo((450,700)); pen.lineTo((50,700)); pen.closePath()
        cs[n] = pen.getCharString(); metrics[n] = (w, 0)
    fb.setupCFF(family.replace(' ', ''), {"FullName": family}, cs, {})
    fb.setupHorizontalMetrics({n: (w, cs[n].calcBounds(None)[0] if cs[n].calcBounds(None) else 0) for n, (w, _) in metrics.items()})
    fb.setupHorizontalHeader(ascent=900, descent=-300)
    fb.setupNameTable({"familyName": family, "styleName": "Regular", "uniqueFontIdentifier": family+" v1", "version": "Version 1.000", "copyright": "Handwriting of Austin Terrill, Peppermint"})
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-300, usWinAscent=950, usWinDescent=320, sxHeight=417, sCapHeight=700)
    fb.setupPost()
    alts = sorted(n[:-4] for n in glyphs if n.endswith('.alt'))
    if alts:
        # second of a double letter (pp, ee, ll, tt...) and every other repeat of a letter take the alternate
        rules = "\n".join(f"  sub {b} {b}' by {b}.alt;" for b in alts)
        fb.addOpenTypeFeatures(f"feature calt {{\n{rules}\n}} calt;\nfeature salt {{\n" + "\n".join(f"  sub {b} by {b}.alt;" for b in alts) + "\n} salt;\n")
    os.makedirs(out, exist_ok=True)
    otf = os.path.join(out, "PeppermintHand-Regular.otf"); fb.save(otf)
    from fontTools.ttLib import TTFont
    f = TTFont(otf); f.flavor = 'woff2'; f.save(otf.replace('.otf', '.woff2'))
    return otf, len(glyphs)

if __name__ == "__main__":
    out, photos = sys.argv[1], sys.argv[2:]
    otf, n = build(harvest(photos), out)
    print(f"wrote {otf} with {n} glyphs (+ .woff2)")
