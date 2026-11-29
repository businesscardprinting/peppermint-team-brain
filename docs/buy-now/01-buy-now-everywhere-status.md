# Buy Now everywhere: status (5 Oct 2026)

Owner: Cowork "Buy Now everywhere" chat. Austin's ask (5 Oct, 07:45 Berlin): every unfinished product/category page (postcards, flyers, letterhead, the full suite, boxes, packaging & retail) gets a ready-to-buy fixed-price option like business cards and weddings, so it's in Google Shopping, with an escape valve to a custom quote on every page. Also: should coral be the primary CTA? Later (parked): AI-ish images, under-styled sections, spacing/cadence after the TYPE-1 font change.

## What ran
1. **Audit** (agent): 35 routes + mega menu, live site, read-only. Key findings:
   - `buy_now_v1_live` = true since 5 Oct 03:57 UTC, but read client-side, so server HTML always says "Request a quote" (Merchant crawlers see no price).
   - Checkout guard never checks the flag (`allowPreview` defaults true): every `preview` SKU is buyable.
   - `/wedding-invitations` has no buy box but 3 feed items land there (price-mismatch risk).
   - `/letterhead` 301s to `/` at the Cloudflare edge (page code exists).
   - Real postcard/flyer pages live under `/postcards-flyers/*` (not in sitemap, quote-only); `/postcards`, `/boxes/mailer-boxes`, `/packaging/brand-kit`, `/wedding-invitations/swatch-box` 404.
   - WED-THANKS, PKG-SEAL-FOIL, PKG-TAG-ATELIER missing from feed (dropped for no image).
   - Template bugs: configurator above H1; no H1 on /coasters, /rsvp, /details; two FAQ blocks; "Ways to make a envelope".
   - `STD-PC57` googleCategory 5961 = Motorcycle Neck Braces (→ 3871 Post Cards).
   - Coral (#FF4D5E, `--brand-coral`) means "buy" on BC pages and "Studio/quote" on Buy Now pages; coral small text fails AA on light bg.
2. **Pricing research** (2 agents, live comps captured 5 Oct): stationery & marketing (23 SKUs) and packaging & retail (31 SKUs). Full files: Drive "Peppermint Project Archive" (see below) and session scratchpad.

## Decisions taken (Claude, acting; Austin can overrule — all prices are data in `catalog.ts`)
- **CTA rule:** coral = the one money action per viewport. Pages that sell: "Add to cart" coral; Studio/quote secondary. Quote-only pages: the quote CTA coral. Near-black label on coral (6.1:1); new `--brand-coral-ink` for small coral text.
- **New status `staged`:** public sees a "From $X" card that opens a prefilled quote; admins see the full buy box; never in the feed. Used for everything whose cost isn't confirmed yet.
- **Sell now (preview, in feed):** STD-LH-PREM letterhead (100 $119 … 1000 $359), STD-ENV-10 (#10 250 $199), STD-PC-46-SILK / STD-PC-57-SILK postcards, STD-HOL-57 business holiday cards (urgent Q4: 100 $149 / 250 $249 / 500 $369), PKG-TUCK-FOIL-S/M/L foil product boxes (M: 100 $675 … 1000 $1,915), PKG-STICKER-FOIL-3 foil stickers, PKG-SEAL-FOIL (1k $385→$345, +2.5k $645), inserts raised (100 $259 / 250 $445 / 500 $695 / 1k $1,145), tag Signature 1k $849, bands +1k $1,095.
- **Staged ("from" + quote):** cotton letterpress/foil letterhead, envelopes, notes, suites (STD-SUITE 250 $549; SIG-SUITE-FULL 250 $1,795), foil postcards, flyers (site-only, never Shopping), raised-foil + cotton holiday cards, folders, rack cards, foil roll labels, foil mailer boxes S–XL (from $825/100), magnetic boxes (from $9.75/box at 500), shopping bags (from $555/100), both kits (unboxing $1,195 with tape removed; shipping kit $1,195).
- **Not adding:** 14pt 4x6 postcards, door hangers, plain vinyl stickers/roll labels, printed tissue, printed tape, plain printed mailers, custom pouches.

## Lovable sends (5 Oct, BUILD, no publish)
| Time UTC | Job | Message id |
|---|---|---|
| 07:58 | BN-2 foundation (SSR gate, `staged`, guard, template, CTA rule, wedding #order + swatch-box page, feed fixes, currency picker polish) | `umsg_01m45h3gwnfv0t36vmmcbdv22a` |
| 07:59 | BN-3 stationery & marketing | `umsg_01m45h52akfk4bkxa7td3wxtb7` |
| 08:00 | BN-4 packaging & retail | `umsg_01m45h7hq1ft59drtdhy2xb16h` |
| 09:23 | BN-2b finish (from-card component, template order/H1/FAQ/grammar, escape valve, CTA rule + tokens, wedding #order + swatch-box page, feed image fallback + owner links, currency picker) | `umsg_01m45ny6n2em99ex0sy74sqn56` |
Prompts: `claude/buy-now/lovable-prompt-BN-2-foundation.md`, `-BN-2b-finish.md`, `-BN-3-stationery.md`, `-BN-4-packaging.md`.

### Check-in 09:20 UTC
- **BN-2 done in part** (`fc8bd8c`, 1 credit): `staged` status, server-read switch (root loader), checkout guard with SaleContext (20 tests), cart toast "This item now needs a quick quote" + prefilled quote link, googleCategory fixes. **Live on save:** the checkout guard (edge function). No SKU is staged yet, so no customer impact. Not done: Parts 3–7 → sent as **BN-2b** (order-independent; consolidates with whatever BN-3/BN-4 build).
- **Queue is on `user_hold`** (paused in the editor, presumably a release window). BN-3 sits at position 5, BN-4 and BN-2b after it. Nothing to do until Austin resumes. Best order when resuming: BN-2b before BN-3 (drag it up in the editor), but it works either way.

## Open / needs
1. **Austin:** review the preview after BN-4 (`?bn=1` shows staged buy boxes), then publish in a release window. The Studio POLISH-1c hold on the board still applies to publishing.
2. **At publish:** delete the Cloudflare `/letterhead` → `/` redirect (already on Austin's list) so the new letterhead page is reachable; fetch the feed in Merchant Center.
3. **Costs to confirm before flipping staged → preview:**
   - Hank RFQ (one message): 1-colour foil and letterpress on 32pt cotton, 100/250/500: A2 + envelopes, 4x6, 5x7 + A7 env, 8.5x11 on 110/134lb cotton, cotton #10 with return address; freight separately. Also settles whether **WED-THANKS (~1.7x landed), WED-STD and PKG-INSERT-FOIL are underpriced**.
   - 4over logged-in spot check (or API keys) for STD letterhead/envelopes/postcards/holiday/raised-foil holiday.
   - Domestic corrugated + foil finisher for mailers (nearshore packaging RFQ); rigid boxes after factory/nearshore replies; bag blanks + imprint.
   - Duty assumption (25% on overseas boxes/labels) unverified.
   - **Foil product boxes S/M/L** (2x2x5, 3x3x4, 4x2.5x7, 18pt SBS, full colour + 1 foil, 100/250/500/1000): supplier quote needed before PKG-TUCK-FOIL-* goes from staged to preview (add it to the Hank RFQ).
4. **Image pass** after BN-4: every new page reuses existing images; Lovable lists gaps. Austin also flagged AI-ish images sitewide.
5. **Spacing/cadence sweep** after TYPE-1 (parked, IDEAS-INBOX).

## Round 2 (5 Oct, afternoon): real 4over costs, the Majestic-based Standard line, balance polish
**Austin's direction:** Standard line = 4over Majestic (silk, suede, pearl, kraft + white ink, natural, black core, painted edge, raised foil, raised spot UV, foil) + 16pt smooth matte / high-gloss UV; no commodity flyers ("we're not Kinkos"); Signature = exotic papers, Colorplan, duplex, 40 foils, emboss/deboss, die cut, edge paint, matched suites. Policy: `claude/policies/premium-first-impression.md` §5 (layout balance) and §6 (line structure).

**4over (Austin logged in to the Claude built-in browser; read-only):**
- Catalog map: 73 Majestic + 20 standard products, 22,071 option combinations (public GraphQL `route(url:)`); prices via `GET /rest/default/V1/product/prices/{variantId}` with the login cookie (returns the full qty ladder).
- Priced 1,918 combinations (16,783 qty rows + gaps). Turnaround options 1/2/4 days at no surcharge up to 500 pcs; dropship address book exists in the order wizard; no shipping quote until "Proceed to Shipping".
- **Price book (internal artifact, holds every raw file):** https://claude.ai/artifact/UEku8mBW4QvnYJqzUeAnaM — data files under `raw/` (trade-prices.csv, src-map.csv = SKU option → 4over variant id for order automation, standard-catalog.csv/md, bc-audit.md, catalog-rows.ts, trade-catalog-map.md, price-scrape.js).
- Method: landed = trade + ($9 + $1.75/kg) + $3; price = 2.5× (elevated) / 3.0× (matte/gloss, letterhead, envelopes, rack), floor 2.0×, x9 rounding, monotonic ladders, first tier dropped when ≥90% of next.
- **Finding:** BN-3's estimated stationery prices sold at or below cost (silk postcards 0.97×, holiday 0.80×). Austin asked to delete BN-3 from the queue; **BN-3v2** replaces it either way.

**Sends:**
| Time UTC | Job | Message id |
|---|---|---|
| ~11:05 | BN-3v2: Standard line on real costs (38 SKUs via attached rows file + `variantLadders`/`feedVariants` schema), Signature from cards, pages, BC copy facts (hot foil 7 days/7 colours, soft-touch 19pt) | `umsg_01m45vph52f1ntr6f5xqd5h76n` |
| ~11:06 | BN-6: balance + image-slot polish (Why Peppermint, centred FAQ, columns = items, line parity, no empty image slots, case-study tiles, rhythm tokens, /flyers & /rack-cards 301 stubs, Playwright balance test, AGENTS.md rules) | `umsg_01m45vrqdbemy9cpmy9856nw5b` |

### Check-in 11:25 UTC (#2)
- **Queue is running again** (`queue_paused: false`; TRADE-1b and FOCUS-1 finished ahead of us at 11:08–11:27). **None of the Buy Now jobs have run yet.** Positions: **BN-3 #1 (not deleted)**, BN-4 #2, BN-2b #8, BN-3v2 #12, BN-6 #13.
- **Risk:** `buy_now_v1_live` = true in production (checked `site_settings`, 5 Oct). If BN-3 runs and anything gets published before BN-3v2 lands, BN-3's below-cost prices go live and into the feed (silk postcards 250 $129, holiday 100 $149). The Lovable connector can't remove queued messages. **Asked Austin in chat (11:30 UTC = 13:30 Berlin):** delete BN-3 from the queue (pick); otherwise don't publish until Cowork confirms BN-3v2 has finished.
- BN-3 running before BN-2b is fine for correctness: BN-2b consolidates the from-card, and BN-3v2 overwrites BN-3's rows and pages.
- Next check: 12:30 UTC (14:30 Berlin), via a scheduled reminder in this chat. BN-3 and BN-4 should have run by then.

### Check-in 12:31 UTC (#3)
- **BN-3 and BN-4 ran and both stopped without changing anything**: no commit, ~4.8 credits in total. Each correctly refused because BN-2 was unfinished, so **the below-cost risk from BN-3 is gone**. BN-3 is retired; BN-3v2 replaces it.
- **BN-4 resent as BN-4r** (`umsg_01m4612t77fxbvsbgd1nx04yte`, 12:35 UTC). It is told not to stop on prerequisites.
  - **Change: foil product boxes (PKG-TUCK-FOIL-S/M/L) are `staged`, not `preview`.** Their costs are estimates (2.4× at 100, falling to 1.9× at 1,000), and estimates were badly off on stationery today. The page is built in full, the ladders and feedTiers are kept, and switching to preview is one word once the supplier confirms the three sizes. Everything else is as in BN-4.
  - Also: the BN-6 image fallback (no grey boxes), and a Part 0 check that no public page references the unpublished Manahel Odai case study.
- **Queue (12:37 UTC):** BN-2b running → BN-3v2 #4 → BN-6 #5 → BN-4r #6.
- **Seen in passing (owned by other chats, not this one):**
  - CS-TAKEDOWN-1 permanently deleted the 33 Manahel Odai case-study images before the "unpublish, don't delete" revision arrived. The study is now a draft and returns a 404; it can only be republished from Austin's own copies.
  - BN-6 Part 1.6 (repair that study's hero image) is obsolete; BN-4r Part 0 cleans up after it.
  - VAT-1b: German VAT isn't charged until Stripe tax rates exist (i18n chat / Austin).
- Next check: ~14:35 UTC (16:35 Berlin).

### Check-in 14:35 UTC (#4): three of the four builds are done
- **BN-2b done** (`c7515dc`, 14.1 credits).
  - From cards for staged SKUs ("Get this priced" opens a prefilled quote).
  - New template order with one H1; merged FAQ; grammar fixes.
  - Escape-valve line under every Add to Cart; a shared coral `cta` button with a near-black label.
  - `/wedding-invitations#order`; the `/wedding-invitations/swatch-box` page.
  - Feed photo fallback (WED-THANKS, PKG-TAG-ATELIER and PKG-SEAL-FOIL borrow their landing page's photo).
  - Currency picker restyled.
  - Server HTML now carries the price and Add to Cart on /hang-tags ($395), /save-the-dates and raised-foil soft-touch ($105). 26 Buy Now tests pass.
  - **Issue:** the `#order` section shows a save-the-date photo for the 5x7 invitation.
- **BN-3v2 done** (`8e4fc5a`, 19 credits).
  - **Verified by Cowork:** all 38 STD ladders and statuses in `catalog.ts` match `catalog-rows.ts` exactly (33 preview, 5 proposed), plus the 8 SIG rows. The sanity prices are pinned in `buy-now-bn3v2.test.ts`.
  - Pages: postcards, rack cards, note cards, envelopes, letterhead, business holiday cards and hang tags got stock pickers. Flyers and presentation folders are quote-led. `/stationery#suite` added.
  - Feed: 110 items (48 new STD). Hot foil is now 7 colours; soft-touch now says 19pt.
  - Left open: foil turnaround wording mismatch (7 days vs 3–4); sitemap not re-checked; no screenshots; a "conceptual" image on /presentation-folders; feed photos borrowed for black core, raised foil, raised spot gloss, painted edge and foil postcards.
- **BN-6 partly done** (`2277372`, 12.8 credits).
  - No grey image boxes (fallback chain); case-study tiles load in SSR.
  - Shared centred `WhyPeppermint` with the three new lines; one centred FAQ (+ turns to ×).
  - Columns = items in rows; homepage steps balanced; section rhythm 64/80/96.
  - /flyers and /rack-cards 301 to their pages; /luxury-business-cards out of the sitemap; layout rules in `AGENTS.md`.
  - Image map: 16 house photos.
  - Balance check: 22 of 40 page views pass. Still flagged: title parity (wedding, suites, hang tags, packaging, stationery, soft-touch, thick, plastic); ragged last rows (home 390, BC pages, holiday); one orphan; gallery titles, showcase columns, classic rail, cotton/black facts, radius sweep, postcard spacing.
- **BN-4r is running** (started 14:34).
- **Sent BN-7** (`umsg_01m4682sg0erq89qjvpy3yk3kh`, ~14:45, after BN-4r): the pre-publish finish.
  - Real invitation photo in `#order`; thank-you preset photos; folder image.
  - **Feed image honesty:** stand-in photos leave the feed; the items stay buyable on the site.
  - Foil turnaround driven from `handling`; sitemap confirmation; the missing screenshots; all of BN-6's leftovers plus a re-run of the balance spec.
- Preview HTML can't be curled from here (preview returns 401) and the built-in browser was offline, so the visual check is Austin's on the preview, after BN-7.
- Next check: ~16:45 UTC.

### Check-in 16:46 UTC (#5): all built; preview handed to Austin
- **BN-4r done** (`f6aafb4`, 16.1 credits).
  - New pages: /boxes/product-boxes, /boxes/mailer-boxes and /shopping-bags, all in the menu and sitemap.
  - Page updates: the /boxes owner-page row, magnetic/rigid "from" cards, /packaging fixed-price row and Kits section, /stickers/foil-stickers (3 in as the main product), /labels/foil-labels "from $245".
  - **Cowork checked every PKG-* row in catalog.ts at `3bcd786`:** zero mismatches.
    - Preview: tags (Signature, Atelier), insert, seal, 3 in sticker, band.
    - Staged: product boxes S/M/L, mailers S–XL, magnetic, bags, kits, roll labels.
  - Part 0: no public references to the Manahel Odai case study.
  - Image gaps: no photos for bags, mailers, product boxes or kits. The 3 in sticker borrows the seal photo.
  - AGENTS.md was trimmed, with the product rules moved to a separate rules file.
- **BN-7 done** (`a9c98b1`, 8.7 credits).
  - `#order` now shows a real 5x7 invitation (copper foil on black cotton). Thank-you presets dropped their shared photo. Folder pages use real photos.
  - **Feed image honesty:** 45 of 113 items emit (BC 9 · wedding 24 · packaging 12 · **Standard 0**); 23 stand-ins skipped.
  - Foil turnaround: 7 days everywhere. Sitemap confirmed. BN-3v2 screenshots taken.
  - Balance: gallery titles, showcase columns, classic rail, postcard spacing, an orphan and radius fixed. Still failing the checker (mostly text-plus-photo rows): home, wedding, soft-touch, BC desktop pages, suites, hang tags, stationery.
- **Found by Cowork:** the live feed (59 items) carries WED-RSVP ×3 and WED-DETAILS ×3, which BN-7 would drop. **BN-7b sent** (`umsg_01m46fj52he94vn0q68et0cby8`): it grandfathers those two, fixes the foil-sticker intro price ($195 → registry 3 in), sets the wedding guarantee line to "If you're not happy, we reprint.", and re-checks /packaging balance.
- **Austin messaged (~16:55 UTC):**
  - The preview is ready, with the pages to review.
  - Publish checklist: Lovable publish; remove the Bulk Redirect `pp_legacy_redirects` entries `/letterhead` and `/letterhead/` (rollback: re-add as a 301 to `/`); Merchant Center fetch.
  - **Decision asked:** Standard-line product photos. Pick: one run of each of the 16 feed SKUs (≈$1,700 landed) shot in-house. Cheaper: sample kit + mockups. Default: Standard stays site-only, out of Shopping.
  - Three price-book calls still open.
- **Still open after publish:** an image pass for packaging (bags, mailers, product boxes, kits, sticker) and the Standard stocks; the remaining balance failures as a polish job (BN-8) once Austin has looked; a supplier quote for product boxes; weekly 4over re-scrape.

### Final check 17:50 UTC (#6): end of day
- **BN-7b done** (`108379d`, 3.4 credits).
  - Feed: **51 items** (BC 9 · wedding 30 · packaging 12 · Standard 0), counted from code. WED-RSVP and WED-DETAILS are grandfathered (`FEED_IMAGE_GRANDFATHERED` in `feedXml.ts`, with a test).
  - Foil-sticker intro now reads the registry 3 in price ($225 for 250).
  - `QUALITY_PROMISE_SHORT` = "If you're not happy, we reprint." (shared constant, with a test).
  - /packaging balance passes at 390 and fails one title-parity row at 1440 (left for BN-8).
- **Not published yet.** Live checks: /boxes/product-boxes 404, /shopping-bags 404, /flyers 404, the live feed still has 59 items, and /letterhead still 301s to `/` (Bulk Redirect not removed yet).
- Other chats have committed on top since (latest `49758e7`). Publishing will ship their work too; Austin publishes in his release window as usual.
- **Waiting on Austin:** review and publish; the Bulk Redirect removal; the Merchant Center fetch; the Standard-photo decision; the three price-book calls.
- **Next (Cowork, after publish):**
  - Verify the live pages and feed (expect about 51 items and no 404s on the new routes).
  - Check Merchant Center disapprovals the next day.
  - BN-8 polish for the remaining balance failures (home, wedding, soft-touch, BC desktop pages, suites, hang tags, stationery, packaging desktop).
  - Image pass (packaging photos, Standard stocks per Austin's decision).
  - A supplier quote for product boxes; weekly 4over re-scrape.
- Credits today on Buy Now jobs: ≈ 1 (BN-2) + 4.8 (BN-3/BN-4 stops) + 14.1 + 19 + 12.8 + 16.1 + 8.7 + 3.4 ≈ **80 credits**.

### 6 Oct: published, chat closed
- **Live** (checked 6 Oct): /boxes/product-boxes, /shopping-bags and /postcards-flyers/postcards return 200; /flyers 301s to /postcards-flyers/flyers.
- Live feed: 71 items (BC 28 · WED 30 incl. RSVP/details · PKG 12 · sample kit 1 · STD 0 pending photos).
- **Still open (Austin):**
  - /letterhead still 301s to `/`: delete `/letterhead` and `/letterhead/` from Bulk Redirect list `pp_legacy_redirects`. Rollback: re-add as a 301 to `/`.
  - Merchant Center fetch; the Standard-photo decision; three price-book calls.
- **Picked up by future chats from this doc:** Merchant Center disapprovals, BN-8 balance polish, the image pass, a supplier quote for product boxes, the weekly 4over re-scrape (scraper in the price-book artifact `raw/price-scrape.js.txt`).

### 18 Oct: /letterhead redirect, corrected diagnosis
- **Not** the Bulk Redirect list. `pp_legacy_redirects` (2,935 items), `pp_lang_exact` and `pp_lang_fallback` were checked in full: no `/letterhead` → `/` entry. Zone redirect rules, page rules and Workers routes are clean too.
- **The culprit is almost certainly the zone Snippet `bulk_redirects_mapping_template`** (created 12 Mar 2026, rule `4c8cfa77…`, expression `true`, so it runs on every request). Evidence: the 301 comes from the edge with no origin headers, and `/LETTERHEAD` returns 200 (a case-sensitive exact map).
- Composio's Cloudflare proxy can't read Snippet code (the multipart response is dropped). Don't disable the whole Snippet blind: it may carry other live legacy redirects.
- **Fix:** Cloudflare → printpeppermint.com → Rules → Snippets → `bulk_redirects_mapping_template` → delete the `/letterhead` line → Save. Rollback: re-add the line. Alternatively, connect the Composio `cloudflare_mcp` toolkit and Cowork edits it (code backed up first).

**Decisions waiting on Austin (in the price book):** (1) live BC tiers under 2.0× landed (high-volume matte/silk/soft-touch/spot UV, raised foil 100, kraft 1k, 14pt uncoated) — floor fix or target; (2) silk/suede/pearl/raised Standard items sit above MOO — kept on site only as the zag; (3) dropped from Buy Now: sell sheets, folded greeting cards, folders, pearl & raised-spot tags.

**Next:**
1. Review BN-2b → BN-3v2 → BN-4 → BN-6 reports; verify preview; then Austin publishes; remove the Cloudflare `/letterhead` redirect at publish.
2. **4over order submission test:** on the next simple 4over order, Claude builds the cart in the built-in browser (option IDs from src-map) and stops before Place Order for Austin/Francis; artwork upload needs the Chrome extension (built-in browser has no file-upload tool). Then API keys via Ted Archer for a proper connector.
3. Image pass (AI-ish images + per-SKU photos for every feed item).
4. Weekly re-scrape of 4over prices (the scraper is ready) to keep ladders honest.
