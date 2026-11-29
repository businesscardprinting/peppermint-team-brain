VENDOR-API-FIX-1 · make the vendor_a (US trade printer) connection actually work + give agents a read-only price tool (Austin, 22 Oct 2026). Server code only, no front-end change, no AI calls. BUILD only, do not publish. Inside the 06:00–12:00 UTC window.

## Why
The `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` secrets are now set (`ping` reports has_public/has_private true), but:
1. `src/lib/vendor-data/sync.server.ts` calls `/products` and `/products/{id}/quote`. Those are NOT vendor_a endpoints. The real ones are under `/printproducts/…` (see the bridge, which is correct). The full sync and the nightly pricing sync will therefore never fill anything.
2. `src/lib/vendor-bridge/ping.server.ts` threw on fetch (`ok:false, http_status:null`) and swallows the reason, so we can't tell what failed. From an outside network, `GET https://api.4over.com/printproducts/categories?max=1` answers 401 instantly with no redirect, so the host is reachable. Likely suspects: `redirect:"error"`, timeout, or the worker runtime's fetch. We need the error class.
3. Agents (Cowork chats) need to price any vendor_a recipe on demand without creating an order. Today `quoteJob` only works on a `vendor_api_jobs` draft tied to an order.

Keep everything in `src/lib/vendor-data/core.ts` (signature, landed, target) as is. It's correct: signature = HMAC-SHA256(key = sha256_hex(private), msg = METHOD), lower-case hex. GET → `?apikey=&signature=`; POST → header `Authorization: API <pub>:<sig>`.

## 1. Ping: say why it failed (no secrets in the output)
- Use `redirect: "manual"`. If the status is 3xx, return `{ok:false, http_status, redirect_host}` (host only, never the full URL).
- In the catch, return `error_name` (e.name) and `error_message` with any `apikey=…`/`signature=…` query values replaced by `***`, truncated to 200 chars. Still never log the URL.
- Add `elapsed_ms`.

## 2. Catalog sync: real endpoints, resumable
vendor_a REST facts (verified 17 Oct against production):
- `GET /printproducts/categories?max=500&offset=N` → `{entities:[{category_uuid, category_name, …}]}` (76 categories).
- `GET /printproducts/products?max=500&offset=N` → `{entities:[{product_uuid, product_code, product_description, …}]}` (~9,198 products). Walk max/offset until a page returns fewer than `max`.
- `GET /printproducts/categories/{category_uuid}/products?max=500&offset=N` → the products in that category.
- `GET /printproducts/products/{product_uuid}` → full product incl. option groups; `GET /printproducts/products/{uuid}/optiongroups`.
- `GET /printproducts/products/{uuid}/baseprices` → one row per runsize × colorspec (`runsize_uuid`, `runsize`, `colorspec_uuid`, `colorspec`, `product_baseprice`).
- `GET /printproducts/productquote?product_uuid=&runsize_uuid=&colorspec_uuid=&turnaroundtime_uuid=&options[]=…` → `base_price`, `options_price`, `turnaroundtime_price`, `total_price` (404 on an invalid combination).
- `POST /shippingquote` body `{product_info:{product_uuid, runsize_uuid, turnaround_uuid, colorspec_uuid, option_uuids[], sets:1}, shipping_address:{address, city, state, country, zipcode}}` → shipping options with `service_code`, `service_name`, `service_price`.
- Be polite: ≤5 requests/second, backoff on 429/5xx.

**Full mode** (weekly cron + manual):
- Store categories (`endpoint='categories'`), products (`endpoint='products'`) and category→product links (`endpoint='category_products'`, external_id = `<category_uuid>:<product_uuid>`) in `vendor_catalog_raw`.
- Make it idempotent: add a unique index on `(vendor_code, endpoint, external_id)` (dedupe existing rows first; there are 0 today) plus `first_seen_at`, `last_seen_at`, `gone_at` columns, and upsert on it. Rows not seen in a completed full run get `gone_at = now()`.
- **Resumable:** server routes have a wall-time limit. Each call works for at most ~20 s, saves a cursor in `vendor_sync_runs.detail` (`{stage, offset, category_index}`) with status `running`, and returns `{done:false}`. Add a pg_cron `vendor-catalog-continue` every 2 minutes that POSTs `{mode:"continue"}`. It continues the newest `running` full run, and does nothing (no vendor call) when none is running. A run whose cursor hasn't moved for 30 minutes → status `error` ("stalled").
- `mode:"full"` starts a new run only if none is `running`.

**Pricing mode** (nightly 13:30 UTC + manual), only for active `vendor_product_map` rows:
- `vendor_product_map.option_map` shape (document it in a code comment):
  ```json
  {
    "colorspec_uuid": "…",
    "turnaround_uuid": "…",
    "option_uuids": ["…"],
    "runsizes": {"100": "<runsize_uuid>", "250": "…", "500": "…"},
    "site": {"product_id": "raised-foil-soft-touch", "opts": {"foil-sides": "front"}}
  }
  ```
- For each runsize: call `productquote` → `cost_cents = total_price`. Also one `/shippingquote` per runsize to each of 5 reference addresses: New York NY 10001, Austin TX 78701, Chicago IL 60601, Clinton Township MI 48036, Los Angeles CA 90012. Use the cheapest ground-type option per address (`/ground/i` in service_name) and keep the max across addresses as `ground_cents` (store min and max in `vendor_price_points` via a new nullable `ground_min_cents`). `option_path` = a stable string of the option uuids.
- **Live site price** comes from the site's own pricing: `calculatePrice(site.product_id, qty, site.opts)` from `src/lib/pricing.ts` (server-side import). Never from the book's previous row.
- Then upsert `quick_ship_price_book` as today (landedCents / targetPriceCents / bookStatus, rule `price_rules.quick_ship`). Add `our_option_key text` (e.g. `foil-sides=front`) to the book and make the unique key `(our_product_slug, our_option_key, quantity)`, because front-only and both-sides are separate ladders on one product.
- Per-product errors (e.g. 404 combo) go into `detail.errors[]` and don't stop the run.

**Failure alert:** when a sync run ends `error` or `skipped_secret_missing`, raise ONE owner Needs-you card per day (`dedupe_key = vendor_sync:<date>`), title "Production catalog sync failed", body = the error. Use the existing bat-signal `raise()` helper.

## 3. Read-only agent price tool on `/api/public/vendor-order-bridge` (cron secret only, as today)
Add actions to the strict zod schema; keep `ping` and `poll`:
- `{"action":"catalog_get","path":"/printproducts/…","params":{…}}`: GET only, path must match `^/printproducts/[A-Za-z0-9/_-]+$` (allowlist, no other prefixes), params are string/string[] (for `options[]`). Returns `{status, data}`, with the response capped at 300 KB (truncate the entities array and say so).
- `{"action":"price","product_uuid","runsize_uuid","colorspec_uuid","turnaround_uuid","option_uuids":[],"ship_to":{"address","city","state","zipcode","country"}}`: productquote + shippingquote. Returns:
  - vendor `total_price` in cents
  - all shipping options (code, name, price cents)
  - tax if the vendor returns one
  - `landed_cents` = cost + cheapest ground, × (1 + rule tax) via `landedCents`
  - `target_price_cents` via `targetPriceCents` with `price_rules.quick_ship`
- `{"action":"shipping_options", …same product_info + ship_to}`: shipping only.
- Every agent call writes one row to a new `vendor_agent_calls` table (staff-only RLS; action, path, status, ms, created_at; no payloads, no secrets).
- These actions never create orders, never upload files, never POST anything except `/shippingquote`.

## 4. Tests + build
- Unit tests: path allowlist rejects `/orders`, `/files`, `/paymentprofiles`, `../`; sync pagination stops on a short page; the cursor resumes; the book uses `calculatePrice` for live prices; the ping message redaction strips apikey/signature.
- Run the full `bun run build` and fix until exit 0. Use `chunkedIn()` for `.in()` lists. Firewall: none of this is imported by any customer-facing route; vendor name, uuids and costs never reach public pages, schema or llms.txt.
- Reply with: commit, migration name, cron job ids, and a one-line ping result if you can run it.
