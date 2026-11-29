#!/usr/bin/env python3
"""
pp_plates.py — Peppermint plate/separation exporter (house standard, Austin 2026-10-05).

One layered master SVG per side  ->  one file per ink set per side + one K100 mask per finish per side.

Master convention (what our build scripts write):
  <svg viewBox="-B -B W+2B H+2B">  trim at 0,0 .. W,H in pt, bleed B
    <g id="PRINT-..."  data-plate="ink"  data-cmyk="60,40,40,100" ...>   process / spot ink layers
    <g id="FOIL-..."   data-plate="mask" ...>                            one layer per finish
    <g id="CUT" ...>                                                     non-printing, never exported
  Layers without data-plate are classified by id prefix: PRINT-/INK- -> ink, FOIL-/UV-/EMBOSS-/DEBOSS-/
  LETTERPRESS-/WHITE- -> mask. CUT/CREASE/GUIDES are skipped.

Outputs per plate (same page size and position as the master, bleed included, no marks):
  <ORDER>_<SIDE>_<seq>-<NAME>.svg   viewable vector plate
  <ORDER>_<SIDE>_<seq>-<NAME>.pdf   true DeviceCMYK PDF (ink: its CMYK build; mask: 0/0/0/100 on paper white)
Masks: black (K=100%) = where the finish goes, white (empty) = nothing.

Multi-colour process art (2026-10-06): run pp_cmyk.py svg first. It writes data-cmyk-map (hex -> Curated CMYK or
ICC build, None = paper) on the root or the ink layer; this exporter then writes each colour's exact build into the
PDF and refuses any colour that has no build.

Usage:
  from pp_plates import export_side
  files = export_side('PP-2026-0759_FRONT_master_v1.svg', 'PP-2026-0759', 'FRONT', outdir='plates')
"""
import re, os, io, copy
import xml.etree.ElementTree as ET
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Group, Shape
from reportlab.lib.colors import CMYKColor
from reportlab.pdfgen import canvas as rl_canvas

SVG_NS = 'http://www.w3.org/2000/svg'
INK_NS = 'http://www.inkscape.org/namespaces/inkscape'
ET.register_namespace('', SVG_NS)
ET.register_namespace('inkscape', INK_NS)
MASK_PREFIX = ('FOIL', 'UV', 'SPOT-UV', 'RAISED-UV', 'EMBOSS', 'DEBOSS', 'LETTERPRESS', 'WHITE')
SKIP = ('CUT', 'CREASE', 'PERF', 'KISS', 'GUIDE', 'GUIDES', 'SAFE')
PRESS_ORDER = {'ink': 1, 'WHITE': 2, 'LETTERPRESS': 2, 'FOIL': 3, 'EMBOSS': 4, 'DEBOSS': 4, 'UV': 5, 'SPOT-UV': 5, 'RAISED-UV': 5}

def cmyk_to_rgb_hex(c, m, y, k):
    r = 255 * (1 - c / 100) * (1 - k / 100); g = 255 * (1 - m / 100) * (1 - k / 100); b = 255 * (1 - y / 100) * (1 - k / 100)
    # rich blacks collapse to 0 in naive conversion; keep a hair of value so screens show "black ink", not void
    return '#%02x%02x%02x' % tuple(max(int(round(v)), 12) for v in (r, g, b))

def classify(layer):
    lid = (layer.get('id') or '').upper()
    kind = layer.get('data-plate')
    if kind: return kind
    if lid.startswith(SKIP): return None
    if lid.startswith(('PRINT', 'INK')): return 'ink'
    if lid.startswith(MASK_PREFIX): return 'mask'
    return None

def recolor(el, fill):
    for e in el.iter():
        if e.get('fill') not in (None, 'none'): e.set('fill', fill)
        if e.get('stroke') not in (None, 'none'): e.set('stroke', fill)
    if el.get('fill') in (None,): el.set('fill', fill)

def _hex_of(c):
    return '#%02X%02X%02X' % tuple(int(round(v * 255)) for v in (c.red, c.green, c.blue))

def _pdf_from_svg(svg_text, pdf_path, cmyk, trim_w, trim_h, bleed, cmyk_map=None):
    """cmyk: one build for the whole plate (masks, single-ink plates). cmyk_map: {'#RRGGBB': [c,m,y,k] | None}
    from pp_cmyk.py for multi-colour process plates; every colour in the art must be in the map (None = paper,
    the shape is dropped). An unmapped colour raises, so nothing reaches press with a guessed build."""
    d = svg2rlg(io.BytesIO(svg_text.encode()))
    col = CMYKColor(*[v / 100 for v in cmyk]) if cmyk is not None else None
    cmap = {k.upper(): v for k, v in (cmyk_map or {}).items()}
    missing = set()
    def pick(c):
        if cmyk_map is None: return col
        h = _hex_of(c)
        if h not in cmap: missing.add(h); return c
        v = cmap[h]
        return None if v is None else CMYKColor(*[x / 100 for x in v])
    def walk(n):
        if isinstance(n, Group):
            keep = []
            for c in n.contents:
                if walk(c) is not False: keep.append(c)
            n.contents = keep
        elif isinstance(n, Shape):
            f = getattr(n, 'fillColor', None); s = getattr(n, 'strokeColor', None)
            if f is not None: n.fillColor = pick(f)
            if s is not None: n.strokeColor = pick(s)
            if (f is None or n.fillColor is None) and (s is None or n.strokeColor is None): return False
    walk(d)
    if missing: raise ValueError(f'{os.path.basename(pdf_path)}: colours with no CMYK build in data-cmyk-map: {sorted(missing)}')
    W, H = trim_w + 2 * bleed, trim_h + 2 * bleed
    c = rl_canvas.Canvas(pdf_path, pagesize=(W, H), pageCompression=0)
    try:
        c.setTrimBox((bleed, bleed, bleed + trim_w, bleed + trim_h)); c.setBleedBox((0, 0, W, H))
    except AttributeError:
        pass
    c.setTitle(os.path.basename(pdf_path)); c.setAuthor('Peppermint · printpeppermint.com')
    renderPDF.draw(d, c, 0, 0); c.showPage(); c.save()
    _cmyk_only(pdf_path)

def _cmyk_only(pdf_path):
    """Rewrite ReportLab's default RGB graphics-state ops (0 0 0 rg/RG) as CMYK so the file holds no RGB at all."""
    import pikepdf
    pdf = pikepdf.open(pdf_path, allow_overwriting_input=True)
    for page in pdf.pages:
        ops = pikepdf.parse_content_stream(page)
        new = []
        for operands, op in ops:
            o = str(op)
            if o in ('rg', 'RG'):
                r, g, b = [float(x) for x in operands]
                k = 1 - max(r, g, b)
                cm = [0, 0, 0, k] if k >= 1 else [(1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k]
                new.append(([pikepdf.objects.Object.parse(str(round(v, 4)).encode()) if False else v for v in cm], pikepdf.Operator('k' if o == 'rg' else 'K')))
            else:
                new.append((operands, op))
        # drop empty text blocks (BT ... ET with no text-showing ops) left by svglib, then the unused font resources
        clean, buf = [], None
        for operands, op in new:
            o = str(op)
            if o == 'BT': buf = [(operands, op)]; continue
            if buf is not None:
                buf.append((operands, op))
                if o == 'ET':
                    if any(str(x[1]) in ('Tj', 'TJ', "'", '"') for x in buf): clean += buf
                    buf = None
                continue
            clean.append((operands, op))
        page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(clean))
        if '/Resources' in page and '/Font' in page.Resources: del page.Resources['/Font']
    pdf.save(pdf_path, compress_streams=True)

def export_side(master_path, order, side, outdir='plates', names=None, version=None):
    """PREPRESS-LAW §4.7 naming: <ORDER>_<SIDE>_<seq>-<PROCESS>_v<NN>. PROCESS comes from the layer's data-process
    attribute (e.g. CMYK, PMS-276U, HF-CH-171M, RF-SCX-SILVER, SPOTUV); falls back to names{} / layer id."""
    tree = ET.parse(master_path); root = tree.getroot()
    vb = [float(v) for v in root.get('viewBox').split()]
    bleed = -vb[0]; trim_w = vb[2] - 2 * bleed; trim_h = vb[3] - 2 * bleed
    layers = [g for g in root if g.tag == f'{{{SVG_NS}}}g']
    os.makedirs(outdir, exist_ok=True)
    out = []
    plates = []
    for g in layers:
        kind = classify(g)
        if not kind: continue
        lid = g.get('id')
        prefix = lid.split('-')[0].upper()
        seq = PRESS_ORDER['ink'] if kind == 'ink' else PRESS_ORDER.get(prefix, 6)
        plates.append((seq, kind, g))
    plates.sort(key=lambda t: t[0])
    for i, (seq, kind, g) in enumerate(plates, 1):
        lid = g.get('id')
        cmap = None
        if kind == 'ink' and (g.get('data-cmyk-map') or (root.get('data-cmyk-map') and not g.get('data-cmyk'))):
            import json as _json
            cmap = _json.loads(g.get('data-cmyk-map') or root.get('data-cmyk-map'))
            cmyk = None
            name = (names or {}).get(lid) or g.get('data-process') or 'CMYK'
            label = f'{side} · INK · CMYK process, {sum(1 for v in cmap.values() if v)} builds (Curated CMYK map, see report)'
        elif kind == 'ink':
            cmyk = [float(v) for v in (g.get('data-cmyk') or '0,0,0,100').split(',')]
            name = (names or {}).get(lid) or g.get('data-process') or 'CMYK'
            fill = cmyk_to_rgb_hex(*cmyk)
            label = f'{side} · INK · CMYK C{cmyk[0]:g} M{cmyk[1]:g} Y{cmyk[2]:g} K{cmyk[3]:g}'
        else:
            cmyk = [0, 0, 0, 100]
            finish = lid.replace('-', ' ').title()
            name = (names or {}).get(lid) or g.get('data-process') or (lid.upper() + '-MASK-K100')
            fill = '#000000'
            label = f'{side} · {g.get("data-process") or lid} · MASK · K100 = finish, white = nothing'
        stem = f'{order}_{side}_{i}-{name}' + (f'_v{int(version):02d}' if version else '')
        ng = copy.deepcopy(g)
        if cmap is None: recolor(ng, fill)
        else: ng.set('data-cmyk-map', _json.dumps(cmap, separators=(',', ':')))
        ng.set(f'{{{INK_NS}}}label', label); ng.set(f'{{{INK_NS}}}groupmode', 'layer')
        ng.set('data-plate', kind)
        if cmyk is not None: ng.set('data-cmyk', ','.join(f'{v:g}' for v in cmyk))
        svg = (f'<svg xmlns="{SVG_NS}" xmlns:inkscape="{INK_NS}" width="{vb[2]:g}pt" height="{vb[3]:g}pt" '
               f'viewBox="{vb[0]:g} {vb[1]:g} {vb[2]:g} {vb[3]:g}">\n'
               f'<!-- {stem} · {label} · trim {trim_w:g} x {trim_h:g} pt at 0,0 · bleed {bleed:g} pt included · '
               f'same page and position as every other plate of this order · no marks, no live text -->\n'
               + ET.tostring(ng, encoding='unicode') + '\n</svg>\n')
        sp = os.path.join(outdir, stem + '.svg'); open(sp, 'w').write(svg)
        pp = os.path.join(outdir, stem + '.pdf'); _pdf_from_svg(svg, pp, cmyk, trim_w, trim_h, bleed, cmyk_map=cmap)
        out.append(dict(kind=kind, layer=lid, label=label, svg=sp, pdf=pp, cmyk=cmyk, cmyk_map=cmap))
    return out
