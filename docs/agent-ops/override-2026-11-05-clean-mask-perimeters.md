# Override 2026-11-05: masks and plates get a clean, intentional perimeter (Austin, Cowork, on PP-2026-0860)

Austin, 5 Nov 2026: "I don't find the masking file for the raised gold foil very clean. I see that it's quite jagged around the letters... I want our vector mask files to be as crisp and clean as possible around the perimeter to avoid any kind of jaggedness, unless it's part of the style of the piece... we need to upscale things to 4K and then do a conversion or retrace... Our foil masks, our embossing masks, our die cut, our letterpress, spot color, and masking files all need to be as clean and crisp as possible, with a perfectly intentional perimeter."

Applies to the vector engine (art-director / Recraft pipeline), Plate Room, Orders Autopilot prepress, Pressman pass, and Aurora/Tom. Board run: fold a pointer into `standing-overrides.md` and PREPRESS-LAW.

## The rule
1. **Scope:** foil, raised foil, emboss/deboss, letterpress, spot colour, spot/raised UV, die-cut and any other mask plate.
2. **Best source first.** Use the customer's vector if it exists. If the art is a font, set the font. If it's raster, trace from the highest-resolution source we have, upscaled to at least 4K on the long side before tracing; never from a downsized preview.
3. **Clean-up pass on every traced mask** (what fixed PP-0860, in this order):
   - close small bites and open small burrs (pixel noise, texture, leaf tips) at about 0.5–1% of the mark's height;
   - straighten long runs that are nearly vertical or horizontal (stems, crossbars, serif bases) to true straight lines;
   - smooth the remaining curves (no wobble), then curve-fit (potrace-style, corners kept where the art has corners);
   - keep registration: the clean mask must overlap the old one (IoU ≥ 0.95) unless the change is intended.
   Reusable script: `claude/prepress/clean_mask_perimeter.py`.
4. **Intentional texture stays.** Distressed, hand-drawn, brush or letterpress-texture art keeps its edge. The test: would the designer have drawn this wobble on purpose?
5. **QA before a plate ships:** render the mask at 4K, view a 2× crop of the letter edges. Jagged, wobbly or nibbled edges that aren't the style = fix it first. Pressman line: `✂️ Mask edge: clean | fixed | intentional texture`.
6. **Where art crosses in front of a foil/emboss area,** the cut follows the crossing shape as one smooth curve, never a stair-step.
7. **Admin build:** MASK-EDGE-1 (deterministic edge-roughness score on plate upload, warning chip on the Review Desk; no AI), sent 5 Nov as an amendment to REPRINT-FAULT-1 + CONTRAST-CHECK-1.

## First case
PP-2026-0860 raised gold H&H: v02 traced from a low-res mask had notched stems; v04 rebuilt (bites closed, stems straightened, curves smoothed, same registration, IoU 0.975). In proof v4, 5 Nov.
