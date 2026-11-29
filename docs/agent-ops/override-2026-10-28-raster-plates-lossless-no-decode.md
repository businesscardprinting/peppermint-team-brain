# Override 2026-10-28: raster print plates are lossless CMYK, never a CMYK JPEG

Source: Austin, Cowork, 28 Oct 2026, after Hank reported that "many files change after I open them" (PP-2026-0923 BeLighte front opened blue, PP-2026-0928 America's Garage front opened black). Austin asked for files that don't slow production or cause reprints. Incident and code plan: `claude/prepress/cmyk-image-encoding/00-status.md`. The board run should fold this into standing-overrides and PREPRESS-LAW §4.

## What went wrong
Our plate scripts embedded every CMYK photo or texture as an **Adobe-inverted CMYK JPEG with `/Decode [1 0 1 0 1 0 1 0]`**. Acrobat, Foxit and our own previews honour the Decode array, so the file looks right to us. Illustrator's PDF import ignores it, so the vendor's designer sees a colour negative. Vectors are not affected, so text and frames look fine and only the picture is wrong. This is why the files "look different in AI than in the PDF".

Three code paths make this file:
- Pillow `cmyk_im.save('x.pdf')`. Pillow's PdfImagePlugin always writes CMYK as DCT + Decode. Used in `raster-repair/build_print_qr1498.py` and many build scripts.
- img2pdf on a Pillow CMYK JPEG (`build0752_cmyk_v01.py`).
- ReportLab / svglib `drawImage` of a CMYK image (`pp_plates.py`-style plates, e.g. the 0923 and 0928 FRONT_1-CMYK files).

The same files are also lossy JPEG (Pillow defaults to q75), which is a quality loss on a "print-ready" photo.

## Rules (all agents and designers, now)
1. **Never write a CMYK raster into a print PDF as JPEG.** Build raster plates with `cmyk_image_to_pdf()` in `claude/prepress/pp_fix_cmyk_jpeg.py`. It writes lossless Flate, no Decode, TrimBox/BleedBox, and an optional OutputIntent with the embedded ICC. Mixed raster + vector plates: write the raster layer with this writer first, then place the vectors (or use pikepdf to add the image as Flate).
2. **Before any plate is registered or released, run** `python3 -I pp_fix_cmyk_jpeg.py in.pdf out.pdf`. If it reports "N CMYK image(s) re-embedded", the input had the defect; ship `out.pdf` as the next version. It also strips the empty `BT /F1 … ET` op that makes poppler print "Unknown font tag 'F1'".
3. **Proof check = vendor's view.** Plate QA renders each CMYK plate twice: once normally and once with any image `/Decode` ignored. If the two differ, the plate fails.
4. Proof images and renders for customers are not affected; this rule covers vendor print files only.
