# Override 2026-11-03 · Thin cost data = check the real market before pricing. Never below 2.5× real landed.

Austin, 3 Nov 2026 (Cowork chat), on PP-2026-0922 Aretha @ Law Offices of Aretha Somerville (10 notebooks + 10 notepads):
> "The pricing that it put together … for the Aretha Law Office notepad and notebook were way too cheap, so we need to use this as an example. This is what we are paying from Printing Center USA, so we should have charged at least 2.5 times this number."
> "I know that we have mostly data centered around business cards, so I know it was estimating. In cases like this, I'm happy to have the agents send some fire call agents out to the net to check a few competitors, check a few other trade printers, and try to get some more real-world, realistic pricing before we basically sell this thing at a loss."

Applies to: Quote Autopilot, Quote Closer A/B, Staff Quote Desk, Bob (staff assistant), live chat quotes, every Cowork chat that prices. Internal only (firewall: vendor names, costs and margins never reach a customer).

## The case (keep as the worked example)
| | Autopilot estimate (27 Oct, QR-2026-1636) | Real (3 Nov) |
|---|---|---|
| Notebooks ×10 (5.5×8.5 wire-o, soft-touch, 50 pp) | $116 landed, "derived = set − notepads" | $185.94 vendor |
| Notepads ×10 (5.5×8.5, 50 sheets, printed both sides) | ~$47 landed | $223.25 vendor |
| Set | **$163 landed** → sold **$445** (2.7× of the guess) | **$409.19** vendor → $445 is **1.09×**, $35.81 gross before the $30 fixed (≈ $6 after it) |
| Should have been | | ≥ 2.5 × ($409 + $30) = **$1,098**, i.e. about $1,100–1,200 |

What went wrong, in order:
1. The cost basis was a guess built from business-card data. The POSTURE line itself said "Comps: none like-for-like" and the notebook cost was derived by subtraction, not priced.
2. Nobody checked what a US trade printer or a retail site charges for the same build at the same quantity before quoting. A 10-minute check would have shown ~$400.
3. Small runs of non-card products carry fixed setup (wire-o binding, padding, two-sided cover print). Scaling card costs by area or quantity misses it.
4. "Floor 2.5× OK" was checked against the guessed landed, so the floor protected nothing.

## The rule
**A. When it applies (any one is enough):**
- The product isn't a business card (notebooks, notepads, booklets, calendars, folders, envelopes, letterhead, menus, signage, labels/stickers outside the site ladders, packaging, apparel, promo items, anything new), **or**
- the cost book has fewer than 3 real rows for that product family at a similar quantity (`cost_observations`, same `product_family` / `spec.subfamily`, ±50% qty), **or**
- the POSTURE line would say "none like-for-like", "derived", "est.", "benchmark" or confidence LOW.

Public site ladders and Quick Ship prices are exempt (they are already priced from live vendor costs).

**B. Price check before any price goes out (first quote, requote, Closer price move):**
1. Spin up a cheap research helper (Sonnet- or Haiku-class subagent, Firecrawl search/scrape or WebSearch; never Opus for this). Give it the exact spec and quantities.
2. It returns **at least 3 real prices for the same build and quantity**, each with source URL and date:
   - 2+ US trade or self-serve printers with public configurators or price tables (e.g. PrintingCenterUSA, Printivity, Smartpress, Mixam, UPrinting, SinaLite, 4over live API where the product exists);
   - 1–2 premium retail comps the customer could buy from (e.g. Jukebox, Moo, Vistaprint for the floor; luxury stationers for high-end builds).
   - Read public prices only: no accounts, no sign-ups, no carts, no checkout, no quote forms in our name.
3. **Landed = the higher of** (our own estimate) and (the median trade price found) + freight + $30. Never the cheapest price found.
4. **Price = landed × the customer band** (casebook rule 14). **Hard floor 2.5× real landed.** The 2.2× closing floor only applies to a later closing move on a landed cost that came from a real vendor price or this check, never to a guess.
5. **Sanity check:** our recommended price is not below the cheapest comparable retail self-serve price for the same build and quantity. We are the premium option.
6. In parallel, `vendor.request_quote` (or Gmail RFQ) to the likely vendor, as today. When the vendor answers, re-check the price before the customer pays.
7. Write the result into internal notes next to POSTURE:
   `PRICE CHECK: trade $A (<site>), $B (<site>), $C (<site>) · retail $D (<site>) · landed used $L (basis: trade median|vendor|own est.) · floor 2.5× = $F · rec $P`
   **No PRICE CHECK line on an A-case quote, no send.** If the helper can't find comparables in its budget, quote at the top of the band on the higher estimate, mark confidence LOW, and RFQ the vendor the same run.

**C. Already sold too low:** if a vendor cost lands and the paid price is under 2.5× real landed, don't reprice a paid order. Write the reorder price on the order's 00-status / spec of record (and tell the customer up front that the reorder will cost more, per Austin's 3 Nov speed-over-margin rule), and add the real cost to the cost book.

**D. Cost book:** every real non-card vendor cost goes into `cost_observations` (`product_family='noncard'`, `spec.subfamily` = notebook / notepad / …) the same day, so the next quote is priced from data, not a guess.

## Budget (Austin's AI-cost rule)
- One helper per A-case quote, Sonnet-class, about 5–10 searches/pages: roughly **$0.10–0.30 per quote** plus 2–6 Firecrawl credits.
- Expected 3–6 such quotes a day → about **$1/day, ~$20–30/month**. No new scheduled task; it runs inside existing quote runs.
- One avoided loss like 0922 (~$650 of margin) pays for about two years of checks.
- Later (rule 10): once enough rows exist, the check becomes server-side (cost-book lookup + stored price tables) and the helper only runs for truly new products.

## Cost rows to load (DB write was refused in the 3 Nov chat; the weekly calibration run or the next permitted chat inserts them)
```sql
insert into cost_observations (observed_at, source, vendor_company_id, order_id, product_family, spec, quantity, production_cents, inbound_freight_cents)
values
(now(), 'vendor_order_cost', null, '73e20483-e081-4da8-9c67-5745bf923df0', 'noncard',
 jsonb_build_object('subfamily','notebook','order_number','PP-2026-0922','vendor','printingcenterusa','text','wire-o notebook 5.5x8.5, 14pt matte cover + soft-touch, cover 4/4, 50 inside pages 70# uncoated printed 4/4 (cream tint), black wire-o left, blind ship US direct','two_sides',true,'fixed_cost_note','add $30 fixed for landed; vendor price incl. ship to customer'),
 10, 18594, 0),
(now(), 'vendor_order_cost', null, '73e20483-e081-4da8-9c67-5745bf923df0', 'noncard',
 jsonb_build_object('subfamily','notepad','order_number','PP-2026-0922','vendor','printingcenterusa','text','notepad 5.5x8.5, 50 sheets 70# uncoated, printed front + back, glued top, chipboard back, blind ship US direct','two_sides',true,'fixed_cost_note','add $30 fixed for landed; vendor price incl. ship to customer'),
 10, 22325, 0);
```
Plus one `curation_knowledge` row (`confidence='austin_stated'`, status active, layer pricing, source `override-2026-11-03-thin-data-price-check`) with rule B1–B5 in one paragraph.
