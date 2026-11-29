FAMILY-HUB-POLISH-1 (one job): /stationery and /marketing-print hub polish

BUILD only. Do not publish (Austin publishes). Front end + static data only: no migration, no SQL function, no edge function, no cron, nothing in checkout.

Files in play: `src/pages/FamilyHub.tsx`, `src/data/productNav.ts` (PRODUCT_FAMILIES.stationery and ["marketing-print"]), `src/components/shared/DesignServiceCallout.tsx`, `src/lib/layout/balance.ts`.

## What's wrong today (live, checked 31 Oct at 1440 and 390)
- /stationery: Greeting Cards and Announcement Cards tiles are empty grey boxes with no description, so the first row has uneven heights. Notecards, Thank-You Cards and Holiday Cards all show the same "MH" tent card photo. Holiday Cards repeats the Notecards description. The hero has no image (text only, empty right side). The "Looking for personal stationery?" line floats loose between the hero and the grid. 7 tiles leave Envelopes alone on the last row.
- /marketing-print: Postcards, Flyers, Rack Cards and Posters all show the hero's clear-PVC Lisbon postcard (5 copies of one image on the page) and all share one description ("Flat pieces — postcards, flyers…"). "Recent projects · Marketing & Signs" shows the 117 stationery-pillar studies, which are business cards. The design callout says "An invitation suite designed as one / Wedding suite artwork" because the slug mapping falls through to wedding. The Rack Cards short label says "4 × 9 in" but the product (STD-RACK) is 3.5 × 8.5.
- Both: tile and "Explore more" images ship full-size originals: letterhead PNG 3.1 MB, notecards PNG 1.6 MB, envelopes PNG 1.3 MB, booklets PNG 6.1 MB, invitations PNG 2.9 MB, business cards WebP 1.2 MB. About 10 MB of images per page.

## 1. New images (already uploaded by FH-IMG-1, public, 4:5, 1600w + 800w WebP)
Base: `https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/portfolio/family-hubs/<stem>-1600.webp` and `-800.webp`. First check every URL returns 200; if any 404s, stop and report (don't fall back to old images).

Make `src/data/familyHubImages.ts` the single source (same pattern as `quickShipImages.ts`: src, srcSet "800w, 1600w", w 1600, h 2000, alt). Cards render `<img src srcSet sizes width height loading="lazy" decoding="async">`; sizes ≈ "(min-width:1280px) 300px, (min-width:768px) 33vw, (min-width:480px) 50vw, 100vw". The hero uses the 1600 with loading eager + fetchpriority high.

| Where | stem | alt |
|---|---|---|
| /stationery hero (`heroImage`) | peppermint-stationery-hub-hero-terracotta-suite | A terracotta, warm grey and bone-white stationery suite on black slate: letterhead, envelope, debossed note card and folded card, each with an H monogram |
| Greeting Cards tile | peppermint-greeting-cards-folded-poppy | Folded cream 5x7 greeting card with a hand-drawn coral poppy, standing open beside a cream envelope on black slate |
| Announcement Cards tile | peppermint-announcement-cards-cobalt-painted-edge | Thick white 5x7 "We moved." announcement card with cobalt blue painted edges leaning on slate, white envelope behind |
| Thank-You Cards tile | peppermint-thank-you-cards-letterpress-oxblood | Bone-white cotton card letterpress printed "thank you" in oxblood ink, blush pink envelope underneath, on black slate |
| Holiday Cards tile | peppermint-holiday-cards-navy-silver-foil-star | Navy 5x7 holiday card with a silver foil star, navy envelope and a fir sprig on black slate |
| Personal Stationery tile (new, see 2) | peppermint-personal-stationery-blind-deboss-monogram | Three warm white cotton correspondence cards with a blind debossed AL monogram and sage painted edges, dove grey envelope, on black slate |
| Postcards tile | peppermint-postcards-stack-palm-shadow | Stack of thick postcards with a palm-shadow photo front, one card showing the stamp box and address lines on the back, on black slate |
| Flyers tile | peppermint-flyers-silk-swiss-open | Three letter-size silk flyers with a coral circle, black grid and OPEN headline, fanned on black slate |
| Rack Cards tile | peppermint-rack-cards-acrylic-holder | Three 3.5x8.5 rack cards with forest and lake photos in a clear acrylic holder on black slate |
| Posters tile | peppermint-posters-12x18-arches | 12x18 matte poster with overlapping cobalt and orange arches leaning on a charcoal wall, a rolled poster tied with twine beside it |

Keep as is: Notecards, Letterhead, Envelopes, Presentation Folders, Booklets & Catalogs tiles, and the /marketing-print hero (the Lisbon PVC postcard is now used once). Only the hub tiles change: don't swap the detail-page heroes, the mega-menu thumbnails or the homepage family tiles.

## 2. Cards & Stationery grid (8 tiles, in this order)
Greeting Cards, Announcement Cards, Notecards, Thank-You Cards, Holiday Cards, Personal Stationery (new: `/personal-stationery`, live, short "Monogram & name"), Letterhead, Envelopes. Remove the loose "Looking for personal stationery?" line above the grid; the tile replaces it. If Personal Stationery now shows in the mega menu and footer Cards & Stationery column, that's intended. Update the nav tests for the new count.

Tile descriptions (hub only; detail pages keep their own copy). No em dashes. Each should land on 2 lines at 300–330px wide:
- Greeting Cards: Folded 5 × 7 cards with envelopes for thanks, news and brand greetings.
- Announcement Cards: Flat 5 × 7 cards with envelopes for moves, births, launches and big news.
- Notecards: Folded and flat cards with foil monograms, letterpress and painted edges.
- Thank-You Cards: Flat and folded thank-you notes in letterpress, foil or full colour.
- Holiday Cards: Season's greetings for clients and family, with foil, edges and envelopes.
- Personal Stationery: Monogram and name note cards on cotton, debossed, foiled or edge painted.
- Letterhead: Branded letterhead, second sheets and comp slips on premium uncoated stock.
- Envelopes: #10, A7 and square envelopes, lined, coloured or foil stamped to match.

## 3. Marketing & Signs grid (6 tiles)
- Postcards: 4 × 6, 5 × 7 and 5 × 8 postcards for the mail, from matte photo to raised foil.
- Flyers: Flat and folded flyers on silk or uncoated text weight, printed in full colour.
- Rack Cards: Tall 3.5 × 8.5 cards for front desks, lobbies and literature racks. (Also fix the short label to "3.5 × 8.5 in".)
- Presentation Folders: Pocket and presentation folders with inserts, foil or emboss on the cover.
- Booklets & Catalogs: Stitched booklets, catalogs and cloth-bound books in short runs.
- Posters: Small posters up to 12 × 18 on heavy matte or uncoated paper.

## 4. Balanced rows, equal cards (both hubs, and any FamilyHub)
- No orphan rows. Use `balanceClass` from `src/lib/layout/balance.ts` (extend it with a gap option so the hubs keep their 24px gap) or an equivalent. Stationery 8: 4 + 4 at ≥1280, 3 + 3 + 2 centred at 768–1279, 2 per row at 480–767, 1 below. Marketing 6: 3 + 3 at ≥768, 2 per row at 480–767.
- Cards in a row are the same height: the card is a flex column, the description is always present, "View details →" sits at the bottom (mt-auto). Image stays 4:5, object-cover.

## 5. /marketing-print sections
- **Recent projects:** show only studies for marketing pieces (product family or tags for postcards, flyers, rack cards, mailers, presentation folders, booklets/books/catalogs, posters, menus). If fewer than 3 match, don't render the section at all. Show the "All N … projects →" link only when the filtered count is over 6, and it must open a filter that lists that same set. /stationery keeps its current behaviour.
- **Design callout:** make the slug → service map explicit for every HubFamilySlug so nothing falls through to wedding: business-cards → business-card-artwork, stationery → stationery-suite-artwork (unchanged), invitations → wedding-suite-artwork, packaging → packaging-artwork, marketing-print → poster-edition-artwork with heading "Artwork set up for print", body "Postcards, flyers and posters laid out to size, bleed and colour.", CTA "Poster & print artwork". Read /design/poster-edition-artwork first; if it's only about art-print editions, use /design/press-ready-redraw with CTA "Press-ready artwork" instead and say which you chose.
- **PortfolioGallery:** if it has no items for this family, render nothing (no empty heading).

## 6. Section order (both hubs)
Today the "Have a … project in mind?" band sits in the middle of /stationery, with The full suite, the studio gallery and the design callout after it. New order: hero → product grid → recent projects (if any) → The full suite (stationery only) → "from the studio" gallery (if any) → design callout → How it works → Explore more → final CTA band → file-setup links. Nothing removed.

## 7. Image weight
Every hub tile and Explore-more card must load a right-sized WebP, not the original. For Supabase public URLs use the same render/image transform the case-study cards already use (width + quality, with an 800/1600 srcset). For `/__l5e/assets-v1/*.png` assets (notecards, letterhead, envelopes, invitations hero), re-encode to WebP (1600 and 800, q≈82). Use the transform for the 6.1 MB booklets PNG too. Target: no tile image over ~200 KB at 1440 desktop, and under 2.5 MB of images in total for a full scroll of each hub. Report before/after bytes for both pages. Don't touch customer files or any bucket other than marketing paths.

## 8. Guard tests
- No two visible tiles in one family share an image, and no visible tile lacks an image or a description.
- Every HubFamilySlug has an explicit design-callout entry.
- Balanced-row plan for 6, 7 and 8 tiles at each breakpoint has no last row of 1.
- No "—" in the hub tile descriptions.

## Acceptance (check in the preview yourself)
/stationery and /marketing-print at 1440, 1024 and 390, light and dark: every tile has its own image and a 2-line description, rows are balanced with equal card heights, no horizontal scroll at 390, the marketing page shows no business-card case studies and no wedding callout, and image bytes are within budget. Run the full build and fix until it passes. Report the commit, tests and the before/after image bytes.
