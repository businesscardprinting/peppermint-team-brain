PRICE-BOOK-ALL-1 · BUILD (no publish). One job. Austin, 15 Nov 2026: "Download NOW all the 4over prices and have a backup of calling pricing live on a per quote basis when needed. Their prices don't change a lot, so if we download in bulk and have them preloaded we should be cool."

## Why
PP-2026-1096 (500 9x12 pocket folders) was sold at $745 against a real partner cost of $747.75 (print $655.15 + ship $43.68 + tax $48.92). The quote agent found **no price** for folders and guessed. Live data, 15 Nov:
- `vendor_catalog_raw` (vendor_code `vendor_a`): 9,200 products, but `baseprices` only for 4,315 of them (wave 1/2 categories from 22 Oct). 39 folder products, 0 folder baseprices.
- `vendor_price_points`: 335 rows for only **28 products** (the `vendor_product_map` Quick Ship recipes). Last pricing run 8 Nov.
- The weekly crons (1797 full sync Sun 13:30 UTC, 1798 pricing Sun 14:30 UTC) only cover those.

## Verify first (read the code before writing any)
The partner client, sync runner (`vendor_sync_runs`), catalog mirror, `vendor_price_points` / `vendor_price_points_latest`, `quick_ship_price_book`, the address guard and the agent `price` / `vendor_job.quote` actions already exist. **Extend them. Do not build a parallel client, table or cron.**

## 1. Bulk price download (all products)
- Fetch `baseprices` (and the `optiongroups` needed to price the common add-ons) for **every** product in the mirror, not just wave 1/2. Batched, resumable (checkpoint per product in `vendor_sync_runs.detail`), rate-limited to what the partner allows, retries with backoff; one failed product never stops the run.
- Normalise into the existing price tables so every product has: runsize (qty), colorspec, turnaround, base cost, and option add-on costs. Keep raw payloads in `vendor_catalog_raw` as today.
- **Run the full backfill now** (one-off, as soon as the build is done; if it can't run from the build, add an admin button "Run full price download" on the vendor sync screen and an Ops Bus action `vendor_sync.run_full_prices`). Then fold it into the existing weekly Sunday sync. No new cron.
- Ground shipping: keep the existing worst-case ground method for priced recipes. For the rest, store ground for a reference US address per product weight class when the partner returns it; otherwise leave null and let the live call fill it.

## 2. Find a product by plain words (for agents and staff)
- RPC `vendor_a_find(q text, limit int default 10)`: full-text/trigram search over product name, category, size, stock, coating (e.g. "9x12 presentation folder 16pt matte", "door hanger", "roll labels 2 in") → product id, plain name, category, runsizes, colorspecs, turnarounds, cheapest cached cost per runsize, `priced_at`.
- RPC `vendor_a_landed(product_id, qty, colorspec, turnaround, option_ids uuid[], ship_zip text default null)` → `{print_cents, options_cents, ground_cents, tax_cents, fixed_cents: 3000, landed_cents, source: 'cache'|'live', priced_at, confidence}`.
  - **Sales tax is part of landed.** Use the partner's returned tax when a live call gives one; otherwise 8.25% of (print + options + ground) (same factor as the Quick Ship rule's × 1.0825).
  - `fixed_cents` = 3000 (proofing + processing), as in the house landed rule.

## 3. Live price as the backup
- `vendor_a_landed` goes **live** (existing price call) when: no cached price for that combo, cached price older than 30 days, an option not in the cache, or a non-reference ship-to ZIP is given. Write the live answer back to the cache. If the live call fails, return the cached answer with `confidence:'stale'` and the age; if neither exists, return `confidence:'none'` (never invent).
- Expose it to agents as an Ops Bus read action `vendor.price_lookup` (same payload) so quote agents can call it before quoting.

## 4. Wire it into quoting (no AI change needed, data only)
- Quote margin guard (`margin_guard_events` path) and the quote composer read `vendor_a_landed` for any option whose build matches a partner product (via `vendor_product_map` or a `vendor_ref` on the option). Store the result on the option tier: `landed_cost_cents`, `cost_source` ('vendor_a_cache' | 'vendor_a_live' | 'cost_book' | 'vendor_quote' | 'estimate'), `cost_priced_at`.
- Add the 1096 folder: map `9x12 presentation folder, 2 pockets, card slit, 16pt C2S matte lam, 4/0` to the right partner product + options.

## 5. Firewall
Partner name, codes, UUIDs and costs never appear on any public page, feed, URL, image name, customer email or portal. Admin and agents only.

## Report back
Products in mirror · products with prices before/after · price rows written · failures (count + 5 examples) · run time · the result of `vendor_a_find('9x12 presentation folder 16pt matte')` and `vendor_a_landed` for that product at 500 qty, 4/0, standard turnaround, ZIP 46805 (compare with the real $747.75 incl. tax) · migration name (if it lands outside 06:00–12:00 UTC, park it in `.lovable/pending/` and say so) · tests.

Cost: server-side code calling the partner API, **$0 AI tokens**, no new cron (weekly Sunday run already exists). Lovable credits for the build only.

Run the full build and fix until it passes.
