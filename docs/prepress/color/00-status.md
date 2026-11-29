# Process colour engine (Curated CMYK snap + press-optimized grade) · 00-status

Owner: Austin. Started 2026-10-06 (Cowork, Austin chat). Lane: Prepress / Plate Room. Law: `claude/prepress/PREPRESS-LAW.md` §11 (v1.1).

## What shipped (6 Oct)
- **`pp_cmyk.py`**: one engine, three entry points.
  - `snap "#hex" "cmyk(…)" --stock coated|uncoated`
  - `svg in.svg out.svg`: writes `data-cmyk-map` for the plates
  - `raster in.png out --mode auto|press|faithful|graphic`: CMYK TIFF, report JSON, compare sheet
  - `colour_key()`: the customer-safe chip table for proofs
- **`pp_cmyk_config.json`**: every threshold and grade knob, versioned (`2026-10-06.1`); reports carry the config hash.
- **`pp_cmyk_lib.py`**: `fetch` scrapes the Swatchos chart (903 builds); `build` computes Lab for coated (GRACoL 2013 CRPC6) and uncoated (CRPC3) with LittleCMS floats. The library JSON is regenerated locally, because the project is at its size cap.
- **`pp_plates.py`**: multi-colour process plates. Each colour's exact build goes into the DeviceCMYK PDF. A colour with no build is refused, and white/paper shapes are dropped.
- **Validation:**
  - The chart hexes match a GRACoL coated simulation of their own builds (median 1.4 dE00, p90 2.2), so the chart is a coated reference.
  - Uncoated differs by a median of 3.0 dE00 (p90 6.4), as expected.
- **Tests** (3 images × 2 stocks, Drive files):
  - **Berlin collage, press grade.** Mean on-press chroma: coated 25.1 → 30.2, uncoated 22.8 → 28.3. Median change vs a plain conversion: 3.9 dE (coated), 4.2 dE (uncoated). TAC is within limits on both stocks.
  - **Navy logo.** Flagged out of CMYK reach: gamut loss 7.5 dE coated, 21.8 dE uncoated. Kept as the ICC build with the PANTONE/foil advisory.
  - **Gradient logo.** Correctly not posterized (no flat clusters).
  - **Determinism.** The same input gives the same output: identical TIFF MD5.
  - **SVG test.** 8 colours → 5 Curated builds, plus K100 for black and paper for white. Plate PDF carries exactly those builds; preflight B3/B6 pass.

## Findings
1. **DB `colourants` series `ppc` is not the Swatchos chart.**
   - Only 27 of 903 recipes match. Family 001 matches; the rest is a generated hue wheel (e.g. 002-0 = C0 M100 Y100 K5).
   - Anything built on the DB `ppc` codes (e.g. the 0761 navy test's "024-1 / 025-2") uses different numbering from Austin's physical cards.
   - The engine uses the chart.
   - **Ask:** reload `ppc` from the chart. Code mapping is 001 → 001-0, 001.1 → 001-1. Take a backup table first. This changes customer-visible library data, so it waits for Austin's go.
2. **Uncoated TAC.** The CRPC3 profile's own maximum is 280%. Law §4.3 now says 280 uncoated / 320 coated (was 300 / 320).
3. **Navy, electric blue, bright orange and red lose the most on uncoated**, which matches the Color Bridge lesson. The advisory steers to PANTONE / foil / coated stock.

## Pending
- **Austin:**
  - (a) go on the DB `ppc` reload;
  - (b) the default grade for illustrated/graphic customer art: press-optimized as "Our take" beside "As you sent it" (current default), or press-optimized straight to press;
  - (c) a measured card sheet per stock.
- **Wire it in:**
  - the proof template gets the Colour Key block (`proof_template_v3_reference.py`);
  - `pp_preflight.py` gets F6–F9;
  - the Orders Autopilot calls `pp_cmyk` before `export_side` on every process-colour job.
- **Golden set:** 30–50 past process jobs, graded by Aurora and Tom. Tune `pp_cmyk_config.json` and log each change here.
- **Hosting:** move the prepress engines into a private repo plus a small container service the Lovable edge functions call (plan in the reply to Austin, 6 Oct).

## Side ideas (not yet in IDEAS-INBOX; the project is at its size cap)
- Measured Curated CMYK: print the 903 builds on our two house stocks once, spectro them, and use the measured Lab instead of the profile.
- Penpot (open source, SVG-native, has an MCP) as the designers' browser touch-up tool for engine output. Not in the agent pipeline.
- `colourants` v2 gets a `lab_coated` / `lab_uncoated` column, so the site's colour pickers show press-true chips.

## Next step
Austin's go on the DB reload. Then the Colour Key goes into the proof template, and the next process-colour order runs through `pp_cmyk` end to end.
