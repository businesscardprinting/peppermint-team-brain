# Standing override 2026-10-22: raster (Photoshop-style) customer art: repair + upscale, don't vector-redraw

Source: Austin in Cowork, 22 Oct 2026, on Roberto Gariffo @ Vatican Realty Group (QR-2026-1498). Board run: fold into standing-overrides and the prepress/vector-engine docs.

"We're not going to simplify and do the vector thing… just clean it up and upscale it… Nano Banana re-render it at 4K, balance the colors and contrast, since it will be printed four-color process CMYK… It's really a raster-based design for Photoshop, which is what he wants… Not necessarily reinterpret, but just repair and upscale and prepare its print-ready files for four-color process printing." / "Bake in $95 of design work to clean things up."

## When this applies
Customer art that is a full-color raster with shading, 3D metal, gradients or photo texture (typical AI mockups), printed CMYK (not foil, letterpress or spot). The customer wants their art as is. The vector engine and the "redraw for foil" path don't apply.

## Pipeline (worked example: QR-2026-1498, script `claude/prepress/raster-repair/build_print_qr1498.py`)
1. **Open every file.** Find the real card area. AI mockups bake in a fake card edge, rounded corners, highlights and a surround, often at the wrong ratio (Roberto's front was 2.34:1 inside a 3.5×2 page). Crop just inside the mock edge.
2. **Layout comp first (local, no AI):** place the art on a 16:9 canvas so that, once fitted to the 3.75×2.25 in page, everything sits inside the 1/8 in safe zone. Never stretch to fix a wrong ratio; extend background instead.
3. **Nano Banana Pro 4K restore** (Higgsfield `nano_banana_pro` 4K, or Recraft `image_edit` model `nano_banana_pro_4k` when Higgsfield is out of credits). Prompt = "faithful high-resolution restoration as flat print artwork… keep every element, word and position exactly… remove mock card edge/highlight/rounded corner… one continuous seamless background… colour for CMYK: no blown highlights, no neon". List every word to spell. Make 2 variants; pick by reading the text letter by letter at 100%.
4. **Background flatten + recompose (local):** the model leaves banding where the original card ended. Estimate the background field from dark pixels, pull it to one tone, feather into a generated grain background, fit to 3.75×2.25 in at 1200 ppi, all art inside safe.
5. **Text the customer adds or corrects is typeset, not AI-rendered** (e.g. DRE number): match size, leading and left edge of the neighbouring lines, gold sampled from the art.
6. **CMYK:** sRGB → FOGRA39 coated (relative colorimetric + black point compensation), cap total ink at 300% (pull CMY, keep K). Export PDF with TrimBox/BleedBox + lossless TIFF. File names carry the build: `…_CMYK-4-4_32PT-GLOSS-LAM_v01`.
7. **Proof v1/v2 = the print file** (Peppermint-branded sheet, trim line with corner radius, safe zone, faded bleed) + 2 renders seeded from the print file. The render is a mood shot; the 2D proof is exact.
8. **Price:** normal markup on landed + a flat file-work line baked in ($95 here; more if the art needs real rebuilding).

## Production notes
- 32pt gloss lamination with rounded corners isn't a North American trade stock (checked 22 Oct: 4over, SinaLite, Zoo, ND4C, Navitor, Axiom, Vistaprint, PrintPlace…). The only off-the-shelf match was a Canadian reseller printer. Default route is Hank: gloss lam costs about the same as 32pt silk/matte lam there.
- Dark full-bleed art on a white-core 32pt shows a white edge; offer black painted edges (+$75 per set).
- Framed designs: keep the frame inside the 1/8 in safe zone (cutting tolerance shows on frames near the edge).
