MM-BC-1 · Products mega menu: give Business Cards its own photo tile

BUILD ONLY. Do not publish. Front end only: no migration, no DB, no AI, no cron.

## Problem
In the desktop Products mega menu, the Business Cards column shows the same photo as Cards & Stationery (the OSTROW letterhead/envelope/notecard set). The panel picks a tile per family and every family that isn't invitations, packaging or marketing-print falls back to `MEGA_PRODUCT_CARDS_STATIONERY`, so business-cards and stationery render the same image.

## Change
1. Add the attached file **byte for byte** as `src/assets/mega-menu/mega-products-business-cards.webp` (960 × 407 WebP, about 18 KB). Don't re-encode, resize or crop it.
2. In `src/data/megaMenuImages.ts`, under PRODUCTS, add:
   ```ts
   import megaProductsBusinessCards from "@/assets/mega-menu/mega-products-business-cards.webp";

   export const MEGA_PRODUCT_BUSINESS_CARDS = tile(
     "mega-products-business-cards",
     megaProductsBusinessCards,
     960,
     407,
     "Four business cards for one studio: a stack with coral painted edges, gold foil on black soft-touch, coral letterpress on cotton and raised gloss on black",
   );
   ```
3. In the Products mega-menu panel (the component that renders `products-nav-grid` / `data-products-desktop`), map tiles **explicitly per family slug**, with no shared fallback:
   - `business-cards` → `MEGA_PRODUCT_BUSINESS_CARDS`
   - `stationery` → `MEGA_PRODUCT_CARDS_STATIONERY`
   - `invitations` → `MEGA_PRODUCT_WEDDING_EVENTS`
   - `packaging` → `MEGA_PRODUCT_PACKAGING_RETAIL`
   - `marketing-print` → unchanged (its family `tile.image`)

   Put this map next to the tiles in `megaMenuImages.ts` (e.g. `MEGA_PRODUCT_TILE_BY_FAMILY`) and have the panel read it. Pass `width`/`height` to the `<img>` so the frame never shifts. Keep `loading="lazy"`, the `aspect-[16/7]` frame and `object-cover`.
4. If the phone/tablet Products accordion shows family photos, use the same map there.
5. Guard test: every family in `FAMILY_ORDER` resolves to a tile, and no two families in the Products panel share an image `src`. A future family without a photo must fail the test, not silently reuse another family's image.
6. Don't touch the Finishes/Materials tiles, `productNav.ts` family `tile.image` values, the family hubs or the homepage.

## Check
- Preview at 1440 and 1280 px, light and dark: Business Cards shows the new four-card photo; Cards & Stationery still shows the OSTROW set; no layout shift when the panel opens.
- Reply with the commit, the test result and a screenshot of the open Products panel.

Rollback: revert the commit (one asset + `megaMenuImages.ts` + the panel file + the test).
