# PRF-GUARD-1 · Lovable prompt (BUILD only, no publish) · DRAFT, not sent

Status: drafted 28 Oct 2026 in Cowork. It touches the file registration + publish path, so send it in the 06:00–12:00 UTC window once Austin agrees. No AI, no cron.

---

Add a code-only "vendor-safe file" check to print files, so we never again send a vendor a PDF that opens differently in Illustrator than in Acrobat.

**Why.** On 28 Oct our China vendor opened PP-2026-0923 and PP-2026-0928 in Illustrator. The photo came out as a colour negative: blue on one, black on the other. Cause: the CMYK image was embedded as a JPEG (`/DCTDecode`, Adobe APP14) with `/Decode [1 0 1 0 1 0 1 0]`. Acrobat honours the Decode array; Illustrator ignores it.

**Please build:**

1. **`checkVendorSafePdf(bytes)`**, a shared server module (pdf-lib or a minimal object walker; no Ghostscript/MuPDF). For every page and every image XObject, including ones nested in Form XObjects, it flags:
   - `inverted_cmyk_jpeg`: ColorSpace DeviceCMYK (or ICCBased N=4) + a filter chain containing DCTDecode + Decode `[1 0 …]`. Severity **block**.
   - `jpeg_in_plate`: any DCTDecode image in a file whose category is print_file/production. Severity **warn**.
   - `rgb_image_in_cmyk_plate`: DeviceRGB/ICC N=3 image in a file named `*CMYK*`. Severity **block**.
   - `dead_font_ref`: `Tf` inside BT/ET with no /Font resource. Severity **warn**.
   - `missing_trimbox`: severity **warn**.

   Return `{ok, issues:[{code, severity, page, object, message}]}`. Store it on `files.prf_check` (column exists) when a print file is registered or uploaded.
2. **Gate on publish.** `order.publish_print_package` and the "Publish to vendor" button refuse when any file in the package has a **block** issue. The error, in words: "PP-…_FRONT_1-CMYK_v01.pdf: the photo will open inverted in Illustrator. Use Fix." Warnings need `warning_ack_note`, as today.
3. **Fix button** on the Print files card for `inverted_cmyk_jpeg`. Server-side: decode the JPEG to true CMYK values (apply the Decode inversion), re-embed it as FlateDecode with no Decode, and save as the next version in the same lineage, as a draft, with build note "lossless CMYK re-embed, ink values unchanged". The pixel logic is in `claude/prepress/pp_fix_cmyk_jpeg.py` (Python reference); port it to TS (jpeg-js or a WASM libjpeg decoder). If decoding in the edge function is too heavy, enqueue it for the Plate Room worker instead and show "Fix queued".
4. **Badge** on each file chip: green "Opens the same in Illustrator", red "Opens inverted in Illustrator", amber for warnings.
5. **Backfill report** (read-only): run the check on every print_file/production PDF of orders in status production/approved and list the blocked ones (order, file, vendor). No auto-fix in the backfill.
6. **Tests:**
   - A Pillow-made CMYK PDF (DCT + Decode) is blocked and the Fix output passes.
   - A Flate CMYK PDF passes.
   - A vector-only plate passes.
   - Publish is refused with a block issue and goes through after Fix.

No price changes, no customer-facing change, no AI calls. Run the full build and fix until it passes. BUILD only, do not publish.
