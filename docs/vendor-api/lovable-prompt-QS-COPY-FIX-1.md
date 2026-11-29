QS-COPY-FIX-1 · two Standard business-card data fixes (Austin, 22 Oct 2026). Small, code only, no DB, no AI. BUILD only, do not publish.

## 1. Painted edge: 16 colours everywhere, not 6
- The `/business-cards/painted-edges` page and `src/data/color-swatches.ts` already show the 16 Standard edge colours (EDGE-COLORS-16):
  - flat: Red, Orange, Yellow, Turquoise, Blue, Purple, Pink, Brown, Black
  - pearlescent: Pearl Orange, Gold, Pearl Yellow, Pearl Green, Pearl Blue, Pearl Lavender, Pearl Raspberry
  - plus the separate "White (no paint)" option from EDGE-GALLERY-16.
- But `src/lib/pricing.ts` → `essential-edge-painted` → option `edge-color` still lists 6 values (Gold, Silver, Black, Red, Blue, Custom). So the cart, order items, proofs and admin can carry a colour the Standard line doesn't make (Silver, Custom).
- **Fix:** build the `essential-edge-painted` `edge-color` values from the same source the page uses (`color-swatches.ts`), so there is one list. Include White (no paint) as the last value. Remove "Silver" and "Custom". Custom/Pantone edges belong to the Custom page (`/business-cards/painted-edges/custom-edge-finishing`), and the Standard picker keeps its "Need a Pantone edge? → Custom" link.
- **Default:** Black.
- Check every consumer of these values (cart line labels, order item options, proof/PR package, vendor router, Buy Now catalog `BC-EDGE-CLASSIC`, both `src/lib/buy-now/catalog.ts` and `supabase/functions/_shared/buy-now/catalog.ts`) and map any stored legacy value (gold/silver/red/blue/black/custom) to a sensible label so old orders still display.
- Leave the studio-tier `edge-painted` product's options alone (that's Custom), but its label list shouldn't claim to be the Standard 16.
- Extend `src/__tests__/edge-colours-16.test.ts`: the pricing option list equals the page list (16 + White no paint), and there's no "custom" value on the Standard product.

## 2. Raised foil business cards are 20pt, like raised spot UV
- Raised foil (`raised-foil-soft-touch`, `/business-cards/foil/raised-foil-soft-touch`) is printed on the same **20pt soft-touch suede** card as raised spot UV.
- The Buy Now catalog (`BC-RFOIL-CLASSIC`, both catalog copies) says "16pt Suede" / "soft-touch suede 16pt" / material "16pt soft-touch suede". Change to 20pt in the title, spec, material and feedTitle.
- Then sweep the site for any other "16pt" claim about raised foil business cards and make it 20pt: page copy, FAQs (`bcProductFaqs.ts`), SEO heads (`bcProductHeads.ts`), `pageCopy.generated.ts`, JSON-LD, llms.txt and llms-full, merchant feed, comparison and guide pages, Studio rulebook copy if it states the stock for this product.
- Don't change other products' 16pt claims (silk, postcards etc.).
- Add a small test: the raised foil Buy Now entry and page head say 20pt.

Run the full `bun run build` and fix until exit 0. Update any snapshot tests this changes. Reply with the commit and the list of files touched.
