"""Scan print-ready PDFs for template artifacts (cut/trim/safety/bleed lines, guide layers, extra pages)."""
import sys, os, re, json, subprocess, tempfile
import numpy as np, pikepdf
from PIL import Image
KEY = re.compile(r'(cut|die|trim|safe|safety|bleed|guide|kiss|crease|thru|contour|dieline|template)', re.I)
def names(pdf):
    out = set()
    try:
        oc = pdf.Root.get('/OCProperties')
        if oc is not None:
            for g in oc.get('/OCGs', []): out.add(('layer', str(g.get('/Name'))))
    except Exception: pass
    for pg in pdf.pages:
        try:
            for k, cs in (pg.Resources.get('/ColorSpace') or {}).items():
                if isinstance(cs, pikepdf.Array) and len(cs) > 1 and str(cs[0]) in ('/Separation', '/DeviceN'):
                    nm = cs[1]
                    for n in (nm if isinstance(nm, pikepdf.Array) else [nm]): out.add(('spot', str(n)))
        except Exception: pass
    return out
def ring_line(a, poly, w):
    """Thin line along this outline? At each point look within +/-w px for a pixel that differs
    from the pixels 2w+1 px further in AND further out (a stroke, not an edge between two areas)."""
    hits = n = 0
    H, W = a.shape[:2]
    for (x, y, nx, ny) in poly:
        def px(dx):
            xx, yy = int(round(x + nx * dx)), int(round(y + ny * dx))
            return a[yy, xx] if (0 <= xx < W and 0 <= yy < H) else None
        far_in, far_out = px(-(2 * w + 2)), px(2 * w + 2)
        if far_in is None or far_out is None: continue
        n += 1
        for k in range(-w, w + 1):
            p = px(k)
            if p is None: continue
            if p.min() < 215 and np.abs(p - far_in).max() > 50 and np.abs(p - far_out).max() > 50:
                hits += 1; break
    return hits / n if n >= 40 else 0.0
def rect_poly(x0, y0, x1, y1, step=3):
    p = []
    for x in np.arange(x0, x1, step): p += [(x, y0, 0, -1), (x, y1, 0, 1)]
    for y in np.arange(y0, y1, step): p += [(x0, y, -1, 0), (x1, y, 1, 0)]
    return p
def circ_poly(cx, cy, r, n=720):
    t = np.linspace(0, 2*np.pi, n, endpoint=False)
    return [(cx + r*np.cos(a), cy + r*np.sin(a), np.cos(a), np.sin(a)) for a in t]
def scan(path, dpi=300):
    res = {'file': os.path.basename(path), 'flags': []}
    try: pdf = pikepdf.open(path)
    except Exception as e: res['flags'].append(f'unreadable:{e}'); return res
    n = len(pdf.pages); res['pages'] = n
    if n > 1: res['flags'].append(f'{n} pages')
    for kind, nm in names(pdf):
        if KEY.search(nm): res['flags'].append(f'{kind} named {nm}')
    pg = pdf.pages[0]
    mb = [float(v) for v in pg.MediaBox]; tb = [float(v) for v in (pg.get('/TrimBox') or pg.MediaBox)]
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-singlefile', '-f', '1', '-l', '1', path, td + '/p'], capture_output=True)
        try: a = np.asarray(Image.open(td + '/p.png').convert('RGB')).astype(int)
        except Exception: res['flags'].append('render failed'); return res
    s = dpi / 72; H = a.shape[0]
    X0, Y1 = (tb[0]-mb[0])*s, H - (tb[1]-mb[1])*s
    X1, Y0 = (tb[2]-mb[0])*s, H - (tb[3]-mb[1])*s
    w = max(2, round(0.6 * s))  # ~0.6 pt either side
    insets = {'trim': 0, '1/16in': -4.5, '1/8in safety': -9, '3mm safety': -8.5, 'bleed edge 1/16': 4.5}
    for lab, d in insets.items():
        dd = d * s
        r = ring_line(a, rect_poly(X0 - dd, Y0 - dd, X1 + dd, Y1 + dd), w)
        if r > 0.85: res['flags'].append(f'line on {lab} rectangle ({r:.0%} of outline)')
    cx, cy, R = (X0 + X1) / 2, (Y0 + Y1) / 2, min(X1 - X0, Y1 - Y0) / 2
    for lab, d in insets.items():
        r = ring_line(a, circ_poly(cx, cy, R + d * s), w)
        if r > 0.65: res['flags'].append(f'line on {lab} circle ({r:.0%})')
    nm = res['file'].upper()
    mask = any(k in nm for k in ('_LP-', '-HF-', '_HF-', 'SPOTUV', 'RAISEDUV', 'EMBOSS', 'DEBOSS', '-WHITE', '_WHITE', '-PMS', 'FOIL', 'RF-SCX', 'THERMO'))
    if mask:
        chroma = (a.max(2) - a.min(2) > 40).mean()
        if chroma > 0.0005: res['flags'].append(f'mask plate has colour ({chroma:.2%})')
    return res

# ---- vector check: stroked paths whose bbox matches the trim / safety / bleed outline ----
def _mul(m, n):
    a,b,c,d,e,f = m; A,B,C,D,E,F = n
    return [a*A+b*C, a*B+b*D, c*A+d*C, c*B+d*D, e*A+f*C+E, e*B+f*D+F]
def _pt(m, x, y): return (m[0]*x+m[2]*y+m[4], m[1]*x+m[3]*y+m[5])
def stroked_outlines(pdf):
    out = []
    def walk(obj, ctm, depth=0):
        if depth > 4: return
        try: ops = pikepdf.parse_content_stream(obj)
        except Exception: return
        stack = []; cur = []
        res = obj.get('/Resources') if hasattr(obj, 'get') else None
        for operands, op in ops:
            s = str(op)
            if s == 'q': stack.append(ctm)
            elif s == 'Q': ctm = stack.pop() if stack else ctm
            elif s == 'cm': ctm = _mul([float(v) for v in operands], ctm)
            elif s in ('m', 'l', 'c', 'v', 'y'):
                v = [float(x) for x in operands]
                cur += [_pt(ctm, v[i], v[i+1]) for i in range(0, len(v), 2)]
            elif s == 're':
                x, y, w, h = [float(v) for v in operands]
                cur += [_pt(ctm, x, y), _pt(ctm, x+w, y+h), _pt(ctm, x+w, y), _pt(ctm, x, y+h)]
            elif s in ('S', 's', 'B', 'B*', 'b', 'b*'):
                if cur:
                    xs = [p[0] for p in cur]; ys = [p[1] for p in cur]
                    out.append((min(xs), min(ys), max(xs), max(ys)))
                cur = []
            elif s in ('f', 'F', 'f*', 'n', 'W', 'W*'):
                if s != 'W' and s != 'W*': cur = []
            elif s == 'Do' and res is not None:
                try:
                    xo = res.XObject[operands[0]]
                    if str(xo.get('/Subtype')) == '/Form':
                        m = [float(v) for v in xo.get('/Matrix', [1,0,0,1,0,0])]
                        walk(xo, _mul(m, ctm), depth+1)
                except Exception: pass
    for pg in pdf.pages[:1]:
        walk(pg, [1,0,0,1,0,0])
    return out
def vector_flags(path):
    flags = []
    try: pdf = pikepdf.open(path)
    except Exception: return flags
    pg = pdf.pages[0]; tb = [float(v) for v in (pg.get('/TrimBox') or pg.MediaBox)]
    for (x0, y0, x1, y1) in stroked_outlines(pdf):
        for lab, d in {'trim': 0, '1/16in inside': 4.5, '1/8in safety': 9, '3mm safety': 8.5, '1/16in bleed': -4.5, '1/8in bleed': -9}.items():
            T = (tb[0]+d, tb[1]+d, tb[2]-d, tb[3]-d)
            if all(abs(u - v) < 1.2 for u, v in zip((x0, y0, x1, y1), T)):
                flags.append(f'stroked outline = {lab}'); break
    return sorted(set(flags))

if __name__ == '__main__':
    out = []
    for p in sys.argv[1:]:
        r = scan(p); r['flags'] += vector_flags(p); out.append(r)
    print(json.dumps(out))
