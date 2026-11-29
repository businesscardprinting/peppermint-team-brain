"""Separate Pressman pass for PP-2026-0768 v03. Reads ONLY the delivered outputs (out/) and the v2 set (dl/).
Does not import the build code."""
import io, re, json, hashlib, sys, numpy as np, cairosvg
from PIL import Image
from scipy import ndimage as ndi
from pypdf import PdfReader
DPI = 2400; PXMM = DPI / 25.4
W, H, BL = 88.9, 50.8, 25.4 / 16
P = 'PP-2026-0768_'
rep = {'plates': {}}
fails = []

def raster(svg_text, dpi=DPI):
    pm = dpi / 25.4
    s = re.sub(r'width="[^"]+mm" height="[^"]+mm" viewBox="[^"]+"',
               f'width="{int(W*pm)}" height="{int(H*pm)}" viewBox="0 0 {W} {H}"', svg_text, count=1)
    s = s.replace('<path', '<rect width="100%" height="100%" fill="white" x="0" y="0"/><path', 1)
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('L')) < 128

# ---- 1. every v03 plate: vector only, K100 only, no fonts, boxes
for name in ('FRONT_1-LP-PANTONE-289U', 'FRONT_2-DEBOSS-BLIND', 'BACK_1-LP-PANTONE-289U', 'BACK_2-DEBOSS-BLIND'):
    svg = open(f'out/{P}{name}_v03.svg').read()
    pdf = PdfReader(f'out/{P}{name}_v03.pdf'); pg = pdf.pages[0]
    raw = pg.get_contents().get_data().decode('latin1')
    res = pg['/Resources'].get_object()
    r = {'svg_images': len(re.findall(r'<image', svg)), 'svg_text': len(re.findall(r'<text|<tspan|font-family', svg)),
         'svg_fills': sorted(set(re.findall(r'fill="([^"]+)"', svg))),
         'pdf_pages': len(pdf.pages), 'pdf_fonts': len(res['/Font'].get_object()) if '/Font' in res else 0,
         'pdf_xobjects': len(res['/XObject'].get_object()) if '/XObject' in res else 0,
         'pdf_rgb_ops': len(re.findall(r'\b(rg|RG)\b', raw)), 'pdf_gray_ops': len(re.findall(r'\b(g|G)\b', raw)),
         'pdf_cmyk': sorted(set(re.findall(r'([\d.]+ [\d.]+ [\d.]+ [\d.]+) k', raw))),
         'pdf_title': pdf.metadata.get('/Title'),
         'trimbox_mm': [round(float(v) * 25.4 / 72, 3) for v in pg.trimbox],
         'bleedbox_mm': [round(float(v) * 25.4 / 72, 3) for v in pg.bleedbox]}
    ok = (r['svg_images'] == 0 and r['svg_text'] == 0 and r['svg_fills'] == ['#000000'] and r['pdf_fonts'] == 0 and r['pdf_xobjects'] == 0
          and r['pdf_rgb_ops'] == 0 and r['pdf_cmyk'] == ['0 0 0 1'] and r['pdf_title'] == f'{P}{name}_v03.pdf'
          and abs(r['trimbox_mm'][2] - r['trimbox_mm'][0] - W) < 0.01 and abs(r['trimbox_mm'][3] - r['trimbox_mm'][1] - H) < 0.01
          and abs(r['trimbox_mm'][0] - BL) < 0.01 and r['pdf_pages'] == 1)
    # PDF art = SVG art (raster both at 600 dpi)
    import pymupdf as fitz
    doc = fitz.open(f'out/{P}{name}_v03.pdf'); pix = doc[0].get_pixmap(dpi=600, clip=doc[0].trimbox, colorspace=fitz.csGRAY)
    a_pdf = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128
    a_svg = raster(svg, 600)
    hh, ww = min(a_pdf.shape[0], a_svg.shape[0]), min(a_pdf.shape[1], a_svg.shape[1])
    x = a_pdf[:hh, :ww] ^ a_svg[:hh, :ww]
    r['pdf_vs_svg_xor_after_1px_erosion'] = int(ndi.binary_erosion(x, iterations=1).sum())
    ok = ok and r['pdf_vs_svg_xor_after_1px_erosion'] == 0
    r['ok'] = ok
    if not ok: fails.append(f'plate {name}')
    rep['plates'][name] = r

# ---- 2. unchanged plates are the v2 art
same = {}
for v3, v2 in (('FRONT_1-LP-PANTONE-289U_v03', 'FRONT_1-LP-PANTONE-289U_v02'), ('BACK_1-LP-PANTONE-289U_v03', 'BACK_1-LP-PANTONE-289U_v02'),
               ('BACK_2-DEBOSS-BLIND_v03', 'BACK_2-DEBOSS-BLIND_v02b'), ('BACK_master_v03', 'BACK_master_v02b')):
    a = open(f'out/{P}{v3}.svg', 'rb').read(); b = open(f'dl/{P}{v2}.svg', 'rb').read()
    e = {'svg_bytes_identical': a == b}
    if 'master' not in v3:
        e['pdf_content_identical'] = (PdfReader(f'out/{P}{v3}.pdf').pages[0].get_contents().get_data() ==
                                      PdfReader(f'dl/{P}{v2}.pdf').pages[0].get_contents().get_data())
    same[v3] = e
    if not all(e.values()): fails.append(f'unchanged {v3}')
rep['unchanged_vs_v2'] = same

# ---- 3. FRONT_2: diff vs v02 confined to the Rotunda region
f2 = raster(open(f'dl/{P}FRONT_2-DEBOSS-BLIND_v02.svg').read()); f3 = raster(open(f'out/{P}FRONT_2-DEBOSS-BLIND_v03.svg').read())
ROT = (W / 2 - 7.2, 22.0, W / 2 + 7.2, 42.2)   # Rotunda region: dome/drum block on the card axis, between the terrace rails
def regmask(shape):
    reg = np.zeros(shape, bool); reg[int(ROT[1] * PXMM):int(ROT[3] * PXMM), int(ROT[0] * PXMM):int(ROT[2] * PXMM)] = True; return reg
# primary: the vendor PDFs, rasterised like a plate RIP (2400 dpi, binary, no anti-aliasing)
import pymupdf
pymupdf.TOOLS.set_aa_level(0)
def rip(path):
    doc = pymupdf.open(path); pg = doc[0]; pix = pg.get_pixmap(dpi=DPI, clip=pg.trimbox, colorspace=pymupdf.csGRAY)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128
r2 = rip(f'dl/{P}FRONT_2-DEBOSS-BLIND_v02.pdf'); r3 = rip(f'out/{P}FRONT_2-DEBOSS-BLIND_v03.pdf')
diff = r2 ^ r3; ys, xs = np.nonzero(diff)
pymupdf.TOOLS.set_aa_level(8)
# secondary: SVG vertex set outside the region, and the anti-aliased cairo raster (informational)
def verts(path):
    d = re.search(r'<path d="([^"]+)"', open(path).read()).group(1)
    v = set(q for r_ in d.split('Z') for q in r_.strip().lstrip('M').split('L') if q)
    return {q for q in v if not (ROT[0] <= float(q.split(',')[0]) <= ROT[2] and ROT[1] <= float(q.split(',')[1]) <= ROT[3])}
v2o, v3o = verts(f'dl/{P}FRONT_2-DEBOSS-BLIND_v02.svg'), verts(f'out/{P}FRONT_2-DEBOSS-BLIND_v03.svg')
aa = (f2 ^ f3) & ~regmask(f2.shape)
rep['front2_diff'] = {'rip_2400dpi_diff_px_total': int(diff.sum()),
                      'rip_diff_bbox_mm': [round(xs.min() / PXMM, 2), round(ys.min() / PXMM, 2), round(xs.max() / PXMM, 2), round(ys.max() / PXMM, 2)],
                      'rotunda_region_mm': [round(v, 2) for v in ROT],
                      'diff_px_outside_rotunda_region': int((diff & ~regmask(diff.shape)).sum()),
                      'svg_vertices_outside_region_v02_v03': [len(v2o), len(v3o)], 'svg_vertices_outside_identical': v2o == v3o,
                      'cairo_antialias_singlepx_outside': int(aa.sum()), 'cairo_antialias_outside_after_1px_erosion': int(ndi.binary_erosion(aa).sum())}
if not rep['front2_diff']['svg_vertices_outside_identical']: fails.append('vector outside Rotunda changed')
if rep['front2_diff']['diff_px_outside_rotunda_region'] != 0: fails.append('diff outside Rotunda')
# master FRONT v03 vs v02: ink layer byte-identical, deboss layer = plate
m2 = open(f'dl/{P}FRONT_master_v02.svg').read(); m3 = open(f'out/{P}FRONT_master_v03.svg').read()
ink = lambda m: re.search(r'<g id="LP-PANTONE-289U">.*?</g>', m, re.S).group(0)
deb = lambda m: re.search(r'<g id="DEBOSS-BLIND"><path d="([^"]+)"', m).group(1)
pd3 = re.search(r'<path d="([^"]+)"', open(f'out/{P}FRONT_2-DEBOSS-BLIND_v03.svg').read()).group(1)
rep['front_master'] = {'ink_layer_identical_to_v02': ink(m2) == ink(m3), 'deboss_layer_equals_plate_v03': deb(m3) == pd3,
                       'rest_identical': m3.replace(pd3, '') == m2.replace(deb(m2), '')}
if not all(rep['front_master'].values()): fails.append('front master')
fi = raster(open(f'out/{P}FRONT_1-LP-PANTONE-289U_v03.svg').read())
rep['front_type_to_deboss_mm'] = round(float(ndi.distance_transform_edt(~fi)[f3].min() / PXMM), 2)

# ---- 4. press physics on the v03 deboss, Rotunda region vs the same region in v02
def physics(ink):
    r = {}
    ys, xs = np.nonzero(ink)
    bb = [xs.min() / PXMM, ys.min() / PXMM, W - xs.max() / PXMM, H - ys.max() / PXMM]
    r['min_inset_mm'] = round(min(bb), 2)
    sub = ink[int(ROT[1] * PXMM):int(ROT[3] * PXMM), int(ROT[0] * PXMM):int(ROT[2] * PXMM)]
    dt = ndi.distance_transform_edt(sub)
    loc = (dt == ndi.maximum_filter(dt, size=5)) & (dt > 2)
    wv = 2 * dt[loc] / PXMM
    r['line_width_mm_p01'] = round(float(np.percentile(wv, 1)), 3); r['line_width_mm_p50'] = round(float(np.percentile(wv, 50)), 3)
    rr = 0.50 / 2 * PXMM                                  # opening with 0.50 mm disk: lost ink = line thinner than 0.50
    er = ndi.distance_transform_edt(sub) >= rr; op = ndi.distance_transform_edt(~er) <= rr
    lost = sub & ~op; lab, n = ndi.label(lost)
    r['open_0.50_lost_regions_gt20px'] = int(sum(1 for s_ in ndi.sum(lost, lab, range(1, n + 1)) if s_ > 20)) if n else 0
    dil = ndi.distance_transform_edt(~sub) <= rr          # closing with 0.50 mm disk: new ink = gap under 0.50
    new = (ndi.distance_transform_edt(dil) > rr) & ~sub
    lab, n = ndi.label(new)
    sizes = ndi.sum(new, lab, range(1, n + 1)) if n else []
    r['gap_0.50_fill_components'] = int(sum(1 for s_ in sizes if s_ >= 6))
    r['gap_0.50_fill_px'] = int(new.sum())
    r['gap_0.50_largest_component_mm2'] = round(float(max(sizes) / PXMM ** 2), 4) if n else 0.0
    return r
rep['front2'] = physics(f3); rep['front2_v02_same_region'] = physics(f2)
if rep['front2']['line_width_mm_p01'] < 0.53: fails.append('line weight')
rep['front2_vertical_extent_mm'] = {}
for lab, a in (('v02', f2), ('v03', f3)):
    col = a[int(22.0 * PXMM):int(42.2 * PXMM), int((W / 2 - 0.2) * PXMM):int((W / 2 + 0.2) * PXMM)]
    yy = np.nonzero(col.any(1))[0]
    rep['front2_vertical_extent_mm'][lab] = round(22.0 + yy.min() / PXMM, 3)
print(json.dumps(rep, indent=1))

# ---- 5. proof sheets: logo + footer mark present, page count, files exist
import os
if not os.path.exists(f'out/{P}proof_v3.jpg'):
    rep['fails']=fails; json.dump(rep, open('out/pressman_v03.json','w'), indent=1, default=str); print('no proof yet', fails); sys.exit(0)
pj = Image.open(f'out/{P}proof_v3.jpg').convert('RGB'); a = np.asarray(pj).astype(int)
coral = (np.abs(a - np.array([255, 77, 94])).sum(2) < 90)
rep['proof'] = {'size': pj.size, 'logo_header_coral_px': int(coral[60:160, 90:200].sum()), 'footer_mark_coral_px': int(coral[-110:-50, 90:160].sum()),
                'dark_wordmark_px': int(((a[60:160, 160:520].sum(2)) < 200).sum()),
                'pdf_pages': len(PdfReader(f'out/{P}proof_v3.pdf').pages),
                'jpg_sha256': hashlib.sha256(open(f'out/{P}proof_v3.jpg', 'rb').read()).hexdigest()}
if not (rep['proof']['logo_header_coral_px'] > 500 and rep['proof']['footer_mark_coral_px'] > 100 and rep['proof']['dark_wordmark_px'] > 500 and rep['proof']['pdf_pages'] == 2):
    fails.append('proof branding')
rep['fails'] = fails
rep['verdict'] = 'PASS' if not fails else 'FAIL'
json.dump(rep, open('out/pressman_v03.json', 'w'), indent=1, default=str)
print('VERDICT', rep['verdict'], fails)
