#!/usr/bin/env python3
"""
Print Peppermint — batch runner: raster/preview -> trace -> clean -> preflight -> review sheet.

  python3 pp_run.py jobs.json -o review.png

jobs.json: [{"id": "fennick-d3", "src": "path.webp", "process": "foil", "width_mm": 18,
             "corner": true, "symmetry": "auto"}, ...]

The review sheet is what Claude looks at: for each candidate the traced vector,
the preflight overlay, and the mark rendered at its REAL printed size on a
business card at 1:1 on a typical screen (judge at reduction size, not full size).
"""
import json, sys, subprocess, argparse
from pathlib import Path
import numpy as np, cv2, cairosvg

HERE = Path(__file__).parent
PY = sys.executable

def sh(*a):
    r = subprocess.run([PY, *map(str, a)], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    return r.stdout

def render(svg, width_px):
    png = cairosvg.svg2png(url=str(svg), output_width=int(width_px), background_color="white")
    return cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)

def fit(im, w, h):
    s = min(w / im.shape[1], h / im.shape[0]); im = cv2.resize(im, (max(1, int(im.shape[1] * s)), max(1, int(im.shape[0] * s))), interpolation=cv2.INTER_AREA)
    c = np.full((h, w, 3), 255, np.uint8); y, x = (h - im.shape[0]) // 2, (w - im.shape[1]) // 2
    c[y:y + im.shape[0], x:x + im.shape[1]] = im; return c

def run(job, outdir):
    jid = job["id"]; d = outdir / jid; d.mkdir(parents=True, exist_ok=True)
    traced, clean = d / "traced.svg", d / f"{jid}.svg"
    if job["src"].endswith(".svg"):
        traced = Path(job["src"])
    else:
        args = [HERE / "pp_trace.py", job["src"], "-o", traced, "--symmetry", job.get("symmetry", "auto")]
        if job.get("corner"): args.append("--corner")
        if job.get("invert"): args.append("--invert")
        job["trace_log"] = sh(*args).strip()
    job["clean_log"] = sh(HERE / "pp_clean.py", traced, "--width-mm", job["width_mm"], "--min-area-mm2", 0.05, "-o", clean).strip()
    sh(HERE / "pp_preflight.py", clean, "--width-mm", job["width_mm"], "--process", job["process"], "--out", d)
    rep = json.loads((d / f"{jid}.preflight.json").read_text())
    job["verdict"] = rep["verdict"]; job["findings"] = [f"[{f['severity']}] {f['message']}" for f in rep["findings"]]
    job["narrowest_mm"] = rep["narrowest_ink_mm_p5"]; job["svg"] = str(clean)
    # tiles
    T = 360
    src = cv2.imread(job["src"]) if not job["src"].endswith(".svg") else render(job["src"], 800)
    vec = render(clean, 800)
    ov = cv2.imread(str(d / f"{jid}.preflight.png"))
    # at-size: a 85x55mm card at ~4.3 px/mm (110 dpi screen), mark at its real width
    ppm = 4.3; card = np.full((int(55 * ppm), int(85 * ppm), 3), 250, np.uint8)
    mark = render(clean, job["width_mm"] * ppm * 2)  # supersample then down
    mark = cv2.resize(mark, (mark.shape[1] // 2, mark.shape[0] // 2), interpolation=cv2.INTER_AREA)
    y, x = (card.shape[0] - mark.shape[0]) // 2, (card.shape[1] - mark.shape[1]) // 2
    if y >= 0 and x >= 0: card[y:y + mark.shape[0], x:x + mark.shape[1]] = np.minimum(card[y:y + mark.shape[0], x:x + mark.shape[1]], mark)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), (180, 180, 180), 1)
    row = np.hstack([fit(src, T, T), fit(vec, T, T), fit(ov, T, T), fit(card, T, T)])
    head = np.full((34, row.shape[1], 3), 255, np.uint8)
    col = (0, 140, 0) if job["verdict"] == "PASS" else ((0, 140, 220) if "WARN" in job["verdict"] else (0, 0, 210))
    cv2.putText(head, f"{jid}  |  {job['process']} {job['width_mm']}mm  |  {job['verdict']}  |  narrowest ink {job['narrowest_mm']}mm",
                (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, col, 2)
    return np.vstack([head, row])

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("jobs"); ap.add_argument("-o", required=True)
    ap.add_argument("--outdir", default=str(HERE / "out"))
    a = ap.parse_args()
    jobs = json.load(open(a.jobs)); outdir = Path(a.outdir)
    rows = []
    for j in jobs:
        try: rows.append(run(j, outdir))
        except Exception as e: print("FAILED", j["id"], e); j["verdict"] = f"ERROR {e}"
    labels = np.full((26, rows[0].shape[1], 3), 255, np.uint8)
    for i, t in enumerate(["source / preview", "traced + cleaned vector", "preflight overlay", "at real size on a card"]):
        cv2.putText(labels, t, (8 + i * 360, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (90, 90, 90), 1)
    sep = np.full((8, rows[0].shape[1], 3), 225, np.uint8)
    sheet = [labels]
    for r in rows: sheet += [r, sep]
    cv2.imwrite(a.o, np.vstack(sheet))
    json.dump(jobs, open(Path(a.o).with_suffix(".json"), "w"), indent=1)
    for j in jobs:
        print(j["id"], j.get("verdict"), j.get("narrowest_mm")); [print("   ", f) for f in j.get("findings", [])]
