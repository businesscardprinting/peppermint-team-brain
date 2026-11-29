"""Font outlines -> shapely geometry (pt units, y down). Static instances cut from the Google variable fonts."""
import os, functools
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely.ops import unary_union

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(D, 'fonts')
SRC = {'corm': 'CormorantGaramond%5Bwght%5D.ttf', 'mont': 'Montserrat%5Bwght%5D.ttf'}


@functools.lru_cache(None)
def font(fam, wght):
    p = os.path.join(FD, f'{fam}-{wght}.ttf')
    if not os.path.exists(p):
        f = TTFont(os.path.join(FD, SRC[fam]))
        instancer.instantiateVariableFont(f, {'wght': wght}, inplace=True)
        from fontTools.ttLib.removeOverlaps import removeOverlaps
        removeOverlaps(f)   # variable-font glyphs keep overlapping contours; merge them (nonzero) before even-odd outlining
        f.save(p)
    return TTFont(p)


class FlatPen(BasePen):
    def __init__(self, gs, steps=10):
        super().__init__(gs); self.rings = []; self.cur = []; self.steps = steps
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                             u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append((u*u*p0[0] + 2*u*t*p1[0] + t*t*p2[0], u*u*p0[1] + 2*u*t*p1[1] + t*t*p2[1]))
    def _closePath(self):
        if len(self.cur) >= 3: self.rings.append(self.cur)
        self.cur = []
    _endPath = _closePath


def glyph_geom(f, gname):
    gs = f.getGlyphSet(); pen = FlatPen(gs); gs[gname].draw(pen)
    g = None
    for r in pen.rings:
        pg = Polygon(r).buffer(0)
        if pg.is_empty: continue
        g = pg if g is None else g.symmetric_difference(pg)
    return g


def metrics(fam, wght):
    f = font(fam, wght); upm = f['head'].unitsPerEm; os2 = f['OS/2']
    return dict(upm=upm, cap=os2.sCapHeight / upm, xh=os2.sxHeight / upm)


def text_geom(text, fam, wght, size, x=0.0, y=0.0, track=0.0, align='l', kern=True, lnum=True):
    """baseline at y (y down), tracking in em. Returns (geom, advance width excluding trailing track)."""
    f = font(fam, wght); upm = f['head'].unitsPerEm; cmap = f.getBestCmap(); hmtx = f['hmtx']
    s = size / upm
    names = [cmap[ord(c)] for c in text]
    if lnum:   # lining figures (the approved layout uses lining numerals; Cormorant Garamond defaults to old-style)
        go = set(f.getGlyphOrder()); names = [n + '.lf' if (n + '.lf') in go else n for n in names]
    # GPOS pair kerning (simple pair adjustment, format 1 and 2)
    kerns = pair_kerning(f) if kern else {}
    pos = []; cx = 0.0
    for i, n in enumerate(names):
        pos.append(cx)
        cx += hmtx[n][0]
        if i + 1 < len(names):
            cx += kerns.get((n, names[i + 1]), 0) + track * upm
    width = cx * s
    x0 = x if align == 'l' else (x - width if align == 'r' else x - width / 2)
    parts = []
    from shapely import affinity
    for n, px in zip(names, pos):
        g = glyph_cache(fam, wght, n)
        if g is None or g.is_empty: continue
        parts.append(affinity.affine_transform(g, [s, 0, 0, -s, x0 + px * s, y]))
    return unary_union(parts), width, x0


@functools.lru_cache(None)
def glyph_cache(fam, wght, n):
    return glyph_geom(font(fam, wght), n)


@functools.lru_cache(None)
def _pk(fid):
    return {}


_KC = {}
class _Kern:
    def __init__(self, f):
        self.subs = []; self.cache = {}
        if 'GPOS' not in f: return
        gpos = f['GPOS'].table
        for fr in gpos.FeatureList.FeatureRecord:
            if fr.FeatureTag != 'kern': continue
            for idx in fr.Feature.LookupListIndex:
                lk = gpos.LookupList.Lookup[idx]
                for st in lk.SubTable:
                    if lk.LookupType == 9: st = st.ExtSubTable
                    if hasattr(st, 'PairSet') or hasattr(st, 'Class1Record'): self.subs.append(st)
    def get(self, pair, d=0):
        if pair in self.cache: return self.cache[pair]
        g1, g2 = pair; val = 0
        for st in self.subs:
            cov = st.Coverage.glyphs
            if g1 not in cov: continue
            if st.Format == 1:
                ps = st.PairSet[cov.index(g1)]
                hit = [p for p in ps.PairValueRecord if p.SecondGlyph == g2]
                if hit:
                    v = hit[0].Value1; val = getattr(v, 'XAdvance', 0) if v else 0; break
            else:
                c1 = st.ClassDef1.classDefs.get(g1, 0); c2 = st.ClassDef2.classDefs.get(g2, 0)
                v = st.Class1Record[c1].Class2Record[c2].Value1; a = getattr(v, 'XAdvance', 0) if v else 0
                if a: val = a; break
        self.cache[pair] = val or 0
        return self.cache[pair]
def pair_kerning(f):
    if id(f) not in _KC: _KC[id(f)] = _Kern(f)
    return _KC[id(f)]
