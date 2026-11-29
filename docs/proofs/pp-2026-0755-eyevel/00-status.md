# PP-2026-0755 · Levi Flores @ Eyevel · print-ready plates v01 (2026-10-06, Cowork for Austin)

## Shipped
- Live order spec: 250 Painted Edge Business Cards, 32pt Uncoated Bright White, 3.5×2, Edge Color Orange. CMYK 4/4. No foil/UV/emboss → **no mask files**.
- Plates, rebuilt as vector from Levi's source to match approved proof v1 (sha256 994d9d0c…, approved 3 Oct 18:42 UTC):
  - `PP-2026-0755_FRONT_1-CMYK_v01.pdf`: orange C0 M76.5 Y94.5 K0 flood; logo = paper white knockout; logo 97% about its own centre, raised 1.5 mm; the rich-black keyline is dropped.
  - `PP-2026-0755_BACK_1-CMYK_v01.pdf`: layout at 92.5%, centred on trim. Rich black 72/68/67/88 → K100. The second orange (C3.5 stroke) is unified to the main orange. Text rasters are traced to vector (potracer, 8×).
  - `PP-2026-0755_PRODUCTION-KEY_v01.pdf`: specs + C/M/Y/K separations + edge code **EDGE-PMS-021U**.
  - SVG viewing copies of both sides.
- 1/16 in bleed, TrimBox set, DeviceCMYK only, 0 images, 0 fonts.
- Template match vs the proof tiles: front corr 0.98, back 0.91, edge-only diffs.
- Pressman (sonnet subagent) PASS. RISK: back top/bottom are 3.11/3.15 mm from trim, the same as the approved proof.
- Uploaded to the order; internal note `653eca23` (cmd a250a494) @Francis.
- Emailed Francis from info@ (Gmail 1a1102c9f39f1a0a).
- Build script: `build0755_all_v01.py` (this folder). Source: `order-source-files/8656eae2…/eyevel-business-cards-updated-oct-3rd_PP-2026-0755_xsbw.pdf`.

## Pending
- Francis submits to the vendor (no vendor_assignment row yet as of 07:45 UTC).
- Austin double-checks the specs (he said he'd verify in parallel).

## Lesson
- The Oct 3 proof build never produced plate files: only a master PDF that agents couldn't read back. Every approved order needs plates exported at approval (PREPRESS-LAW §5/§7).
