PRINTCOM-DATA-1 · EU production partner (vendor_b) catalog mirror + read tools. BUILD only, do not publish. Server-side only, no AI calls, no orders.

## Context
- DATA-LAYER-1 / VENDOR-API-FIX-1 built a resumable catalog mirror for our US partner (`vendor_code = 'vendor_a'`): `vendors`, `vendor_sync_runs`, `vendor_catalog_raw`, `vendor_price_points`, `vendor_product_map`, the `vendor_sync_claim` / `vendor_catalog_arm` RPCs, `vendor_a_request_slot`, `src/lib/vendor-data/*`, `/api/public/vendor-catalog-sync` and the cron-secret read tools on `/api/public/vendor-order-bridge`.
- Now add our **EU partner** as `vendor_code = 'vendor_b'`, alongside it. **Do not change vendor_a behaviour, its RPCs, crons or tests.** Per `AGENTS.md`, keep vendor-data core unchanged: add new `*B` modules, or parametrise only where vendor_a output stays byte-identical (prove it with the existing tests).
- Austin added the secret(s) in Project Settings → Secrets today. The key is `PRINTCOM_API_KEY`. **First step:** report which secret names starting with `PRINTCOM` exist (presence only, never values, never their length). If the key lives under another name, read that name and tell me which.

## API facts (verified live 27 Oct with our key)
- Base `https://api.print.com`.
- Header `Authorization: PrintApiKey <key>`. **`Bearer` returns 401.** Add `Accept-Language: en-EN`.
- `GET /products` returns all active products (1,039 today) in one response, no paging. Each item: `sku`, `titleSingle`, `titlePlural`, `createdAt`, `updatedAt`, `active`.
- `GET /products/{sku}?view=reseller` returns `properties[]`, `propertyGroups`, `excludes`, `warnings`, `maxDesigns`, `bleed`, `category[]` (3 levels), `hsCode`, `hasAccessories`.
  - Each property has `slug`, `title`, `locked`, `required`, `options[]` (`slug`, `name`, sizes have `width`/`height` in mm) and `optionsInSummary`.
  - `copies` uses `rangeSets` per `printingmethod` instead of options.
- `GET /changelog` lists commits with `mutations[]`. Use it for the weekly delta.
- `POST /products/{sku}/price` takes `{sku, options:{…}, deliveryPromise:0}` and returns `prices.salesPrice` (net EUR, account discount applied), `normalPrice`, `urgencyPrice`.
  - **Pricing gotchas:**
    - Validate `excludes` first. A config is invalid if every `{property, options}` entry in one group matches; otherwise you get 400 "excluded configuration was provided".
    - Set `printingmethod` before `copies`: copies must sit inside that method's `rangeSets`, or you get 400 "copies does not match any range set".
    - Send locked + required properties too (e.g. LED frame `material`).
    - Omit a required property whose every option is excluded for the chosen method (e.g. `pallet_delivery` under `digital`).
- `POST /shipping/shipping-possibilities` takes `{item:{sku, options, shipments:[{address:{country,postcode}, copies, price:0}], deliveryPromise:0}, address:{country,postcode}, numberOfDays:12}`.
  - Returns `results[]` with `deliveryDate` and `possibilities[]` (`price.cost`, `carrier`, `method`).
  - `supplierLocation.country` is the production country (staff-only).
- `POST /products/{sku}/workfile` takes `{options:{…}}` and returns `{workfiles:[zip urls], overlays:[]}`.
  - Die-line ZIPs (PDF in 4 languages + IDML) for boxes and bags. Flat products return none.
- `GET /shipping/shippable-countries` returns 30 countries: EU-27 + CH, GB, MC.
- **Never call** `POST /orders`, `PUT /orders/*` or any accounting endpoint in this job.

## Build
1. **Migration** (additive, staff-only RLS like 0561):
   - Insert into `vendors`: `('vendor_b', 'EU partner B', 'https://api.print.com', true)`. Keep this staff-facing label; never use the brand name in any table text a customer could reach.
   - Add `vendor_b_rate_slot` + `vendor_b_request_slot()` (service_role only): max ~5 requests/second, with at most 6 in flight for the detail stage.
   - Add `vendor_sync_claim_b(p_mode)`: same lease logic as vendor_a, filtered on `vendor_code='vendor_b'`. Stages: `products` → `details` (cursor = offset into the sku list) → `done`; `pricing` mode for mapped products.
   - Add `vendor_b_catalog_arm(p_active)` for its own continuation cron, armed only while a vendor_b run is open (copy the 0572 pattern).
2. **Transport** `src/lib/vendor-data/transportB.server.ts`:
   - Same shape as `transport.server.ts`: hard timeout ≤ 8 s, retries only on idempotent calls (GET + the read-only POSTs `/price`, `/shipping/shipping-possibilities`, `/workfile`), `redirect: manual`, error redaction, health notes.
   - Reads `PRINTCOM_API_KEY` via a `vendorBEnv()` helper.
   - The key must never appear in logs, errors, `vendor_sync_runs.detail` or `vendor_agent_calls`.
3. **Sync** `src/lib/vendor-data/syncB.server.ts` (`full | continue | delta | pricing`), resumable with a 20 s deadline per call:
   - `full`:
     - `GET /products`; upsert each as `vendor_catalog_raw(vendor_code 'vendor_b', endpoint 'products', external_id sku)`.
     - Then `GET /products/{sku}?view=reseller` for every sku into endpoint `product_detail`. Upsert by hash, the same as vendor_a.
     - Set `gone_at` on skus no longer listed.
   - `delta`: `GET /changelog` since the last run; re-fetch details only for changed skus.
   - `pricing`: for active `vendor_product_map` rows with `vendor_code='vendor_b'` (none yet; Claude will add them), price each mapped recipe.
     - `option_map` holds `{options:{…}, quantities:[…]}`.
     - Write one `vendor_price_points` row per quantity: `currency 'EUR'`, `cost_cents = round(salesPrice*100)`, `ground_cents` = the cheapest standard possibility across the EU reference addresses below. Store the per-address results in `detail`.
     - **EU reference addresses (country/postcode):** DE 10781, FR 75001, ES 28001, IT 20121, NL 1012, AT 1010, PL 00-001, SE 111 20.
     - Warn (don't fail) when an address returns no possibility; require at least 5 good addresses.
4. **Read tools** on `/api/public/vendor-order-bridge`, cron-secret protected:
   - Add `vendor: "vendor_b"` support to `ping` (`GET /products`, return count + http status only), `catalog_get` (from the mirror), `price`, `shipping_options`, and a new `workfile`, which returns the zip URLs only and does not download.
   - Log every call in `vendor_agent_calls` the same way. Default `vendor` stays `vendor_a`, so existing callers are unaffected.
5. **Crons** (SQL only, $0 AI):
   - `vendor-b-catalog-delta-weekly`: Sunday 12:30 UTC.
   - `vendor-b-pricing-weekly`: Sunday 15:00 UTC.
   - The continuation cron is armed only while a run is open. All crons hit the same build host as the vendor_a crons.
6. **Admin** `/admin/vendor-catalog`:
   - A vendor switch (A / B).
   - For B: product count, details stored, last run + status, changes since the last run, top categories.
   - "Run full sync" and "Run delta" buttons (owner/admin).
   - Staff-only, never linked from public pages.
7. **Tests:**
   - Exclude validation.
   - rangeSets copies check.
   - Header uses `PrintApiKey`.
   - Redaction (key never in output).
   - Claim/lease for vendor_b doesn't touch vendor_a runs.
   - vendor_a parity (existing tests green).
   - Run the full `bun run build` and fix until exit 0. Use `chunkedIn()` for data-built `.in()` lists.

## Run it once on preview, then report
- The secret names found (presence only).
- `ping` result for vendor_b.
- Run `full` to completion via the continuation cron or manual continues. Report:
  - products listed
  - details stored
  - errors
  - duration
  - the 10 biggest top-level categories with counts
- One `price` call through the read tool for sku `businesscards` with options `{material:"400gr_silk_mc", finish:"double_soft_touch_lamination", spot_finish:"foil_gold", printtype:"44", size:"bc", copies:250}`. Expect about €86.09 net.
- One `workfile` call for `pillow-packs` (size `pillow_pack_90_120_25`, material `300gr_sbs`, printtype `40`, finish `geen`, copies 100). Expect one zip URL.
- Commit hash, migration numbers, rollback steps (drop the vendor_b crons, `delete from vendor_catalog_raw where vendor_code='vendor_b'`, revert commit).

Do not publish. Do not place orders. No AI calls. No customer-facing changes.
