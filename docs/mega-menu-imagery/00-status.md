# Mega menu imagery: 00-status

Round 1 (3 Oct, MM-1/MM-1b, 12 tiles) is archived in the brain repo: `docs/mega-menu-imagery/00-status-round-1.md`.

## MM-BC-1 · Business Cards tile (26 Oct 2026, Austin chat): BUILT, awaiting publish
- **Problem:** NAV-PRODUCTS-2 split Business Cards out of Cards & Stationery, but the Products panel fell back to `MEGA_PRODUCT_CARDS_STATIONERY` for any family without a tile, so both columns showed the OSTROW set.
- **Made:** Higgsfield `nano_banana_pro` (served as nano_banana_2), 21:9 2K, 4 variants, seeded from the round-1 job IDs b94e3412 (set and light) + ddde20e1 (foil). Pick **aa1253d7-ded6-4708-9cab-1c73af082e67**: an invented studio "VELL" in four finishes (coral painted-edge stack, gold foil on black soft-touch, coral letterpress on cotton, raised gloss on black) on the slate plinth. Rejected: c1a1dc36 (tent cards), 470db5e9 (garbled spot UV), 101cf512 (square stack). About 8 Higgsfield credits.
- **Files:** 960×407 webp (18,110 B, sha256 bffac4c8…44802a) + master PNG in the brain repo `docs/mega-menu-imagery/`.
- **Lovable:** sent 06:05 UTC in the window (`umsg_01m5vczsqyen588fsjmc0ch45s`). **Built at commit `f76bb896`, 3 cr.** The asset hash matches. New `MEGA_PRODUCT_TILE_BY_FAMILY` (one tile per family, no shared fallback), `ProductsMegaMenu.tsx` reads it with width/height, guard test `src/__tests__/mega-menu-products-tiles.test.ts` 4/4, build OK, 5 distinct tiles checked at 1440/1280.

## Pending
- **Austin: publish** (Austin-only). Default if silent: it stays in preview.
- Optional nitpick: the coral V on the stack and the gold V are drawn slightly differently (invisible at menu size).
- Any new Products family now needs its own tile in `megaMenuImages.ts`; the guard test fails without one.
