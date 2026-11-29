# Override 6 Nov 2026 (Austin, Cowork, PP-2026-1028): how to build cold-foil files

1. **Cold foil is not hot foil.** Never flatten a gradient or photo logo into solid foil colours.
   - The colour, including gradients and fades, lives in the CMYK layer that prints over the foil.
   - Use continuous-tone CMYK (an image or vector gradients) clipped to the foil shapes.
2. **The mask is black = foil, white = no foil.**
   - Anything in the mask with no ink on top prints silver. Use that on purpose (e.g. a silver name).
   - Anything meant to read as clean white must be left out of the mask and left with no ink, so it stays paper white.
3. **Avoid abrupt drop-offs.** When a fade runs into a white shape (e.g. a face in a logo), consider putting that shape on the foil too, so the colour fades into silver.
4. **Don't put dead black over foil.** Keep rich black off foil areas; small K (≤30%) is fine to deepen a colour.
5. **Customer proofs show the current version only.** No v1/v2 comparison tiles.
6. **Match the render the customer bought.** If they paid for a render, the CMYK over the foil should reproduce that render's colour field.

Reference build: `claude/orders/pp-2026-1028-civic/00-status.md` (v04).
