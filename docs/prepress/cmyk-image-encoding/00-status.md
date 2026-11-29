# CMYK image encoding defect (Illustrator opens photos as a negative) · 00-status

Opened 28 Oct 2026 ~05:30 UTC · Cowork (Austin chat) · Lane: Prepress / Plate Room. Rule: `claude/agent-ops/override-2026-10-28-raster-plates-lossless-no-decode.md`. Tool: `claude/prepress/pp_fix_cmyk_jpeg.py` (lossless Flate with PNG row predictors).

## Trigger
Hank (WhatsApp, 28 Oct 07:25 Berlin): "Many files change after I open them … the files opened by AI [Illustrator] are completely different from PDFs." In his screenshots, the PP-2026-0923 BeLighte front opened blue and inverted, and the PP-2026-0928 America's Garage brushed metal opened black.

## Root cause (verified)
- The CMYK raster was embedded as an Adobe-APP14 JPEG (DCTDecode) with `/Decode [1 0 1 0 1 0 1 0]`.
  - Acrobat and Foxit honour the Decode array.
  - Illustrator's PDF import ignores it, so the photo opens as a colour negative.
- Three code paths make this file:
  - Pillow `CMYK .save('x.pdf')` (hard-coded Decode).
  - img2pdf on Pillow CMYK JPEGs.
  - ReportLab drawImage of CMYK images.
- Secondary: empty `BT /F1 … ET` text ops with no font resource.

## Austin's rules (28 Oct)
- Send every fix.
- **The admin's storage is the single archive of the final files sent to production.** Every file that goes to a vendor is uploaded, published and registered on the order, whatever channel it travels by.

## Status per order (28 Oct ~08:05 UTC)
All fixed files keep the same artwork and the same CMYK values; only the encoding changed. Hank emails all go to Gmail thread `1a1810cf12dc147a`.

| Order | Vendor | New files | Storage / portal | Hank email |
|---|---|---|---|---|
| 0928 America's Garage | Hank | FRONT/BACK_1-CMYK_v02 | uploaded + registered (staff, 07:01) | 1st msg: ready to print |
| 0923 BeLighte | Hank (card 2) + 4over (card 1) | v02 all plates; FRONT_1-CMYK_v03 (website) by Orders Autopilot | registered | HOLD until Erika approves proof v2 (sent 07:40 UTC by Orders Autopilot) |
| 0766 | Hank | FRONT/BACK_1-CMYK_v05 | package v3 published (230621f3) | msg 1a1817a144c5bd18, attached |
| 0853 | Hank | FRONT_1-CMYK_v04 + 3 dead-text plates v04 | uploaded, **not published** (package mixes plain and 123M foil files) | msg 1a1817a144c5bd18, attached |
| 0906 Vatican Realty | Hank | FRONT_1-CMYK_v02, BACK_1-CMYK_v03 (600 ppi, 2×2 average from 1200 ppi; lossless 1200 ppi was 19 MB, over the 15 MB upload cap) | package v3 published (cf96f227) | msg 1a18184e30765512, attached |
| 0844 | 4over | FRONT/BACK_1-CMYK_v02 | package v2 published as archive (ec9f27fa), no vendor alert | n/a; Francis to swap at 4over if not printed |

## Pending (needs a human or staff session)
- [ ] Register the new versions on the Print files card for 0766, 0853, 0906, 0844 (`file_clinic_register_version` is staff-only).
- [ ] 0853: pick the correct foil files (plain MATTE-SILVER v01 vs MATTE-SILVER-123M v03), then publish one clean package.
- [ ] Francis: 0844 at 4over, and 0923 card 1 (hold until proof v2 is approved, then key with FRONT_1-CMYK_v03).
- [ ] Hank confirms "OK" after opening in Illustrator.
- [ ] Triage the other audit findings:
  - 0764: empty v2 front file (most urgent)
  - 0645: RGB images in the CMYK plates
  - RGB / photo rasters in the foil plates of 0853, 0824, 0872
  - missing TrimBox on several mask plates
- [ ] Patch the generators (`pp_plates.py`, `raster-repair/build_print_qr1498.py`, `build0752_cmyk_v01.py`, Plate Room templates) to use `cmyk_image_to_pdf()`.
- [ ] Lovable PRF-GUARD-1 (server-side, no tokens): prompt drafted in this folder; Austin decides on the send.
- [ ] Agent upload cap is 15 MiB; print masters can exceed it. Either raise the cap for application/pdf print files, or make the plate writers default to 600 ppi lossless.

## Long-term code changes (proposal)
1. **One writer, one gate.**
   - All raster plates go through `cmyk_image_to_pdf()`.
   - `pp_preflight.py` gets check B9 "vendor-safe images". It fails a plate with: a DCT CMYK image with Decode, a JPEG in a plate, an RGB image, a dead font ref, an empty file, or a missing TrimBox.
2. **Server gate (PRF-GUARD-1)** on registration and Publish to vendor, with a Fix button.
3. **Vendor's-eye QA render**: also render each plate with Decode ignored; any difference blocks.
4. **PDF/X-4 output**: embedded ICC OutputIntent, TrimBox/BleedBox, lossless images.
5. **Plate manifest** in every package.
6. Folds into the File Checker Tier 2 / vendor pre-submit check.
