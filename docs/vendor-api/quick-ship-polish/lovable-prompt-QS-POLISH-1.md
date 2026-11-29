QS-POLISH-1 · Finish the Quick Ship / Standard pages: real images everywhere, no layout collapse, one harmonised page rhythm (Austin, 23 Oct 2026). Front end only: no migration, no AI, no cron. BUILD only, do not publish.

Window: Saturday morning dev window. If you can't start before 10:30 UTC, don't start: reply "deferred" and stop. If you're mid-build at 11:45 UTC, stop at a clean, building commit and list what's left.

## Context
MAJESTIC-PAGES-1 (commit 735f94e42) and BN-3v2 built the bones of the Standard line fast. Austin's review on 23 Oct: "the bones and the structure are there… now fill in all the holes, image-wise, content-wise, optimization-wise and structure-wise, so they're final and polished. Otherwise no one's going to trust it enough to actually place the order." What he saw:
- Heroes and stock-chooser tiles are borrowed business-card photos with the old asterisk, even on letterhead, envelopes, note cards and postcards ("you're showing business cards on a letterhead product"). Many stock tiles are CSS placeholder swatches (gold bars, a coral border box, blank boxes).
- Every "Go further" tile is an empty grey box.
- /announcement-cards: picking **Black edge** drops the photo column and the page jumps from two columns to one (BN-6 fallback "photo column dropped, configurator centred" fires because that SKU has no image).
- Orphan tiles: 3 quantity tiers in a 2-column grid on phones (one alone on the last row); 7 stocks on /notecards leaves one alone; a single Signature card sits alone in a two-column grid on /postcards-flyers/postcards.

We shot a full new image set for this (Nano Banana Pro, one consistent house shoot on black slate, invented brands, no vendor marks). Every file is already in public storage (QS-IMG-1): `https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/portfolio/quick-ship/<stem>-<size>.webp`. The manifest at the end of this message lists every stem, what it is for, its sizes and its alt text.

## What I want

### 1. Wire the new images (one source of truth)
- One new data module (next to `src/lib/buy-now/images.ts`) that holds the manifest below: stem → { src800, src1600 (heroes) or src600, src1200 (tiles), w, h, alt }. Everything else reads from it. No URLs typed anywhere else.
- **Heroes (per SKU):** every STD-* SKU in the manifest gets its own hero via `BUY_NOW_IMAGES`, `kind: "product"` (they are photos of that product, not stand-ins). Remove the old borrowed stand-in entries for those SKUs. Keep every non-STD entry (wedding, packaging, Signature, the five original Quick Ship business-card pages) exactly as is.
- **/invitations/standard** uses its own wedding/party set (the `H-inv-*` rows), keyed by the same announcement SKUs, through the configurator's per-page image override (`copy.tierImages` or equivalent). /announcement-cards keeps the announcement set.
- **Stock chooser tiles:** `stockPhoto()` returns the new macro swatch for all 16 stock keys (`T-*` rows). These are format-neutral, so letterhead, envelopes, note cards, tags and postcards all show the paper, not a business card. The CSS `.stock-swatch-*` classes stay only as the no-network fallback. Update the AGENTS.md line that says classic-stock photos come only from `CLASSIC_IMG` so it's clear that rule is for the classic business-card pages, and the stock chooser reads the swatch set.
- **Go further tiles:** each `GoFurther` constant in `majesticPages.ts` gets its image (`G-*` rows). Same set is reused on every page that shows Go further (step 3).
- **Delivery:** heroes render with `srcSet` (800w, 1600w), `sizes="(min-width: 1024px) 560px, 100vw"`, explicit width/height (no layout shift), the first hero eager with `fetchpriority="high"`, everything else lazy. Tiles use 600w/1200w. Alt text from the manifest. `og:image` and the Product JSON-LD images use the page's first hero (1600).
- **Merchant feed:** with real product photos the STD items now qualify for the feed under the BN-7 rule. Let them in; say in the report how many feed items were added.

### 2. Layout never collapses, never orphans
- **The photo column never disappears.** If a SKU has no image, keep showing the last image (or the page's first hero). The two-column layout must be identical for every stock on every Standard page. Delete the "photo column dropped" branch for pages that have a stock chooser. Add a test that clicks every stock on every Standard page and asserts the layout stays two-column at 1440.
- Swapping stock swaps the hero inside a fixed 4:5 frame (short crossfade is fine), no jump.
- **No orphan tile in any grid on these pages** (stock chooser, quantity tiers, presets, Go further, Signature cards), at 1440, 1024, 768 and 390: choose the column count so the last row is full; if that's impossible, centre a short last row. Never one tile alone under a full row. Specific cases seen: 3 quantity tiers on a phone → one row of 3 (or a stacked list), not 2 + 1; 7 stocks on /notecards; 8 stocks on /hang-tags; 5 Go further tiles on a phone (use 2 columns with the last tile spanning both, or a horizontal snap row, whichever already exists as a pattern).
- A single Signature card spans the full width as a horizontal card (image left, text right) instead of sitting alone in a two-column grid.

### 3. One page rhythm for every Standard page
Bring the BN-3v2 `StandardLinePage` pages (/postcards-flyers/postcards, /postcards-flyers/rack-cards, /notecards, /letterhead, /envelopes) onto the same section order as the `MajesticPage` pages (/business-cards/dual-raised, /business-cards/classic/pearl, /business-cards/classic/natural, /announcement-cards, /invitations/standard, /greeting-cards):
1. Buy box (photo left, configurator right).
2. Go further, with image tiles and the live Custom flip / "Back to Quick Ship" (reuse the ProductConfigurator section; give each Standard-line page a sensible 5-tile set from the shared constants: postcards = hot foil, letterpress, cotton, size/shape, Pantone; note cards = letterpress, hot foil, cotton, edges, size; letterhead and envelopes = letterpress, hot foil, cotton, Pantone, size; rack cards = hot foil, cotton, size, Pantone, edges).
3. Signature — made to order (keep it where it exists; give each card the matching Go further image so it isn't a bare text box).
4. Standard vs Custom.
5. Questions (FAQ).
6. Related / Make it a set.
- **One eyebrow, once.** The hero currently prints "STANDARD — READY TO ORDER" on some pages and "STANDARD · READY TO ORDER" on others, and the configurator repeats it. Use "Standard · ready to order" once, in the hero.
- /business-holiday-cards and /hang-tags are their own custom pages with a Standard section further down: keep their layout and copy as they are; their Standard buy boxes just pick up the new images and the no-collapse / no-orphan rules, and /business-holiday-cards gets the Go further tiles right under its Standard buy box (letterpress, hot foil, cotton, edges, size).
- Keep each page's own copy, FAQ, prices, URLs, heads and schema. Don't rename tiers, badges or the "Quick Ship" / "Custom" labels: the positioning lane owns naming.

### 4. Greeting cards (staged, quote-only) get the same finish
- /greeting-cards shows the `H-gc` hero in the same two-column layout as the other pages (photo left, title + stock cards right), and each stock card shows its stock swatch tile.
- Fix the stale copy: when nothing on the page is buyable, Go further must not say "Ships in 3–4 business days". Say every greeting card is priced on a quick quote and a person replies, usually the same day.
- Note: the live /greeting-cards and /letterhead URLs are currently redirected at the Cloudflare edge (Austin is removing that snippet). Nothing to do in code; just make sure both routes render correctly on preview.

### 5. Hunt the remaining holes
On every page above, at 1440 and 390, light and dark: no empty grey image boxes, no "soon"/TBD/placeholder copy, no stray business-card imagery on non-card products, no duplicated headings, no single orphaned word on the last line of a heading (use `text-wrap: balance` where it's missing), consistent tile radius/borders/spacing between the two templates. Fix what you find within this scope and list it.

## Out of scope (don't touch)
- Prices, ladders, `vendor_product_map`, the price book, checkout, cart, the Buy Now catalog statuses.
- The five original Quick Ship business-card pages (raised foil, raised spot UV, painted edges) and every wedding, packaging and Signature product image.
- Nav, footer, tier naming, the live chat launcher, i18n.
- Any database migration or edge function.

## Report
Commit hash, credits, files touched, tests run. Screenshots at 1440 and 390 of: /business-cards/dual-raised, /announcement-cards (with Black edge selected), /invitations/standard, /greeting-cards, /postcards-flyers/postcards, /notecards, /letterhead, /envelopes, /hang-tags (Standard section). The list of holes fixed in step 5, how many Merchant feed items were added, and a one-line rollback.

Use existing components and patterns. If any of this conflicts with current architecture, tell me before working around it.

## Image manifest
(stem · used for · sizes · alt)
- `peppermint-announcement-cards-black-edge-5x7` · hero for `STD-AN-BLACKEDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Thick white 5x7 opening announcement with black painted edges leaning on slate, white envelope in front"
- `peppermint-announcement-cards-painted-edge-5x7` · hero for `STD-AN-EDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Stack of thick white 5x7 graduation announcements with turquoise painted edges and a white envelope, on black slate"
- `peppermint-announcement-cards-kraft-white-ink-5x7` · hero for `STD-AN-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "Brown kraft 5x7 moving announcement printed in white ink on a kraft envelope, on black slate"
- `peppermint-announcement-cards-natural-5x7` · hero for `STD-AN-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Cream uncoated 5x7 birth announcement with a black-and-white photo of a newborn's feet and a cream envelope, on black slate"
- `peppermint-announcement-cards-pearl-5x7` · hero for `STD-AN-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "Pearl shimmer 5x7 engagement announcement in sage script on its open white envelope, on black slate"
- `peppermint-announcement-cards-soft-touch-5x7` · hero for `STD-AN-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "Matte forest green soft-touch 5x7 business announcement in cream serif with a green envelope, on black slate"
- `peppermint-dual-raised-business-cards-gold-foil-gloss-navy` · hero for `STD-BC-DUAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Navy soft-touch business card with a raised gold foil wordmark and raised clear gloss arcs, a second card leaning on black slate"
- `peppermint-dual-raised-business-cards-two-foils-black` · hero for `STD-BC-DUO` · 800w, 1600w (4:5, 1600×2000) · alt: "Black soft-touch business cards with a raised silver foil name and a raised gold foil rule and mark, on black slate"
- `peppermint-natural-cream-business-cards` · hero for `STD-BC-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Warm cream uncoated business cards printed in terracotta and charcoal beside a graphite pencil on black slate"
- `peppermint-pearl-business-cards-shimmer` · hero for `STD-BC-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "White pearl shimmer business card printed in blush and charcoal, with a blush back card, on black slate"
- `peppermint-a7-a2-return-address-envelopes` · hero for `STD-ENV-A` · 800w, 1600w (4:5, 1600×2000) · alt: "Two natural-cream A7 and A2 envelopes printed with a "The Abernathys" return address, overlapping on black slate"
- `peppermint-no10-envelopes-linen` · hero for `STD-ENV10-LINEN` · 800w, 1600w (4:5, 1600×2000) · alt: "A white linen-finish #10 envelope with a green "Marlowe & Pine" return address lying on matching linen letterhead on black slate"
- `peppermint-no10-business-envelopes-opaque` · hero for `STD-ENV10-OPAQUE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two white #10 business envelopes on black slate, one face up with a navy "HALDEN STUDIO" return address, one showing its open flap"
- `peppermint-folded-greeting-cards-5x7` · /greeting-cards page hero · 800w, 1600w (4:5, 1600×2000) · alt: "Folded black soft-touch 5x7 greeting card standing open with raised gold foil Thank you script and a black envelope, on black slate"
- `peppermint-business-holiday-cards-kraft` · hero for `STD-HOL-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "A brown kraft 5x7 holiday card printed in white ink with snowflakes and "Happy Holidays", with a kraft envelope and a pine sprig on black slate"
- `peppermint-business-holiday-cards-natural` · hero for `STD-HOL-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "A cream 5x7 business holiday card with a green fir branch and "Season's greetings from Fernwood", on a cream envelope on black slate"
- `peppermint-business-holiday-cards-pearl` · hero for `STD-HOL-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "A pearl-shimmer 5x7 holiday card printed "Joy" in silver-grey serif with a small star, on a white envelope on black slate"
- `peppermint-business-holiday-cards-soft-touch` · hero for `STD-HOL-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "A forest-green soft-touch 5x7 holiday card printed "Merry & Bright" in cream serif, beside a green envelope on black slate"
- `peppermint-standard-wedding-invitations-black-edge-5x7` · /invitations/standard hero for `STD-AN-BLACKEDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Thick white 5x7 black-tie wedding invitation with black painted edges leaning on slate, white envelope in front"
- `peppermint-standard-wedding-invitations-painted-edge-5x7` · /invitations/standard hero for `STD-AN-EDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Stack of thick white 5x7 wedding invitations with metallic gold painted edges and a white envelope, on black slate"
- `peppermint-standard-wedding-invitations-kraft-5x7` · /invitations/standard hero for `STD-AN-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "Brown kraft 5x7 wedding invitation printed in white ink with a laurel, on a kraft envelope, on black slate"
- `peppermint-standard-wedding-invitations-natural-5x7` · /invitations/standard hero for `STD-AN-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Cream 5x7 garden wedding invitation with terracotta wildflower drawings, a cream envelope and dried grass, on black slate"
- `peppermint-standard-wedding-invitations-pearl-5x7` · /invitations/standard hero for `STD-AN-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "Pearl shimmer 5x7 wedding invitation in script and serif with an olive sprig on a white envelope, on black slate"
- `peppermint-standard-party-invitations-soft-touch-5x7` · /invitations/standard hero for `STD-AN-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "Black soft-touch 5x7 dinner party invitation in cream type with a black envelope, on black slate"
- `peppermint-letterhead-70lb-linen` · hero for `STD-LH-LINEN` · 800w, 1600w (4:5, 1600×2000) · alt: "A thin linen-finish 8.5x11 letterhead with a green "Marlowe & Pine" header and a curling corner, beside a folded copy on black slate"
- `peppermint-letterhead-70lb-opaque` · hero for `STD-LH-OPAQUE` · 800w, 1600w (4:5, 1600×2000) · alt: "A thin white 8.5x11 letterhead sheet with a navy "HALDEN STUDIO" header and letter text, over a matching #10 envelope on black slate"
- `peppermint-flat-note-cards-black-core` · hero for `STD-NOTE-BLACKCORE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two thick white black-core A2 note cards with a "JN" monogram, the black middle layer showing as a fine line along each cut edge, beside a white envelope on black slate"
- `peppermint-flat-note-cards-painted-edge` · hero for `STD-NOTE-EDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two thick white A2 note cards printed "Merci" with turquoise painted edges, beside a white envelope on black slate"
- `peppermint-flat-note-cards-kraft` · hero for `STD-NOTE-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "A brown kraft A2 flat note card printed in white ink with a wildflower drawing and "thanks a bunch", beside a kraft envelope on black slate"
- `peppermint-flat-note-cards-natural-cream` · hero for `STD-NOTE-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "A cream uncoated A2 note card printed with the name "Margot Ellis", on a cream envelope with a black fountain pen on black slate"
- `peppermint-flat-note-cards-pearl` · hero for `STD-NOTE-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "A white pearl-shimmer A2 flat note card printed "With love" in blush script, on a white envelope on black slate"
- `peppermint-flat-note-cards-silk` · hero for `STD-NOTE-SILK` · 800w, 1600w (4:5, 1600×2000) · alt: "A deep navy silk-laminated A2 flat note card printed "Thank you" in white serif, beside a navy envelope on black slate"
- `peppermint-flat-note-cards-soft-touch` · hero for `STD-NOTE-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "A charcoal soft-touch A2 flat note card with a small cream "AE" monogram, beside a charcoal envelope on black slate"
- `peppermint-postcards-black-core-triplex` · hero for `STD-PC-BLACKCORE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two thick white Gallery Night postcards with a black middle layer showing as a black line on every cut edge, on black slate"
- `peppermint-postcards-16pt-matte` · hero for `STD-PC-CLASSIC` · 800w, 1600w (4:5, 1600×2000) · alt: "Two 4x6 matte postcards on black slate: the front shows a misty coastal cliff photo with no glare, the second shows a printed back with a stamp box and address lines"
- `peppermint-postcards-raised-foil-and-gloss` · hero for `STD-PC-DUAL` · 800w, 1600w (4:5, 1600×2000) · alt: "A black soft-touch 5x7 postcard with NOCTURNE in raised gold foil and a starfield of raised clear gloss dots and stars around it, on black slate"
- `peppermint-postcards-painted-edge-32pt` · hero for `STD-PC-EDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two thick 32pt white 4x6 postcards with coral painted edges, one printed with a coral striped sun, overlapping on black slate"
- `peppermint-postcards-hot-foil` · hero for `STD-PC-FOIL` · 800w, 1600w (4:5, 1600×2000) · alt: "A deep navy silk 5x7 postcard with Merci hot-stamped in flat mirror-bright rose-gold foil script, on black slate"
- `peppermint-postcards-brown-kraft` · hero for `STD-PC-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "Two brown kraft 4x6 postcards printed in white ink and forest green: Saturday Market above a hand-drawn basket of vegetables, fibres and flecks visible"
- `peppermint-postcards-natural-cream` · hero for `STD-PC-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "A warm cream uncoated 5x7 postcard with a line drawing of a coffee cup and Fernwood Café, now roasting, in charcoal and rust, a pencil beside it on slate"
- `peppermint-postcards-pearl-shimmer` · hero for `STD-PC-PEARL` · 800w, 1600w (4:5, 1600×2000) · alt: "Two pearlescent 5x7 postcards reading Spring Collection with pale lilac sweet-pea drawings, one leaning on a slate block, a soft shimmer across the white stock"
- `peppermint-postcards-raised-gold-foil` · hero for `STD-PC-RFOIL` · 800w, 1600w (4:5, 1600×2000) · alt: "A black soft-touch 5x7 postcard with Grand Opening and two thin rules in raised polished gold foil that catches the light, on black slate"
- `peppermint-postcards-raised-spot-gloss` · hero for `STD-PC-RSUV` · 800w, 1600w (4:5, 1600×2000) · alt: "A deep plum soft-touch 5x7 postcard printed with a perfume bottle; raised clear gloss on the bottle alone makes it glassy against the matte card"
- `peppermint-postcards-silk-laminate` · hero for `STD-PC-SILK` · 800w, 1600w (4:5, 1600×2000) · alt: "Two silk-laminated postcards with a white ceramic vase photo on cobalt blue, one flat and one leaning on a slate block, with a soft satin sheen"
- `peppermint-postcards-soft-touch-suede` · hero for `STD-PC-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "A 5x7 soft-touch postcard with a single persimmon photo on a deep black background, dead matte with no glare, on black slate"
- `peppermint-rack-cards-3-5x8-5` · hero for `STD-RACK` · 800w, 1600w (4:5, 1600×2000) · alt: "Two 3.5x8.5 high-gloss rack cards for Salt & Cedar Spa with a stacked-stones photo, one in a clear acrylic holder and one flat on black slate"
- `peppermint-hang-tags-black-edge` · hero for `STD-TAG-BLACKEDGE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two thick white 2x3.5 hang tags with black painted edges and a "Fieldhouse Bindery" wordmark, drilled holes, on black slate"
- `peppermint-hang-tags-raised-foil-and-gloss` · hero for `STD-TAG-DUAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Two navy soft-touch 2x3.5 hang tags with a raised gold foil "Odile" wordmark and raised clear gloss arcs, drilled holes, on black slate"
- `peppermint-hang-tags-hot-foil` · hero for `STD-TAG-FOIL` · 800w, 1600w (4:5, 1600×2000) · alt: "Two black silk 2x3.5 hang tags with "MAISON" hot-stamped in flat gold foil and drilled holes, one leaning on a slate block"
- `peppermint-hang-tags-kraft-white-ink` · hero for `STD-TAG-KRAFT` · 800w, 1600w (4:5, 1600×2000) · alt: "Three brown kraft 2x3.5 hang tags printed in white ink with a bee and "Small Batch", drilled holes, on an oatmeal linen cloth over black slate"
- `peppermint-hang-tags-natural-cream` · hero for `STD-TAG-NATURAL` · 800w, 1600w (4:5, 1600×2000) · alt: "Two cream uncoated 2x3.5 hang tags printed "Hearth Candle Co." in rust ink with drilled holes, beside an amber candle jar on black slate"
- `peppermint-hang-tags-raised-spot-gloss` · hero for `STD-TAG-RSUV` · 800w, 1600w (4:5, 1600×2000) · alt: "Two black soft-touch 2x3.5 hang tags with a glossy raised clear leaf pattern and a small "Verdance" wordmark, drilled holes, on black slate"
- `peppermint-hang-tags-silk` · hero for `STD-TAG-SILK` · 800w, 1600w (4:5, 1600×2000) · alt: "Three deep-teal silk-laminated 2x3.5 hang tags with a white "Kōen Apparel" logo and drilled holes, in a row on black slate"
- `peppermint-hang-tags-soft-touch` · hero for `STD-TAG-SUEDE` · 800w, 1600w (4:5, 1600×2000) · alt: "Two black soft-touch 2x3.5 hang tags with a white "ASHBY & OAK" wordmark and drilled holes, one leaning on a slate block"
- `peppermint-custom-pantone-spot-colours` · Go further tile, id `colours` · 600w, 1200w (3:2, 1200×800) · alt: "White card printed with terracotta, sage green and ink blue spot-colour blocks"
- `peppermint-custom-cotton-papers` · Go further tile, id `cotton` · 600w, 1200w (3:2, 1200×800) · alt: "Four thick cotton cards in grey, white, blush and black fanned on black slate"
- `peppermint-custom-gilded-painted-edges` · Go further tile, id `edges` · 600w, 1200w (3:2, 1200×800) · alt: "Stack of thick white cotton cards with polished gold gilded edges"
- `peppermint-custom-blind-emboss-cotton` · Go further tile, id `emboss` · 600w, 1200w (3:2, 1200×800) · alt: "Thick bone-white cotton card with a large blind-embossed letter M raised from the surface"
- `peppermint-custom-hot-foil-stamping-cotton` · Go further tile, id `hot-foil` · 600w, 1200w (3:2, 1200×800) · alt: "Thick white cotton card hot foil stamped in copper with a leaf crest and the word Atelier"
- `peppermint-custom-letterpress-cotton` · Go further tile, id `letterpress` · 600w, 1200w (3:2, 1200×800) · alt: "Thick white cotton card letterpress printed with the word Bonjour in deep red, pressed into the paper"
- `peppermint-custom-die-cut-shapes` · Go further tile, id `size` · 600w, 1200w (3:2, 1200×800) · alt: "White cotton cards die-cut as an arch, a circle and a scalloped rectangle on black slate"
- `peppermint-custom-wedding-suite-rsvp` · Go further tile, id `suite` · 600w, 1200w (3:2, 1200×800) · alt: "Wedding invitation suite with an invitation, RSVP card, details card and grey envelope on black slate"
- `peppermint-stock-swatch-32pt-black-core-triplex` · stock chooser tile, stock key `blackcore` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a thick 32pt black-core card on black slate, the cut edge showing white, black and white layers"
- `peppermint-stock-swatch-32pt-black-edge` · stock chooser tile, stock key `blackedge` · 600w, 1200w (3:2, 1200×800) · alt: "Three thick white 32pt cards fanned on black slate, each cut edge painted black"
- `peppermint-stock-swatch-16pt-matte-white` · stock chooser tile, stock key `classic` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a bright-white 16pt matte card on black slate, smooth surface with no glare"
- `peppermint-stock-swatch-raised-foil-and-gloss` · stock chooser tile, stock key `dual` · 600w, 1200w (3:2, 1200×800) · alt: "Navy soft-touch card with a raised gold foil circle ringed by raised clear gloss arcs"
- `peppermint-stock-swatch-two-raised-foils` · stock chooser tile, stock key `duo` · 600w, 1200w (3:2, 1200×800) · alt: "Black soft-touch card with two raised foil bands, one gold and one silver"
- `peppermint-stock-swatch-32pt-painted-edge` · stock chooser tile, stock key `edge` · 600w, 1200w (3:2, 1200×800) · alt: "Three thick white 32pt cards fanned on black slate, each cut edge painted coral red"
- `peppermint-stock-swatch-hot-foil-on-silk` · stock chooser tile, stock key `foil` · 600w, 1200w (3:2, 1200×800) · alt: "Deep green silk card with a flat, mirror-bright gold hot foil band"
- `peppermint-stock-swatch-18pt-brown-kraft` · stock chooser tile, stock key `kraft` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a brown kraft card with visible fibres and flecks, the word hello printed in white ink"
- `peppermint-stock-swatch-70lb-linen` · stock chooser tile, stock key `linen` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a thin white linen-finish sheet curling off black slate, woven texture visible"
- `peppermint-stock-swatch-14pt-natural-cream` · stock chooser tile, stock key `natural` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a warm-cream uncoated card on black slate showing its soft natural tooth"
- `peppermint-stock-swatch-70lb-premium-opaque` · stock chooser tile, stock key `opaque` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a thin bright-white text-weight sheet curling gently off black slate"
- `peppermint-stock-swatch-14pt-pearl-shimmer` · stock chooser tile, stock key `pearl` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a white pearlescent card on black slate, a soft pearly shimmer where the light falls"
- `peppermint-stock-swatch-raised-gold-foil` · stock chooser tile, stock key `rfoil` · 600w, 1200w (3:2, 1200×800) · alt: "Black soft-touch card crossed by a band of raised gold foil that stands up from the surface"
- `peppermint-stock-swatch-raised-clear-gloss` · stock chooser tile, stock key `rsuv` · 600w, 1200w (3:2, 1200×800) · alt: "Black soft-touch card with three stripes of raised clear gloss catching the light"
- `peppermint-stock-swatch-16pt-silk-laminate` · stock chooser tile, stock key `silk` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a navy 16pt silk-laminated card on black slate with a soft satin sheen"
- `peppermint-stock-swatch-19pt-soft-touch-suede` · stock chooser tile, stock key `suede` · 600w, 1200w (3:2, 1200×800) · alt: "Corner of a charcoal soft-touch suede card on black slate, deep matte velvet surface"
