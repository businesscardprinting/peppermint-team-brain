MAJESTIC-PAGES-1 (resend, its own job) · On 22 Oct this message was folded into the VENDOR-DATA-RUN-1 turn and never built ("MAJESTIC remains pending"). Please build it now as a new job, not a follow-up to anything before it. BUILD only, do not publish.

Window: dev work only 06:00–12:00 UTC. If you can't start before 10:30 UTC, don't start: reply "deferred" and stop. If you're mid-build at 11:45 UTC, stop at a clean, building commit and list what's left.

Updates since the original brief:
- **Catalog mirror:** filled (run `08258293…`, 9,200 products, 4,315 optiongroups + baseprices). Use it.
- **The five live Quick Ship pages are already mapped** in `vendor_product_map` (raised foil front/both, raised spot UV front/both, painted edge). Don't touch those rows or their ladders.
- **Stock thickness:** Austin's decision is to keep 20pt in our copy for raised foil, raised spot UV and dual raised. That's his measured finished thickness, so don't block on the vendor's "16PT + Velvet" description. Never show the vendor's caliper text publicly.
- **Ground for ladders:** the cron host still runs the old build, so compute costs + worst-case ground from your own environment, the way the data run did (`productQuote` / `shippingQuote` / `cheapestGround`, max across the 5 reference addresses).

---

MAJESTIC-PAGES-1 · Standard wave 1: the raised / dual / edge / premium-stock line across business cards, greeting and announcement cards, and Standard invitations (Austin, 22 Oct 2026). Front end + Buy Now catalog data, no AI. BUILD only, do not publish. Queued behind VENDOR-DATA-RUN-1. NAV-PRODUCTS-2 (commit 7cc3517f) already has these pages as "soon" nav items; flip each to live when its page exists.

## Page pattern: one URL, one configurator, Standard → Custom live flip
Build it once as a shared `ProductConfigurator` used by every new page in this job:
- **Layout:** the hero and gallery lead with custom work; the configurator opens on the Standard recipe; a visible "Go further" group with thumbnails holds the custom options.
- **When a choice leaves Standard:** the badge goes Quick Ship → Custom, turnaround goes "ships in days" → "about 3 weeks from proof approval", the price updates, and a one-line cause shows with "Back to Quick Ship".
- **Custom pricing:** a live price where the Studio pricing engine covers the combination (`src/lib/studio-next/core/price.ts`), otherwise "Get my exact price" (prefilled quote).
- **Under every button:** the human-check / proof-approval reassurance line.
- **Flag:** put the custom instant-checkout behind `custom_instant_checkout` (default off, Austin's pricing gate). With it off, Custom shows the estimate + "Get my exact price".

## Shipping and production time (every page in this job)
Rules:
- **Ground:** baked into the price; show "Free ground shipping in the continental US".
- **2nd Day / Next Day Air:** checkout upgrades priced from the live vendor shipping quote (reuse the SHIP-UP-1 selector).
- **One calm line under the shipping choice:** "Faster shipping shortens the time in transit. Production time stays the same." Plus the product's production time.
- **Production time option:** a separate "Production time" choice, only where the vendor recipe has a faster turnaround (never the word "rush").
- **Tone:** no urgency copy.

## The conversion rule (every page in this job)
1. **Buy now:** a visitor who needs something quick, standard and fairly inexpensive buys on the page. Fixed price; the Standard state of `ProductConfigurator` reuses the existing `BuyNowConfigurator` / cart flow (don't fork checkout), upload after checkout, Quick Ship chip, ship-time line from `BUYING_PATHS.standard.leadTime`.
2. **Step up to Custom:** the moment they want anything the Standard recipe doesn't offer (another paper, letterpress, hot foil stamping, another size, more colours), the page hands them to Custom with a prefilled `/custom-quote` (product, size, quantity and what they picked carried over). A "Want something different? → Custom" link sits under every option group, and a short "Standard vs Custom" comparison block is near the FAQ.

## Recipes and prices
VENDOR-DATA-RUN-1 (queued just before this job) fills `vendor_catalog_raw` with the vendor catalog, optiongroups and baseprices.
- **Pick each recipe from that mirror:** the vendor product (size, stock, finish), its run sizes, colourspec (4/4 unless the product is 4/0 only), the cheapest standard turnaround, and the option uuids.
- **Write the mapping** as `vendor_product_map` rows (option_map shape from VENDOR-API-FIX-1, incl. `site.product_id/opts`).
- **Compute each ladder** with the price tool logic: productquote for the cost, the max cheapest-ground across the 5 reference addresses for shipping, then the rule.
- **If the mirror is empty when you start**, build the pages and SKUs with `status: "staged"` (public sees the "from" card → prefilled quote), and leave the ladders for a follow-up job.

Reply with a recipe table per page: our name → vendor product name + uuid → sizes → run sizes → cost / ground / landed / our price per tier.

The rule is Austin's (`price_rules.quick_ship`; use `landedCents` / `targetPriceCents` from `src/lib/vendor-data/core.ts`):
- landed = (vendor cost + worst-case US ground) × 1.0825
- price = 2.5 × landed, rounded up in $5 steps under $200 and $10 steps from $200

Never price below it. Sell only these quantities. Every SKU here gets an entry in BOTH Buy Now catalog copies. Use `status: "preview"` only when every tier has a real cost and ground quote (otherwise `staged`); the `buy_now_v1_live` flag is on, so preview = public. Include feed tiers and the `route`.

## Pages
### A. Dual raised business cards: `/business-cards/dual-raised` (new)
- **What it is:** two raised finishes on one card, a raised foil plus raised spot UV (or two raised foils if the recipe allows). Built on the same 20pt soft-touch suede card as the raised foil and raised spot UV pages, with the same page system as `RaisedFoilSoftTouch`.
- **H1:** "Dual Raised Business Cards".
- **Angle:** the most dimensional Standard card we make; you can feel both layers.
- **Cross-links:** raised foil, raised spot UV; Custom = emboss / letterpress.
- Add it to `/business-cards/foil` and `/business-cards/spot-uv` hub grids, and flip its nav item from "soon" to live.

### B. Pearl & cream business cards: `/business-cards/classic/pearl` and `/business-cards/classic/natural` (new)
- **Pearl:** pearlescent shimmer stock. **Natural:** cream/natural uncoated feel.
- Classic page pattern (like `/classic/silk`), Standard ladders.
- The nav item "Pearl & Cream" points to `/business-cards/classic/pearl`, and each page links to the other.
- Make sure `/classic/linen` and `/classic/uncoated` don't compete. Different stocks: say so in one line on each page.

### C. Greeting cards: `/greeting-cards` (new)
- Folded Standard greeting cards with envelopes, on the premium stocks (suede, silk, pearl, natural cream, kraft with white ink), plus raised foil / raised spot UV / dual raised upgrades where the recipe allows. Option groups: size, stock, finish, quantity.
- **Angle:** occasions (thank you, sympathy, congratulations, seasonal, brand greeting cards).
- Link to the existing holiday/notecard/thank-you pages and don't duplicate them. The holiday pages stay the home for "holiday cards"; this page targets "custom greeting cards".

### D. Announcement cards: `/announcement-cards` (new)
- Flat announcement cards with envelopes: painted edge (bigger sizes), black-edge triplex, pearl, natural cream, 5×7 brown kraft with white ink, raised foil / raised spot UV / dual raised.
- **Uses:** birth, moving, business news, graduation, engagement.
- This is the canonical Standard flat-card page. Postcards stay for mail-without-envelope marketing.

### E. Standard invitations: `/invitations/standard` (new)
- The announcement recipes positioned for weddings and parties at a fixed price: "for couples who don't want the ultra-fancy custom route".
- A distinct intent (invitation copy, RSVP/insert notes, suite tips); same SKUs as D, so the canonical stays per page and the FAQ answers differ.
- Add a **Standard tier** block to `/wedding-invitations` and `/save-the-dates`: "Want it fast and fixed-price? Standard invitations from $X →". Custom stays the hero there.
- Save-the-dates gets Standard flat-card SKUs (black edge, painted edge, pearl, raised foil).

### F. Extend existing pages (no new URLs)
- **Postcards:** flip `STD-PC-DUAL` from proposed to preview with a ladder computed from the mirror.
- **Hang tags:** add raised spot UV / dual raised / black edge tag SKUs.
- **Notecards:** add raised foil / raised spot UV variants if the recipe exists.

## SEO / AEO / LLM
For each new page:
- `productHead` with Product/ProductGroup + AggregateOffer from the ladder, BreadcrumbList following NAV-PRODUCTS-2's family, and an FAQ (6–8 real questions: price, turnaround, stock thickness, what moves it to Custom, envelopes, proofs).
- Add to the sitemap, llms.txt / llms-full, the merchant feed (feed tiers), the `/quick-ship` hub, the family hub ItemLists and the nav (flip "soon" → live).
- Titles <60 chars, descriptions <160.
- No vendor names, costs or vendor product codes anywhere public.

## Imagery
Reuse existing product photography (raised foil/UV, painted edge, black core, kraft, pearl postcards/notecards). Where nothing fits, use a neutral placeholder tile and list the gaps in your reply. Don't generate images in this job.

## Tests + build
- each new SKU's ladder equals the table
- each new route renders a buy box for the public (flag on) and a prefilled quote link
- no "soon" nav item points to a missing route
- the Standard-tier block on wedding / save-the-dates links to `/invitations/standard`

Run the full `bun run build` and fix until exit 0. Self-check each new page at 1440 and 390px and reply with screenshots + commit + the image-gap list.
