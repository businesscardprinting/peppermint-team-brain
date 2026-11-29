#!/usr/bin/env python3
"""
Print Peppermint — Production Preflight for vector artwork (Phase 1 prototype)

Measures an SVG at its FINAL PRINTED SIZE against the physics of the finish it
will be made in. "Measure, do not eyeball."

  python3 pp_preflight.py mark.svg --width-mm 22 --process foil_matte
  python3 pp_preflight.py mark.svg --width-mm 22 --process emboss --out report/

Outputs: <name>.preflight.json (machine report) and <name>.preflight.png
(overlay: red = positive feature too thin, blue = knockout/gap will plug,
magenta = speck/island too small, orange = counter too small).

Thresholds live in PROCESS_RULES below and come from House Spec v1 + the v2
block of 2026-10-08 (claude/house-spec/house-spec-v1.md), which supersedes
print-peppermint-qc/house-minimums.md. Each process carries its House Spec
source in the `src` field, echoed in the report.
v2 (2026-10-08): foil/letterpress/raised floors report as FLAG (PAY-ATTENTION +
precedent check), never FAIL. Before redrawing any customer mark, follow
claude/policies/art-fidelity-and-distillation.md.
"""
import argparse, json, math, re, sys
from pathlib import Path

import numpy as np
import cv2
import cairosvg
from lxml import etree

PT = 0.3528  # mm per point

# fail = below the floor; warn = under the design target.
# floor_severity: FAIL (blocks) or FLAG (PAY-ATTENTION, never blocks; House Spec v2).
# All values in mm at final printed size.
PROCESS_RULES = {
    "foil": dict(
        label="Hot foil (house rule)",
        pos_fail=0.10, pos_warn=0.15, gap_fail=0.15, gap_warn=0.25,
        speck_mm2=0.03, counter_mm2=0.06, plug_density=0.55, floor_severity="FLAG",
        src="House Spec v2 (8 Oct 2026): lines floor 0.1 mm / target 0.15 mm; gaps floor 0.15 mm / target 0.25 mm (draft). Was 0.6 mm (v1, retired)"),
    "raised": dict(
        label="Raised foil / raised spot UV",
        pos_fail=0.17, pos_warn=0.30, gap_fail=0.17, gap_warn=0.30,
        speck_mm2=0.05, counter_mm2=0.09, plug_density=0.55, floor_severity="FLAG",
        src="House Spec v2 (8 Oct 2026): floor 0.17 mm (precedent PP-2026-0048) / target 0.3 mm"),
    "letterpress": dict(
        label="Letterpress",
        pos_fail=0.10, pos_warn=0.15, gap_fail=0.30, gap_warn=0.40,
        speck_mm2=0.03, counter_mm2=0.15, plug_density=0.60, floor_severity="FLAG",
        src="House Spec v2: positive floor 0.1 mm / target 0.15 mm; reversed 0.3 mm (unchanged)"),
    "emboss": dict(
        label="Emboss / deboss (blind or combo)",
        pos_fail=0.50, pos_warn=0.80, gap_fail=1.00, gap_warn=1.20,
        speck_mm2=0.60, counter_mm2=1.00, plug_density=0.50,
        src="House Spec v1: 0.5 mm stroke, 1 mm gap"),
    "die_cut": dict(
        label="Die cut / laser cut shape",
        pos_fail=1.00, pos_warn=3.00, gap_fail=1.00, gap_warn=3.00,
        speck_mm2=1.0, counter_mm2=2.0, plug_density=1.01,
        src="House Spec v1: fail = laser 1 mm floor; warn = steel-rule 3 mm cut-to-cut; inside radius 1.3 mm"),
    "offset": dict(
        label="Offset / digital ink",
        pos_fail=0.10, pos_warn=0.15, gap_fail=0.20, gap_warn=0.25,
        speck_mm2=0.02, counter_mm2=0.03, plug_density=1.01,
        src="House Spec v1: CMYK 0.1 mm positive, 0.2 mm reversed"),
}

# ---------------------------------------------------------------- vector hygiene

def svg_hygiene(svg_bytes):
    root = etree.fromstring(svg_bytes)
    ns = lambda t: t.split('}')[-1]
    out = dict(paths=0, nodes=0, open_subpaths=0, fills={}, white_fills=0,
               grey_fills=0, strokes=0, gradients=0, filters=0, rasters=0,
               clip_or_mask=0, text_elements=0)
    shape_tags = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        tag = ns(el.tag)
        if tag in ("linearGradient", "radialGradient"): out["gradients"] += 1
        if tag == "filter": out["filters"] += 1
        if tag == "image": out["rasters"] += 1
        if tag in ("clipPath", "mask"): out["clip_or_mask"] += 1
        if tag in ("text", "tspan"): out["text_elements"] += 1
        if tag not in shape_tags:
            continue
        out["paths"] += 1
        style = el.get("style", "")
        fill = el.get("fill") or _style_get(style, "fill") or "#000000"
        stroke = el.get("stroke") or _style_get(style, "stroke")
        if stroke and stroke != "none":
            out["strokes"] += 1
        f = _norm_color(fill)
        out["fills"][f] = out["fills"].get(f, 0) + 1
        lum = _lum(f)
        if lum is not None:
            if lum > 0.94: out["white_fills"] += 1
            elif lum > 0.02: out["grey_fills"] += 1
        if tag == "path":
            d = el.get("d", "")
            cmds = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]", d)
            nums = re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", d)
            out["nodes"] += max(len(nums) // 2, len(cmds))
            subs = re.split(r"(?=[Mm])", d.strip())
            out["open_subpaths"] += sum(1 for s in subs if s.strip() and not re.search(r"[Zz]\s*$", s.strip()))
    return out

def _style_get(style, key):
    m = re.search(rf"(?:^|;)\s*{key}\s*:\s*([^;]+)", style)
    return m.group(1).strip() if m else None

def _norm_color(c):
    c = c.strip().lower()
    names = {"black": "#000000", "white": "#ffffff", "none": "none"}
    if c in names: return names[c]
    m = re.match(r"#([0-9a-f]{3})$", c)
    if m: return "#" + "".join(ch * 2 for ch in m.group(1))
    m = re.match(r"rgb\((\d+),\s*(\d+),\s*(\d+)\)", c)
    if m: return "#%02x%02x%02x" % tuple(int(x) for x in m.groups())
    return c

def _lum(hexc):
    m = re.match(r"#([0-9a-f]{6})$", hexc)
    if not m: return None
    r, g, b = (int(m.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

# ---------------------------------------------------------------- raster physics

def _render(svg_bytes, w_px):
    return cairosvg.svg2png(bytestring=svg_bytes, output_width=int(w_px), background_color=None)

def rasterize(svg_bytes, width_mm, px_per_mm):
    """width_mm = printed width of the INK (the mark itself), not the artboard."""
    probe = cv2.imdecode(np.frombuffer(_render(svg_bytes, 1000), np.uint8), cv2.IMREAD_UNCHANGED)
    a = probe[:, :, 3] if probe.shape[2] == 4 else np.full(probe.shape[:2], 255, np.uint8)
    l = cv2.cvtColor(probe[:, :, :3], cv2.COLOR_BGR2GRAY)
    xs = np.where(((a / 255) * (1 - l / 255) > 0.5).any(axis=0))[0]
    frac = (xs.max() - xs.min() + 1) / probe.shape[1] if xs.size else 1.0
    w_px = int(round(width_mm * px_per_mm / frac))
    png = _render(svg_bytes, w_px)
    arr = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_UNCHANGED)
    if arr.shape[2] == 3:
        arr = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
    alpha = arr[:, :, 3].astype(float) / 255
    lum = cv2.cvtColor(arr[:, :, :3], cv2.COLOR_BGR2GRAY).astype(float) / 255
    darkness = alpha * (1 - lum)          # white shapes and transparency both = no ink
    ink = darkness > 0.5
    return ink, darkness

def disk(d_px):
    d = max(3, int(round(d_px)) | 1)
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))

def residue_components(mask, d_px, px_per_mm, keep_len_factor=1.5):
    """Keep residue blobs that are real features, not corner slivers."""
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    keep = np.zeros_like(mask); keep_notip = np.zeros_like(mask)
    regions = []
    for i in range(1, n):
        x, y, w, h, a = stats[i]
        extent = max(w, h)
        if extent < keep_len_factor * d_px and a < 0.35 * d_px * d_px:
            continue
        keep[lab == i] = True
        if extent >= 3.0 * d_px: keep_notip[lab == i] = True
        regions.append(dict(x_mm=round(x / px_per_mm, 2), y_mm=round(y / px_per_mm, 2),
                            w_mm=round(w / px_per_mm, 2), h_mm=round(h / px_per_mm, 2),
                            area_mm2=round(a / px_per_mm ** 2, 3),
                            tip=bool(extent < 3.0 * d_px)))
    residue_components.last_notip = keep_notip
    return keep, regions

def min_width_estimate(mask, px_per_mm):
    """Narrowest local width along the medial axis, in mm (5th percentile, robust to tips)."""
    if not mask.any(): return None
    from skimage.morphology import skeletonize
    dt = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 5)
    sk = skeletonize(mask)
    widths = 2 * dt[sk] / px_per_mm
    widths = widths[widths > 0]
    if widths.size == 0: return None
    return round(float(np.percentile(widths, 5)), 3)

def analyse(svg_path, width_mm, process, px_per_mm=40, out_dir=None):
    rules = PROCESS_RULES[process]
    svg_bytes = Path(svg_path).read_bytes()
    hyg = svg_hygiene(svg_bytes)
    ink, darkness = rasterize(svg_bytes, width_mm, px_per_mm)
    H, W = ink.shape
    grey_px = int(((darkness > 0.08) & (darkness < 0.92)).sum())
    edge_px = int(cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).sum())
    grey_interior = max(0, grey_px - edge_px)   # antialias edges excused

    findings = []

    def check(kind, fail_mm, warn_mm):
        """kind: 'pos' (ink too thin) or 'gap' (knockout too narrow)."""
        res = {}
        for level, mm in (("fail", fail_mm), ("warn", warn_mm)):
            dpx = mm * px_per_mm
            k = disk(dpx)
            if kind == "pos":
                resid = ink & ~cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)
            else:
                resid = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, k).astype(bool) & ~ink
            keep, regions = residue_components(resid, dpx, px_per_mm)
            res[level] = (keep, regions, residue_components.last_notip)
        return res

    pos = check("pos", rules["pos_fail"], rules["pos_warn"])
    gap = check("gap", rules["gap_fail"], rules["gap_warn"])

    # Foil-merge / plug risk: narrow knockouts sitting inside heavy solid mass
    plug_regions = []
    win = disk(3.0 * px_per_mm)
    density = cv2.filter2D(ink.astype(np.float32), -1, win.astype(np.float32) / win.sum())
    gap_warn_mask = gap["warn"][2]
    if gap_warn_mask.any() and rules["plug_density"] <= 1:
        n, lab, stats, _ = cv2.connectedComponentsWithStats(gap_warn_mask.astype(np.uint8), 8)
        for i in range(1, n):
            m = lab == i
            dens = float(density[m].mean())
            if dens >= rules["plug_density"]:
                x, y, w, h, a = stats[i]
                plug_regions.append(dict(x_mm=round(x / px_per_mm, 2), y_mm=round(y / px_per_mm, 2),
                                         w_mm=round(w / px_per_mm, 2), h_mm=round(h / px_per_mm, 2),
                                                                  surrounding_ink=round(dens, 2),
                                         severe=bool((m & gap["fail"][2]).any())))

    # Specks: isolated ink islands below area floor
    n, lab, stats, _ = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    speck_mask = np.zeros_like(ink); specks = []
    for i in range(1, n):
        a_mm2 = stats[i][4] / px_per_mm ** 2
        if a_mm2 < rules["speck_mm2"]:
            speck_mask[lab == i] = True
            x, y, w, h, _ = stats[i]
            specks.append(dict(x_mm=round(x / px_per_mm, 2), y_mm=round(y / px_per_mm, 2), area_mm2=round(a_mm2, 3)))

    # Counters: enclosed holes (white fully surrounded by ink) below area floor
    inv = (~ink).astype(np.uint8)
    n2, lab2, stats2, _ = cv2.connectedComponentsWithStats(inv, 4)
    counter_mask = np.zeros_like(ink); counters = []; enclosed = 0
    for i in range(1, n2):
        x, y, w, h, a = stats2[i]
        if x == 0 or y == 0 or x + w >= W or y + h >= H:
            continue  # touches the frame = background, not a counter
        enclosed += 1
        a_mm2 = a / px_per_mm ** 2
        if a_mm2 < rules["counter_mm2"]:
            counter_mask[lab2 == i] = True
            counters.append(dict(x_mm=round(x / px_per_mm, 2), y_mm=round(y / px_per_mm, 2), area_mm2=round(a_mm2, 3)))

    min_pos = min_width_estimate(ink, px_per_mm)
    ys, xs = np.where(ink)
    bbox = None if xs.size == 0 else dict(w_mm=round((xs.max() - xs.min()) / px_per_mm, 2),
                                          h_mm=round((ys.max() - ys.min()) / px_per_mm, 2))

    def add(sev, code, msg, regions=None):
        findings.append(dict(severity=sev, code=code, message=msg, regions=(regions or [])[:25],
                             count=len(regions or [])))

    def split(regs): return [r for r in regs if not r["tip"]], [r for r in regs if r["tip"]]
    pf, pf_tips = split(pos["fail"][1]); pw, _ = split(pos["warn"][1])
    gf, gf_tips = split(gap["fail"][1]); gw, _ = split(gap["warn"][1])
    if pf:
        add(rules.get("floor_severity", "FAIL"), "stroke_below_floor", f"{len(pf)} ink feature(s) narrower than the {rules['pos_fail']:.2f}mm floor in {rules['label']}" + (" — PAY-ATTENTION: precedent check, keep as drawn unless the press says otherwise." if rules.get("floor_severity") == "FLAG" else " — will not reproduce."), pf)
    elif pw:
        add("WARN", "stroke_below_safe", f"{len(pw)} ink feature(s) narrower than the {rules['pos_warn']:.2f}mm design target — fine above the floor; no change needed.", pw)
    if pf_tips:
        add("WARN", "tips_will_round", f"{len(pf_tips)} tapering tip(s)/serif point(s) under {rules['pos_fail']:.2f}mm — will round off slightly, not fail.", pf_tips)
    if gf:
        add(rules.get("floor_severity", "FAIL"), "gap_will_plug", f"{len(gf)} knockout/gap(s) narrower than {rules['gap_fail']:.2f}mm" + (" — may fill in; PAY-ATTENTION: precedent check before changing the art." if rules.get("floor_severity") == "FLAG" else " — will fill in."), gf)
    elif gw:
        add("WARN", "gap_tight", f"{len(gw)} knockout/gap(s) narrower than {rules['gap_warn']:.2f}mm.", gw)
    if gf_tips:
        add("WARN", "notches_will_fill", f"{len(gf_tips)} sharp inside notch(es) will fill slightly.", gf_tips)
    severe = [r for r in plug_regions if r["severe"]]; mild = [r for r in plug_regions if not r["severe"]]
    if severe:
        add(rules.get("floor_severity", "FAIL") if process in ("foil", "raised") else "WARN", "foil_merge_risk",
            f"{len(severe)} knockout(s) below the gap floor inside heavy solid mass — classic foil merge. Open the gap or invert the design.", severe)
    if mild:
        add("WARN", "foil_merge_watch",
            f"{len(mild)} tight knockout(s) inside heavy solid mass — above the floor but worth opening.", mild)
    if specks:
        add(rules.get("floor_severity", "FAIL"), "isolated_speck", f"{len(specks)} isolated element(s) under {rules['speck_mm2']}mm² — will fall off or fail to release.", specks)
    if counters:
        add("WARN", "counter_small", f"{len(counters)} enclosed counter(s) under {rules['counter_mm2']}mm² — likely to fill.", counters)
    if process == "die_cut" and enclosed:
        add("WARN", "cut_islands", f"{enclosed} enclosed cut-out(s) — each needs a connector bridge or it drops out.")
    if hyg["open_subpaths"]:
        add("WARN", "open_paths", f"{hyg['open_subpaths']} open subpath(s) — masks and cut files need closed paths.")
    if hyg["grey_fills"] or grey_interior > 50:
        add("FAIL", "grey_fill", f"Grey, tint or near-black fills present ({hyg['grey_fills']} shapes, {grey_interior} interior px) — masks must be pure 100% black.")
    if hyg["white_fills"]:
        add("WARN", "white_shapes", f"{hyg['white_fills']} white-filled shape(s) sitting on top — run clean to knock them out as true holes.")
    if hyg["gradients"] or hyg["filters"] or hyg["rasters"]:
        add("FAIL", "live_effects", f"Gradients {hyg['gradients']}, filters {hyg['filters']}, embedded rasters {hyg['rasters']} — not allowed in production vector.")
    if hyg["strokes"]:
        add("WARN", "live_strokes", f"{hyg['strokes']} shape(s) use live strokes — outline before sending to the die maker.")
    if hyg["text_elements"]:
        add("WARN", "live_text", f"{hyg['text_elements']} live text element(s) — outline in the production copy.")

    fails = sum(f["severity"] == "FAIL" for f in findings)
    flags = sum(f["severity"] == "FLAG" for f in findings)   # House Spec v2 PAY-ATTENTION, never blocks
    warns = sum(f["severity"] == "WARN" for f in findings) + flags
    verdict = "FAIL" if fails else ("PASS WITH WARNINGS" if warns else "PASS")

    report = dict(file=str(svg_path), process=process, process_label=rules["label"],
                  final_width_mm=width_mm, measured_ink_bbox=bbox,
                  resolution=f"{px_per_mm} px/mm ({round(px_per_mm*25.4)} dpi)",
                  thresholds_mm={k: round(v, 3) for k, v in rules.items() if isinstance(v, float)},
                  threshold_provenance=rules["src"],
                  narrowest_ink_mm_p5=min_pos, enclosed_counters=enclosed,
                  vector=hyg, verdict=verdict, fails=fails, warns=warns, flags=flags,
                  pay_attention=bool(flags), findings=findings)

    # Overlay
    vis = np.full((H, W, 3), 255, np.uint8)
    vis[ink] = (40, 40, 40)
    def paint(mask, bgr, grow=2):
        if mask.any():
            m = cv2.dilate(mask.astype(np.uint8), np.ones((grow * 2 + 1,) * 2, np.uint8)).astype(bool)
            vis[m] = bgr
    paint(pos["warn"][0], (80, 160, 255));  paint(pos["fail"][0], (30, 30, 230))     # orange-ish / red
    paint(gap["warn"][0], (255, 200, 120)); paint(gap["fail"][0], (220, 120, 0))     # light blue / blue
    paint(speck_mask, (200, 0, 200), 4); paint(counter_mask, (0, 140, 255), 3)
    for r in plug_regions:
        x0, y0 = int(r["x_mm"] * px_per_mm) - 6, int(r["y_mm"] * px_per_mm) - 6
        cv2.rectangle(vis, (x0, y0), (x0 + int(r["w_mm"] * px_per_mm) + 12, y0 + int(r["h_mm"] * px_per_mm) + 12), (220, 120, 0), 3)
    out_dir = Path(out_dir or Path(svg_path).parent); out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(svg_path).stem
    pad = 60
    canvas = np.full((H + pad, W, 3), 255, np.uint8); canvas[pad:] = vis
    cv2.putText(canvas, f"{verdict}  |  {rules['label'].replace(chr(8212), '-')}  |  {width_mm}mm wide", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9 if W > 900 else 0.6, (0, 0, 0), 2)
    cv2.imwrite(str(out_dir / f"{stem}.preflight.png"), canvas)
    (out_dir / f"{stem}.preflight.json").write_text(json.dumps(report, indent=2))
    return report

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("svg"); ap.add_argument("--width-mm", type=float, required=True)
    ap.add_argument("--process", choices=PROCESS_RULES, required=True)
    ap.add_argument("--px-per-mm", type=float, default=80); ap.add_argument("--out")  # px/mm 80 (was 40): the 0.1 mm v2 floor spans 8 px
    a = ap.parse_args()
    r = analyse(a.svg, a.width_mm, a.process, a.px_per_mm, a.out)
    print(json.dumps({k: r[k] for k in ("verdict", "fails", "warns", "narrowest_ink_mm_p5")}, indent=1))
    for f in r["findings"]:
        print(f"  [{f['severity']}] {f['code']}: {f['message']}")
