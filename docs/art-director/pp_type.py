#!/usr/bin/env python3
"""
Print Peppermint — Typography engine (Phase 1 prototype)

Real typefaces, set properly, delivered as OUTLINES (never a font file to the client).
Source: the full Google Fonts library (~1,900 families, OFL/Apache — logo use allowed)
pulled on demand from npm (@fontsource/*), plus licensed Pangram Pangram files when
dropped into fonts/licensed/.

  python3 pp_type.py shortlist --category serif --exclude-overused --n 40
  python3 pp_type.py specimen "HALDEN" --families "Gowun Batang,Gideon Roman,..." -o sheet.png
  python3 pp_type.py set "Maison Oriel" --family "Gideon Roman" --weight 400 --tracking 120 -o word.svg

The OVERUSED list is the 'AI tell' blacklist: faces every model and every template
reaches for. A mark set in one of them reads as generic before anyone reads the name.
"""
import argparse, json, re, subprocess, tarfile, glob, os
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).parent / "fonts"
META = ROOT / "package/data/api-response.json"

OVERUSED = {
    # AI / template defaults and trend-cycle faces
    "Playfair Display", "Playfair", "Montserrat", "Poppins", "Inter", "Inter Tight", "Roboto", "Open Sans",
    "Lato", "Raleway", "Lora", "Merriweather", "Cormorant", "Cormorant Garamond", "Cormorant Infant",
    "DM Serif Display", "DM Serif Text", "DM Sans", "Bodoni Moda", "Libre Baskerville", "Libre Bodoni",
    "Cinzel", "Cinzel Decorative", "Great Vibes", "Pacifico", "Lobster", "Dancing Script", "Allura",
    "Parisienne", "Sacramento", "Fraunces", "Space Grotesk", "Space Mono", "Syne", "Bebas Neue", "Oswald",
    "Anton", "Archivo Black", "Josefin Sans", "Manrope", "Outfit", "Plus Jakarta Sans", "Sora", "Urbanist",
    "Italiana", "Marcellus", "Tenor Sans", "Abril Fatface", "Unbounded", "Bricolage Grotesque",
    "Instrument Serif", "Instrument Sans", "Young Serif", "Gloock", "EB Garamond", "Crimson Text",
    "Nunito", "Nunito Sans", "Quicksand", "Work Sans", "Rubik", "Karla", "Mulish", "Figtree", "Epilogue",
    "Righteous", "Comfortaa", "Satisfy", "Kaushan Script", "Caveat", "Amatic SC", "Shadows Into Light",
    "Yeseva One", "Prata", "Bellefair", "Forum", "Gilda Display", "Spectral", "Noto Serif", "Noto Sans",
    "PT Serif", "PT Sans", "Source Serif 4", "Source Sans 3", "IBM Plex Sans", "IBM Plex Serif", "IBM Plex Mono",
    "Archivo", "Barlow", "Barlow Condensed", "Titillium Web", "Exo 2", "Orbitron", "Audiowide",
}

def fid(family): return re.sub(r"[^a-z0-9]+", "-", family.lower()).strip("-")

def meta():
    return json.load(open(META))

def shortlist(category=None, exclude_overused=True, n=60, needs_weights=None):
    out = []
    for f in meta():
        if category and f["category"] != category: continue
        if exclude_overused and f["family"] in OVERUSED: continue
        if "latin" not in f["subsets"]: continue
        if needs_weights and not all(w in f["variants"] or (w == "400" and "regular" in f["variants"]) for w in needs_weights):
            continue
        out.append(f)
    return out[:n] if n else out

def fetch(family, weight=400, style="normal", subset="latin"):
    """Return a local path to the latin woff2 for family/weight, fetching from npm if needed."""
    pid = fid(family)
    pkg = ROOT / "pkgs" / pid
    if not pkg.exists():
        pkg.mkdir(parents=True)
        tgz = subprocess.run(["npm", "pack", f"@fontsource/{pid}", "--silent", "--pack-destination", str(pkg)],
                             capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
        with tarfile.open(pkg / tgz) as t: t.extractall(pkg)
    cands = glob.glob(str(pkg / f"package/files/{pid}-{subset}-{weight}-{style}.woff2"))
    if not cands:
        avail = sorted(glob.glob(str(pkg / f"package/files/{pid}-{subset}-*-{style}.woff2")))
        if not avail: raise FileNotFoundError(f"No {subset} woff2 for {family}")
        # nearest weight
        def w(p): return int(re.search(r"-(\d+)-" + style, p).group(1))
        cands = [min(avail, key=lambda p: abs(w(p) - weight))]
    return to_ttf(cands[0])

def to_ttf(path):
    """HarfBuzz can't read woff2 here: decompress once to .ttf and cache."""
    if not path.endswith(".woff2"): return path
    out = path[:-6] + ".ttf"
    if not os.path.exists(out):
        f = TTFont(path); f.flavor = None; f.save(out)
    return out

def local_or_fetch(family, weight=400, style="normal", subset="latin"):
    lic = list((ROOT / "licensed").glob(f"{family.replace(' ', '')}*")) if (ROOT / "licensed").exists() else []
    return str(lic[0]) if lic else fetch(family, weight, style, subset)

def set_text(text, font_path, tracking=0, features=None, size=1000):
    """Shape with HarfBuzz (kerning, ligatures), return (svg path d, width, ascent, descent) in font units * size/upm."""
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, features or {"kern": True, "liga": True})
    tt = TTFont(font_path)
    gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt["head"].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs)
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        tp = TransformPen(pen, (s, 0, 0, -s, (x + pos.x_offset) * s, -pos.y_offset * s))
        gs[g].draw(tp)
        x += pos.x_advance + tracking * upm / 1000
    hhea = tt["hhea"]
    return pen.getCommands(), x * s - tracking * upm / 1000 * s, hhea.ascent * s, hhea.descent * s

def svg_of(d, width, asc, desc, pad=40):
    h = asc - desc
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad:.1f} {-asc - pad:.1f} {width + 2 * pad:.1f} {h + 2 * pad:.1f}">'
            f'<path d="{d}" fill="#000000"/></svg>')

def specimen(text, families, out, weight=400, cols=2):
    """Render text in many faces into one PNG contact sheet for Claude's eye."""
    import cairosvg, cv2, numpy as np
    tiles = []
    for fam in families:
        try:
            d, w, a, de = set_text(text, local_or_fetch(fam, weight))
            png = cairosvg.svg2png(bytestring=svg_of(d, w, a, de).encode(), output_width=700, background_color="white")
            im = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)
            im = cv2.resize(im, (700, int(im.shape[0] * 700 / im.shape[1])))
            tile = np.full((max(im.shape[0], 120) + 40, 740, 3), 255, np.uint8)
            tile[30:30 + im.shape[0], 20:720] = im[: tile.shape[0] - 30]
            cv2.putText(tile, fam, (20, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (60, 60, 200), 1)
            tiles.append(tile)
        except Exception as e:
            print("skip", fam, e)
    H = max(t.shape[0] for t in tiles)
    tiles = [np.vstack([t, np.full((H - t.shape[0], 740, 3), 255, np.uint8)]) for t in tiles]
    rows = [np.hstack(tiles[i:i + cols] + [np.full((H, 740, 3), 255, np.uint8)] * (cols - len(tiles[i:i + cols]))) for i in range(0, len(tiles), cols)]
    cv2.imwrite(out, np.vstack(rows))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd")
    s1 = sub.add_parser("shortlist"); s1.add_argument("--category"); s1.add_argument("--n", type=int, default=60)
    s1.add_argument("--include-overused", action="store_true")
    s2 = sub.add_parser("specimen"); s2.add_argument("text"); s2.add_argument("--families", required=True)
    s2.add_argument("--weight", type=int, default=400); s2.add_argument("-o", required=True)
    s3 = sub.add_parser("set"); s3.add_argument("text"); s3.add_argument("--family", required=True)
    s3.add_argument("--weight", type=int, default=400); s3.add_argument("--tracking", type=float, default=0)
    s3.add_argument("-o", required=True)
    a = ap.parse_args()
    if a.cmd == "shortlist":
        for f in shortlist(a.category, not a.include_overused, a.n): print(f"{f['family']}  [{','.join(f['variants'][:6])}]")
    elif a.cmd == "specimen":
        specimen(a.text, [x.strip() for x in a.families.split(",")], a.o, a.weight)
    elif a.cmd == "set":
        if a.family in OVERUSED: print(f"WARNING: {a.family} is on the overused list")
        d, w, asc, desc = set_text(a.text, local_or_fetch(a.family, a.weight), a.tracking)
        Path(a.o).write_text(svg_of(d, w, asc, desc)); print("->", a.o)
