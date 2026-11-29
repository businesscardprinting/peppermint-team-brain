#!/usr/bin/env python3
"""PP-2026-0768 plates v03: Rotunda stretched 15% vertically from its base line (customer 6 Oct 14:06 UTC).
Only FRONT_2-DEBOSS-BLIND changes. FRONT_1, BACK_1, BACK_2 are the v02/v02b art, re-versioned (SVG bytes identical,
PDF content stream identical, only the PDF /Title renamed)."""
import os, sys, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import front0768_v3 as f
from shapely.geometry import Polygon

ROT_S = float(os.environ.get('ROT_S', '1.15'))
DL, OUT = 'dl', 'out'
P = 'PP-2026-0768_'

def plate_pdf_poly(rings, path):
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    W, H, BL = f.W, f.H, f.BL
    PW, PH = (W + 2 * BL) * mm, (H + 2 * BL) * mm
    c = canvas.Canvas(path, pagesize=(PW, PH), pageCompression=1)
    fname = os.path.basename(path)
    c.setTitle(fname); c.setAuthor('Print Peppermint prepress'); c.setSubject('PP-2026-0768 plate, K100 = where the process goes')
    c.setTrimBox((BL * mm, BL * mm, (W + BL) * mm, (H + BL) * mm)); c.setBleedBox((0, 0, PW, PH))
    c.setFillColorCMYK(0, 0, 0, 1); c.setStrokeColorCMYK(0, 0, 0, 1)
    tf = lambda x, y: ((x + BL) * mm, (H + BL - y) * mm)
    p = c.beginPath()
    for cs in rings:
        cs = list(cs) + [cs[0]]
        p.moveTo(*tf(*cs[0]))
        for q in cs[1:]: p.lineTo(*tf(*q))
        p.close()
    c.drawPath(p, fill=1, stroke=0, fillMode=0)
    c.showPage(); c.save()
    retitle(path, path, fname)

def retitle(src, dst, title):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject
    r = PdfReader(src); w = PdfWriter()
    for pg in r.pages:
        res = pg['/Resources'].get_object()
        if '/Font' in res: del res[NameObject('/Font')]
        w.add_page(pg)
    w.add_metadata({'/Title': title, '/Author': 'Print Peppermint prepress'})
    with open(dst + '.tmp', 'wb') as fh: w.write(fh)
    os.replace(dst + '.tmp', dst)

def rings_of(G):
    polys = [G] if isinstance(G, Polygon) else list(G.geoms)
    return [list(r.coords)[:-1] for p in polys for r in [p.exterior] + list(p.interiors)]
K = lambda q: f'{q[0]:.4f},{q[1]:.4f}'
def align_rings(r3, r2):
    """Same geometry, but every v03 ring that matches a v02 ring starts at the v02 ring's start vertex, runs the same
    direction, and the rings keep v02's order. The path the RIP sees outside the Rotunda is then identical to v02,
    so the press raster outside the Rotunda is identical too."""
    used = set(); out = []
    kb = [[K(q) for q in r] for r in r3]
    for ra in r2:
        ka = [K(q) for q in ra]; sa = set(ka)
        best, bi = 0, None
        for j, k in enumerate(kb):
            if j in used: continue
            n = len(sa & set(k))
            if n > best: best, bi = n, j
        if bi is None: continue
        used.add(bi); rb = r3[bi]; k = kb[bi]
        if ka[0] in k:
            i = k.index(ka[0]); rb = rb[i:] + rb[:i]; k = k[i:] + k[:i]
            if len(ka) > 1 and ka[1] != k[1] and ka[1] == k[-1]:
                rb = [rb[0]] + rb[1:][::-1]
        out.append(rb)
    out += [r3[j] for j in range(len(r3)) if j not in used]
    return out
def d_of(rings): return ' '.join('M' + 'L'.join(K(q) for q in r) + 'Z' for r in rings)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    # sanity: the v02 front deboss is reproduced byte for byte by this code path
    st2, info2 = f.build('none'); G2 = f.outline(st2)
    assert f.plate_svg(G2) == open(f'{DL}/{P}FRONT_2-DEBOSS-BLIND_v02.svg').read(), 'v02 not reproduced'
    st3, info3 = f.build('uniform', ROT_S); G3 = f.outline(st3)
    R2 = rings_of(G2); R3 = align_rings(rings_of(G3), R2)
    d2, d3 = d_of(R2), d_of(R3)
    assert d2 == f.poly_to_svg_d(G2)
    svg3 = f.page(f'<path d="{d3}" fill="#000000" fill-rule="evenodd"/>')
    open(f'{OUT}/{P}FRONT_2-DEBOSS-BLIND_v03.svg', 'w').write(svg3)
    plate_pdf_poly(R3, f'{OUT}/{P}FRONT_2-DEBOSS-BLIND_v03.pdf')
    plate_pdf_poly(R2, f'work/{P}FRONT_2-DEBOSS-BLIND_v02_regen.pdf')   # for the content-stream sanity check
    # master: swap only the deboss path data in the v02 master
    m2 = open(f'{DL}/{P}FRONT_master_v02.svg').read()
    assert m2.count(d2) == 1
    open(f'{OUT}/{P}FRONT_master_v03.svg', 'w').write(m2.replace(d2, d3))
    # unchanged plates, re-versioned
    for src, dst in (('FRONT_1-LP-PANTONE-289U_v02', 'FRONT_1-LP-PANTONE-289U_v03'),
                     ('BACK_1-LP-PANTONE-289U_v02', 'BACK_1-LP-PANTONE-289U_v03'),
                     ('BACK_2-DEBOSS-BLIND_v02b', 'BACK_2-DEBOSS-BLIND_v03')):
        shutil.copyfile(f'{DL}/{P}{src}.svg', f'{OUT}/{P}{dst}.svg')
        retitle(f'{DL}/{P}{src}.pdf', f'{OUT}/{P}{dst}.pdf', f'{P}{dst}.pdf')
    shutil.copyfile(f'{DL}/{P}BACK_master_v02b.svg', f'{OUT}/{P}BACK_master_v03.svg')
    fy = info3['fy']; YB = info3['YB']
    geo = {'rot_scale': ROT_S, 'base_y_mm': round(YB, 3),
           'dome_top_v02_mm': round(info2['top'], 3), 'dome_top_v03_mm': round(fy(info2['top']), 3),
           'height_v02_mm': round(YB - info2['top'], 3), 'height_v03_mm': round(YB - fy(info2['top']), 3),
           'drum_top_v02': info2['DT'], 'drum_top_v03': round(fy(info2['DT']), 3),
           'second_pavilion_apex_y': round(info2['APEX2'][1], 3)}
    json.dump(geo, open(f'{OUT}/geom_v03.json', 'w'), indent=1)
    print(json.dumps(geo, indent=1))
