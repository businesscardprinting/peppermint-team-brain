#!/usr/bin/env python3
"""
Print Peppermint — colour matcher: any colour -> nearest Pantone, Chenhui foil, and paper.

  python3 pp_color.py "#E3B84E" "#8C260F"            # all libraries, top 3 each
  python3 pp_color.py "#0972B6" --lib pantone --n 5

Libraries (ppad/data/):
  pantone      1,089 PANTONE color bridge PC entries (CMYK -> sRGB via FOGRA39 coated),
               overridden by the 151 solid coated/uncoated values in the Peppermint DB
               (colourants table) where those exist.
  foil         143 Chenhui metallic / matte / pigment foils (DB; holographic has no colour value)
  paper        99 GF Smith Colorplan + Gmund shades (DB)

Distance is CIEDE2000. dE < 2 is a match; 2-5 close; over 5 means pick by eye from the book.
Bridge values are process simulations: validated against the DB's solid values they sit at a
median dE of about 4 (worst about 19 on greyed greens), which is why every result says its source.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000

D = Path(__file__).parent / "data"

def lab(hexs):
    a = np.array([[int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)] for h in hexs]).reshape(-1, 1, 3)
    return rgb2lab(a).reshape(-1, 3)

def load():
    lib = {"pantone": [], "foil": [], "paper": []}
    db = {}
    for it in (D / "pantone_db.txt").read_text().strip().split(";"):
        code, c, u = it.split("|"); db["PANTONE " + code] = (c, u)
    for o in json.load(open(D / "pantone_bridge_pc.json")):
        n = o["name"]
        if n in db:
            lib["pantone"].append(dict(name=n + " C", hex=db[n][0], uncoated=db[n][1], source="solid (DB)"))
        else:
            lib["pantone"].append(dict(name=n + " C", hex=o["hex"], uncoated=None, source="bridge PC", cmyk=o["cmyk"]))
    have = {x["name"][:-2] for x in lib["pantone"]}
    for n, (c, u) in db.items():
        if n not in have: lib["pantone"].append(dict(name=n + " C", hex=c, uncoated=u, source="solid (DB)"))
    for f in json.load(open(D / "chenhui_foils.json")):
        lib["foil"].append(dict(name=f"Chenhui {f['code']} ({f['series']})", hex=f["hex"], source="DB foil chip"))
    for p in json.load(open(D / "papers.json")):
        lib["paper"].append(dict(name=f"{p['line']} {p['shade']}", hex=p["hex"], source="DB" + ("" if p["has_swatch"] else ", no swatch photo")))
    for k in lib:
        L = lab([x["hex"] for x in lib[k]])
        for x, l in zip(lib[k], L): x["_lab"] = l
    return lib

LIB = None
def nearest(hexv, kind="pantone", n=3):
    global LIB
    LIB = LIB or load()
    t = lab([hexv])[0]
    items = LIB[kind]
    de = deltaE_ciede2000(np.repeat(t[None], len(items), 0), np.array([x["_lab"] for x in items]))
    idx = np.argsort(de)[:n]
    return [dict({k: v for k, v in items[i].items() if not k.startswith("_")}, dE=round(float(de[i]), 1),
                 verdict="match" if de[i] < 2 else ("close" if de[i] < 5 else "eyeball")) for i in idx]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("colors", nargs="+")
    ap.add_argument("--lib", choices=["pantone", "foil", "paper", "all"], default="all"); ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = {}
    for c in a.colors:
        res[c] = {k: nearest(c, k, a.n) for k in (["pantone", "foil", "paper"] if a.lib == "all" else [a.lib])}
    if a.json: print(json.dumps(res, indent=1)); sys.exit()
    for c, r in res.items():
        print(c)
        for k, lst in r.items():
            print(f"  {k:8s} " + " | ".join(f"{x['name']} {x['hex']} dE{x['dE']} {x['verdict']}" + (f" (U {x['uncoated']})" if x.get('uncoated') else "") for x in lst))
