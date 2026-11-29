NAV-PRODUCTS-2 · Products menu rebuilt around what people come to buy (Austin, 22 Oct 2026). Front end + nav data only, no DB, no AI. BUILD only, do not publish.

## Goal
A visitor should reach the exact product they want to buy in **two clicks** (open Products → click the product), on desktop and phone, and see at a glance which products they can **buy now with a fixed price** (our Standard / Quick Ship line, ships in days) versus **Custom** (quoted, about 3 weeks). Secondary goals: clean category structure for SEO/AEO/LLMs (consistent breadcrumbs, hub pages with ItemList JSON-LD, the same taxonomy in footer, `/products`, sitemap and llms.txt).

We're adding a lot of Standard products in the next builds (MAJESTIC-PAGES-1 and wave 2: greeting and announcement cards, standard invitations, dual raised and pearl/cream business cards, roll labels, bumper stickers, brochures, bookmarks, trading cards, restaurant menus, banners). Today's menu has 3 pillars (Cards & Stationery, Wedding & Events, Packaging & Retail) and no home for marketing print, labels or signs.

## 1. One taxonomy, one source
Extend `src/data/productNav.ts` (it already drives the mega menu, footer, family hubs and breadcrumbs) into the single nav source. Each item gets:
- `line: "standard" | "custom" | "both"` (drives a small "Quick Ship" chip on items with a fixed-price buy box)
- `hasPage`
- `status: "live" | "soon"`. "soon" items are **not rendered anywhere** (menu, footer, /products, sitemap) until their page exists. A test fails if a rendered item points to a route that doesn't exist.

## 2. Products mega menu: 5 columns + rail
Left to right. The order inside each column = most bought first. Rows marked (soon) are hidden until their page ships.

1. **Business Cards** (lead; header link `/business-cards`)
   - Standard rows, each with the Quick Ship chip:
     - Raised Foil
     - Raised Spot UV
     - Dual Raised (soon)
     - Painted Edge
     - Black Edge (the triplex black-core page)
     - Flat Foil
     - Silk
     - Soft Touch
     - Pearl & Cream (soon)
     - Kraft
   - Then one row: "Custom & specialty →" `/business-cards` (letterpress, cotton, metal, NFC, die cut live on that hub).
2. **Cards & Stationery** (hub `/stationery`)
   - Greeting Cards (soon)
   - Announcement Cards (soon)
   - Notecards
   - Thank-You Cards
   - Holiday Cards
   - Letterhead
   - Envelopes
   - Trading Cards (soon)
3. **Marketing & Signs** (new family, hub `/marketing-print`)
   - Postcards
   - Flyers
   - Brochures (soon)
   - Rack Cards
   - Presentation Folders
   - Bookmarks (soon)
   - Booklets & Catalogs (`/books`)
   - Restaurant Menus (soon)
   - Posters
   - Banners & Displays (soon)
4. **Wedding & Events** (hub `/invitations`)
   - Wedding Invitations
   - Standard Invitations (soon)
   - Save-the-Dates
   - Menus & Programs
   - Place Cards
   - Foil Seals
5. **Packaging & Labels** (hub `/packaging`)
   - Product Boxes
   - Mailer Boxes
   - Shopping Bags
   - Hang Tags
   - Roll Labels (soon)
   - Stickers & Seals
   - Bumper Stickers (soon)
   - Belly Bands
   - Packaging Inserts

**Rail (right):**
- **"Quick Ship. Fixed prices, ships in days →"** `/quick-ship`
- the existing sample-pack tile
- "All products →" `/products`

Keep the column tile images that exist today; the new column reuses the postcards/flyers imagery. The panel must fit at 1280px wide without horizontal scroll. Below 1280px, drop the tiles before you drop any rows. Rows are 1 line: name + right-aligned short descriptor (as today), plus the chip.

## 3. Phone menu (`MobileMenuOverlay`)
Same 5 groups as accordions, in the same order:
- Business Cards open by default.
- A pinned "Quick Ship" row at the top.
- Search-as-you-type over all nav items (client-side filter, no AI).
- Big tap targets (≥44px).
- The current page is highlighted.

## 4. `/quick-ship` hub (new)
One page listing every product with a live fixed-price buy box, grouped by the same 5 groups. Each card shows:
- a photo
- the name
- "from $X" (the lowest live tier)
- the ship-time line (from `BUYING_PATHS.standard.leadTime`)

Data comes from the existing ladders (`pricing.ts`, `pageLadders.ts`, `BUY_NOW_CATALOG` live/preview entries); no hardcoded prices. At the bottom: "Need another paper, size or finish? → Custom quote" (prefilled `/custom-quote`).
- Head: title "Quick Ship Printing: Fixed Prices, Ships in Days | Print Peppermint", an ItemList JSON-LD, and FAQ (turnaround, what's included, what moves an order to Custom).
- Add it to the sitemap, llms.txt and llms-full.

## 5. `/marketing-print` hub (new)
A FamilyHub like `/stationery`, with the Marketing & Signs items. Plus:
- ItemList JSON-LD
- breadcrumb Home › Marketing & Signs
- SEO title "Marketing Print: Postcards, Flyers, Brochures & Banners | Print Peppermint"

Move Postcards & Flyers, Rack Cards, Folders and Books out of the Stationery family into this one, and give their pages matching breadcrumbs (Home › Marketing & Signs › Postcards).

## 6. Duplicates
- `/folders` and `/presentation-folders` are both quote pages. Make `/presentation-folders` canonical and 301 `/folders` to it, using the existing redirect law (`.lovable/memory/tech/routing/redirect-law.md`). Merge any unique copy into the canonical page.
- `/book` (consultation booking) vs `/books` (booklets): keep both URLs. Label the nav item "Booklets & Catalogs" and make sure no nav or footer link points "Booklets" at `/book`.

## 7. Footer, `/products`, breadcrumbs, schema
- The footer product columns and the `/products` index read the same taxonomy (5 groups, hidden "soon" items).
- Product pages' breadcrumbs follow the family they sit under in the menu.
- Each family hub emits ItemList JSON-LD of its live items.
- llms.txt gets a "Products" section in the same 5-group order with one-line descriptions and the "Quick Ship = fixed price, ships in days; Custom = quoted, about 3 weeks after proof approval" sentence.

## 8. Firewall + copy rules
- No vendor names anywhere (nav, chips, JSON-LD, llms).
- Turnaround wording follows `override-2026-10-14-turnaround-3-weeks` (Custom = "about 3 weeks from proof approval"; never "3–4 weeks").
- Chip text is exactly "Quick Ship".

## 9. Tests + build
- nav items ↔ routes test (no rendered item without a route; "soon" items hidden)
- the 5 groups render in order on desktop and phone
- the `/quick-ship` hub lists only products with a live fixed-price ladder
- the `/folders` 301

Run the full `bun run build` and fix until exit 0; update snapshots. Self-check the menu at 1440, 1280 and 390px in light and dark (use `/desk-preview`-style fixtures if you need them) and reply with screenshots + commit.
