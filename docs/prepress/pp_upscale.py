#!/usr/bin/env python3
"""
Print Peppermint - pp_upscale.py v2  (UPSCALE-BEFORE-TRACE, Austin 15 Oct 2026)

Every customer raster is cleaned up BEFORE any trace (potrace, vtracer, Recraft,
Vectorizer.AI) and before any 2D proof is drawn from it. Never trace at native size.

DEFAULT (Austin, 15 Oct 2026): Nano Banana Pro 4K redraw. "Even if it's not 100% one-to-one,
it's crisp and clear." Slight redraw of letterforms is accepted for low-res client art.
  1. prep:     python3 pp_upscale.py prep in.jpg            -> in_nbp_in.png + in_nbp_meta.json
               (pads with white to the nearest aspect NB Pro supports, so it can't reframe)
  2. generate: Nano Banana Pro at 4K on in_nbp_in.png with NB_PROMPT and the aspect in meta.
               Platform: Ops Bus files.nbp_upscale (once PREPRESS-NBP-1 is live).
               Agents today: Higgsfield generate_image, model nano_banana_pro, resolution "4k",
               medias=[{value: <media_id>, role: image_references}], aspect_ratio = meta.aspect.
  3. register: python3 pp_upscale.py register nbp_out.png in_nbp_meta.json -o in_clean.png
               (crops the padding, scales back to 6x the source frame and aligns it onto the
               source so plates keep their exact positions; prints alignment IoU)
  4. read-back: every word, number, @handle, URL and email in in_clean.png must match the source
               (NB Pro sometimes changes small characters). Any mismatch: typeset that line with
               the matched/licensed font, or use route A for that region. Never ship a changed character.
  5. trace in_clean.png (pp_trace.py --upscale 1 / Recraft vectorize), plates, then the 2D proof
     from the cleaned vectors.
FALLBACK route A ("plain 6x", free code): python3 pp_upscale.py plain in.jpg -o in_up.png
  Use when NB Pro is down/over cap, when registration IoU < 0.90, or for a region that failed read-back.
Colour art: same flow on the RGB file; separate inks AFTER the cleanup.
Log in build_notes / internal note: "UPSCALE: NBP4K (aspect, reg IoU)" or "UPSCALE: A 6x (reason)".
"""
import argparse, json
import numpy as np, cv2

NB_PROMPT = ("Upscale this exact image to a crisp high-resolution version. Reproduce the same "
             "artwork exactly: same letterforms, stroke weights, contrast, serifs, terminals, spacing, "
             "colours and position in frame. Flat solid colour areas, perfectly smooth razor-sharp "
             "edges, no grey halos, no JPEG noise, no texture, no shadows. Keep the white margins as "
             "they are. Do not redesign, restyle, re-letter, add or remove anything.")
NB_ASPECTS = ["1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"]


def flatten_alpha(img):
    """Transparent PNG logos: composite onto white so transparent pixels don't read as ink."""
    if img.ndim == 3 and img.shape[2] == 4:
        a = img[:, :, 3:4].astype(np.float32) / 255.0
        return (img[:, :, :3].astype(np.float32) * a + 255.0 * (1 - a)).astype(np.uint8)
    return img


def factor_for(h, w):
    long = max(h, w)
    if long < 1300: return 6
    if long < 2000: return 4
    if long < 4000: return 2
    return 1


def plain_upscale(img, factor=None):
    """Route A: Lanczos 6x (4x/2x for big files) + light blur. Free, deterministic."""
    img = flatten_alpha(img)
    f = factor or factor_for(*img.shape[:2])
    big = cv2.resize(img, None, fx=f, fy=f, interpolation=cv2.INTER_LANCZOS4)
    return cv2.GaussianBlur(big, (0, 0), 0.33 * max(f, 1.5)), f


def nbp_prep(img, margin=0.04):
    """Pad with white to the nearest NB Pro aspect (plus a small margin) so NB Pro can't crop or reframe."""
    img = flatten_alpha(img)
    if img.ndim == 2: img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    h, w = img.shape[:2]
    m = int(round(max(h, w) * margin))
    H, W = h + 2 * m, w + 2 * m
    r = W / H
    def ar(s): a, b = s.split(":"); return int(a) / int(b)
    best = min(NB_ASPECTS, key=lambda s: abs(np.log(ar(s) / r)))
    if ar(best) >= r: W2, H2 = int(round(H * ar(best))), H
    else: W2, H2 = W, int(round(W / ar(best)))
    x0, y0 = (W2 - w) // 2, (H2 - h) // 2
    canvas = np.full((H2, W2, 3), 255, np.uint8)
    canvas[y0:y0 + h, x0:x0 + w] = img
    return canvas, {"aspect": best, "pad_w": W2, "pad_h": H2, "x0": x0, "y0": y0, "w": w, "h": h,
                    "factor": factor_for(h, w)}


def _ink(g):
    g = g if g.ndim == 2 else cv2.cvtColor(g, cv2.COLOR_BGR2GRAY)
    _, b = cv2.threshold(cv2.GaussianBlur(g, (0, 0), 1.0), 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return b


def nbp_register(nb_out, meta, source):
    """Crop NB output back to the source frame at `factor` x, then align it onto the source
    (affine ECC) so every element sits exactly where the customer put it."""
    f = meta["factor"]
    Hp, Wp = nb_out.shape[:2]
    sx, sy = Wp / meta["pad_w"], Hp / meta["pad_h"]
    crop = nb_out[int(round(meta["y0"] * sy)):int(round((meta["y0"] + meta["h"]) * sy)),
                  int(round(meta["x0"] * sx)):int(round((meta["x0"] + meta["w"]) * sx))]
    W, H = meta["w"] * f, meta["h"] * f
    crop = cv2.resize(crop, (W, H), interpolation=cv2.INTER_AREA)
    ref, _ = plain_upscale(source, f)                    # where things must land
    a = cv2.GaussianBlur(_ink(ref).astype(np.float32) / 255, (0, 0), 2 * f / 6 + 1)
    b = cv2.GaussianBlur(_ink(crop).astype(np.float32) / 255, (0, 0), 2 * f / 6 + 1)
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        _, warp = cv2.findTransformECC(a, b, warp, cv2.MOTION_AFFINE,
                                       (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error:
        pass
    out = cv2.warpAffine(crop, warp, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))
    ia, ib = _ink(ref) > 0, _ink(out) > 0
    iou = float((ia & ib).sum() / max((ia | ib).sum(), 1))
    return out, {"reg_iou": round(iou, 3), "warp": np.round(warp, 4).tolist(),
                 "ok": iou >= 0.90, "note": "IoU < 0.90: NB Pro moved/changed too much, use route A"}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["prep", "register", "plain"])
    ap.add_argument("img"); ap.add_argument("meta", nargs="?"); ap.add_argument("-o", "--out")
    ap.add_argument("--source", help="register: original customer file (default: meta['source'])")
    a = ap.parse_args()
    if a.mode == "prep":
        im = cv2.imread(a.img, cv2.IMREAD_UNCHANGED)
        canvas, meta = nbp_prep(im)
        stem = a.img.rsplit(".", 1)[0]
        cv2.imwrite(stem + "_nbp_in.png", canvas)
        meta["source"] = a.img; meta["prompt"] = NB_PROMPT
        json.dump(meta, open(stem + "_nbp_meta.json", "w"))
        print(json.dumps({k: v for k, v in meta.items() if k != "prompt"}))
    elif a.mode == "register":
        meta = json.load(open(a.meta))
        src = cv2.imread(a.source or meta["source"], cv2.IMREAD_UNCHANGED)
        out, rep = nbp_register(cv2.imread(a.img, cv2.IMREAD_COLOR), meta, src)
        cv2.imwrite(a.out or a.img.rsplit(".", 1)[0] + "_clean.png", out)
        print(json.dumps(rep))
    else:
        big, f = plain_upscale(cv2.imread(a.img, cv2.IMREAD_UNCHANGED))
        cv2.imwrite(a.out or a.img.rsplit(".", 1)[0] + "_up.png", big)
        print(json.dumps({"route": "A", "factor": f, "out_size": list(big.shape[:2][::-1])}))
