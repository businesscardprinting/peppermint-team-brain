#!/usr/bin/env python3
"""pp_cmyk_lib.py — Curated CMYK library builder (Swatchos chart -> press Lab per stock class).

Builds curated_cmyk_lib.json: one row per tested build with
  code (DB style 001-0 / 001-1 …), swatchos_no (001 / 001.1 …), cmyk, hex_chart (Swatchos screen hex),
  lab_coated / lab_uncoated (media-relative D50 Lab through GRACoL 2013 CRPC6 / CRPC3, LittleCMS float),
  hex_coated / hex_uncoated (sRGB preview of the press simulation, paper white = white),
  tac, inks (number of inks used), family.
Usage: python3 pp_cmyk_lib.py fetch            # scrape the chart -> swatchos.json (903 rows)
       python3 pp_cmyk_lib.py swatchos.json icc/  # build curated_cmyk_lib.json
ICC profiles: https://www.color.org/registry/profiles/GRACoL2013_CRPC6.icc and GRACoL2013UNC_CRPC3.icc
"""
CHART = 'https://www.swatchos.com/swatchos_chart.html'

def fetch(out='swatchos.json'):
    import re, urllib.request
    html = urllib.request.urlopen(CHART, timeout=60).read().decode('utf-8', 'replace')
    rows = re.findall(r'<td>(\d{3}(?:\.\d)?)</td>\s*<td class="cyan[^"]*">([\d.]+)</td>\s*<td class="magenta[^"]*">([\d.]+)</td>\s*'
                      r'<td class="yellow[^"]*">([\d.]+)</td>\s*<td class="black[^"]*">([\d.]+)</td>\s*<td[^>]*>(#[0-9A-Fa-f]{6})\s*</td>', html)
    data = [dict(no=n, c=float(c), m=float(m), y=float(y), k=float(k), hex=h) for n, c, m, y, k, h in rows]
    json.dump(data, open(out, 'w')); print(len(data), 'rows ->', out); return data
import json, subprocess, sys, os

PROFILES = {'coated': 'GRACoL2013_CRPC6.icc', 'uncoated': 'GRACoL2013UNC_CRPC3.icc'}

def transicc(lines, src, dst, intent=1, extra=()):
    """Batch LittleCMS float conversion. lines: list of tuples. Returns list of float tuples."""
    inp = '\n'.join(' '.join(f'{v:g}' for v in t) for t in lines) + '\n'
    out = subprocess.run(['transicc', '-i', src, '-o', dst, '-t', str(intent), '-n', *extra],
                         input=inp, capture_output=True, text=True, check=True).stdout
    rows = [l for l in out.splitlines() if l.strip() and l.strip()[0] in '-0123456789']
    vals = [tuple(float(x) for x in l.split()) for l in rows]
    assert len(vals) == len(lines), (len(vals), len(lines))
    return vals

def hex_of(rgb): return '#%02X%02X%02X' % tuple(max(0, min(255, int(round(v)))) for v in rgb)

def build(swatchos_json, icc_dir):
    rows = json.load(open(swatchos_json))
    cmyk = [(r['c'], r['m'], r['y'], r['k']) for r in rows]
    out = []
    lab = {k: transicc(cmyk, os.path.join(icc_dir, f), '*Lab') for k, f in PROFILES.items()}
    prev = {k: transicc(cmyk, os.path.join(icc_dir, f), '*sRGB', extra=('-b',)) for k, f in PROFILES.items()}
    for i, r in enumerate(rows):
        no = r['no']; fam = no.split('.')[0]
        code = fam + '-' + (no.split('.')[1] if '.' in no else '0')
        c = cmyk[i]
        out.append(dict(code=code, swatchos_no=no, family=fam, cmyk=[int(v) if float(v).is_integer() else v for v in c],
                        tac=sum(c), inks=sum(1 for v in c if v > 0), hex_chart=r['hex'].upper(),
                        lab_coated=[round(v, 2) for v in lab['coated'][i]], lab_uncoated=[round(v, 2) for v in lab['uncoated'][i]],
                        hex_coated=hex_of(prev['coated'][i]), hex_uncoated=hex_of(prev['uncoated'][i])))
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'fetch': fetch(); sys.exit()
    lib = build(sys.argv[1], sys.argv[2])
    json.dump(lib, open('curated_cmyk_lib.json', 'w'), indent=0)
    print(len(lib), 'builds ->', 'curated_cmyk_lib.json')
