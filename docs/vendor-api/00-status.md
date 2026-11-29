# Vendor API integrations — status (opened Fri 16 Oct 2026)

**Owner:** Cowork chat "API integrations with third-party vendors" (Austin). Scope: 4over (US/CA standard work), Print.com (EU standard work), later more API/MCP printers and a per-order vendor router. Austin (17 Oct): 4over gets its own chat; Print.com gets a separate one (status: `claude/vendor-api/printcom/00-status.md`).
**Not owned here:** the Buy Now / Merchant Center feed (`claude/buy-now/`) consumes this lane's catalog later. The 4over key chase (`trig_01W41vPWXKwhnd1vfhx5vx8N`) is DONE: keys arrived 17 Oct. Austin is switching that task off himself; my attempt to disable it was blocked by a permission check.

## 21 Oct, ~14:10 UTC — keys in, ping 200, first test order staged (Cowork, Austin chat on the Soundtoys holdover)
- **Secrets are in:** Austin added `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` in Lovable Secrets (names verified from his screenshot).
- **VENDOR-KEYS-CHECK-1** (commit `3a9147f0`, 3 cr, not published):
  - presence-only `has_public/has_private` added to the sync skip response and `vendor_sync_runs.detail`
  - new read-only `action:"ping"` on `/api/public/vendor-order-bridge` (one signed categories GET)
  - Lovable restarted its preview server: both keys present, **4over ping HTTP 200**
- **Gap:** the cron host `project--29d6005c….lovable.app` still ran the OLD code at 14:09 UTC: the ping fell through to poll, which said `skipped secret_missing`. So the nightly sync (13:30 UTC) and the 2-hourly poll keep skipping until that host picks up a new build or Austin publishes. Check `vendor_sync_runs` after the next build.
- **First real API order staged: PP-2026-0877.** It's a comp backup for Soundtoys PP-2026-0858: Walker + Maggie, 20pt soft touch, raised spot UV both sides, $0 marketing expense. The print files and UV masks are attached. Full detail is in `claude/orders/pp-2026-0877-soundtoys-holdover/00-status.md`.
  - Quote/upload/submit run from the admin "Send to production partner" panel, not the public route.
  - The preview admin needs Austin signed in on the `id-preview--…` domain. The built-in browser hit the login page.
  - Next: Austin signs in → agent gets a quote only → Austin's go → submit.

## 21 Oct, 13:22 UTC — verified state (read-only DB check, Cowork; Austin: "keys are ready", start implementation early 22 Oct)
- **Deployed and idle (server side, works without a publish):** tables `vendor_catalog_raw`, `vendor_price_points`, `vendor_product_map`, `quick_ship_price_book`, `vendor_api_jobs`, `vendor_api_settings`; `price_rules.quick_ship` = 2.5 / tax 0.0825 / $5 / $10 steps.
  - Crons: 1797 `vendor-catalog-full-weekly` (Sun 13:30 UTC), 1798 `vendor-catalog-pricing-nightly` (13:30 UTC), 1799 `vendor-order-bridge-poll` (every 2 h at :15). All three hit `project--29d6005c….lovable.app/api/public/…` (the latest BUILT code, not the published site), and all succeed.
  - `vendor_api_settings`: $300/job cap, $500/day cap, auto_submit off, test_mode off, ship-from "Peppermint" at Handy, 3 submitter user ids.
- **Empty:** 0 catalog rows, 0 price points, 0 product-map rows, 0 price-book rows, 0 bridge jobs. Every sync since 18 Oct says `skipped_secret_missing`. The only blocker is still `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` in Lovable → Project Settings → Secrets. Adding them is safe during US hours: no front-end change, no publish.
- **Not confirmed live on printpeppermint.com:** the admin panels (`/admin/vendor-catalog`, "Send to production partner"), QS-PRICE-25-1, HOLDOVER-2. They can be used on the preview host before any publish. A publish sweeps the whole unpublished queue, so use a deliberate release window.
- **Not started:** `vendor_product_map` fill (live Quick Ship pages + Majestic), cannibalisation check, MAJESTIC-PAGES-1 prompt, first real API order.
- **Plan for 22 Oct (early Berlin = US night):**
  1. Secrets in (Austin, any time).
  2. Full catalog sync. Manual trigger from `/admin/vendor-catalog` on preview, or by SQL `net.http_post` with mode `full`. The nightly run is `pricing` mode only and needs the map.
  3. Map SQL for the live Quick Ship pages; check the price book against live page prices.
  4. Practice runs through the bridge: quote-only, then a `is_test` job (Dummy card, never prints). Good candidate: re-run holdover PP-2026-0871 as a test.
  5. Publish window, plus MAJESTIC-PAGES-1 inside the 06:00–12:00 UTC DB window.
  6. Our own first real order, then client orders.

## 18 Oct, ~04:30 UTC — test order passed; holdovers and admin send module queued
- **Test order PP-APITEST-0001** (job `X6689211410-001`; `is_test_order`, Dummy card, `skip_files`, ship to and from Handy as "Peppermint"): **Success.**
  - Dummy charge breakdown: $72.84 = product $58.72 + ship $10.00 + tax $3.52 + $0.60 (MI). Status: "Awaiting Artwork". It can't print (no files, test flag).
  - **4over accepts orders WITHOUT the proof/sample add-on** (Austin was right) and accepts the blind shape.
  - API quirk: `files` must contain `set_001…set_N` even with `skip_files`; otherwise you get a 409 "Nr of sets different than nr of files".
  - Stored cards: Visa 7557 + Dummy 1111.
- **QS-PRICE-25-1** built (commit c3a2d326, 9.2 credits); Austin publishes.
- **DATA-LAYER-1** is only half done. The core math + signature lib and 10/10 tests are done (commit 09625782). Tables, the sync function, schedules and the admin page wait for the 06:00–12:00 UTC DB window. (21 Oct: the tables, sync and crons are now verified deployed; see above.)
  - The 4over secrets are NOT set yet. Austin adds them in Lovable Project Settings → Secrets: `FOUROVER_PUBLIC_KEY`, `FOUROVER_PRIVATE_KEY`. (21 Oct: done.)
- **HOLDOVER-1 already exists** (built 16 Oct, commit c73d35b9; most likely live via the 17 Oct 20:45/21:10 publishes): $20/set in the cart, Quote Pay and Portal, with staff comp. Fulfilment is still manual (Francis).
- **HOLDOVER-2** sent ~04:30 UTC (code only): offer under the turnaround line on studio product pages, the same copy above Pay on quotes, and a new `/holdover-cards` landing page.
- **ORDER-BRIDGE-1** written at `claude/vendor-api/lovable-prompt-ORDER-BRIDGE-1.md`:
  - "Send to production partner" admin panel for any paid order, including quote-paid orders, holdovers and reprints
  - live quote and shipping
  - file upload + preflight from the PR package
  - submit, cancel and attach-files
  - 2-hourly status/tracking poll with "needs us" alerts
  - spend caps and a test mode
- **Timer:** send_later `trig_01QuwVmJqkYmDrDiHpmYi8qy` at 06:05 UTC sends the DATA-LAYER-1 finish and then ORDER-BRIDGE-1. That's one wake of this chat, no recurring cost.
- **Holdover economics:** 100 × 16pt matte 4/4 costs $8.25 + ~$10 ground + tax ≈ $20 landed, so $20/set is break-even per single set. Austin to decide whether to keep it as a service or raise it.

## 17 Oct, late — 4over: pricing rule set, data layer sent, Majestic = wave 1
- **Austin's verdicts** are in `claude/agent-ops/override-2026-10-17-4over-scope.md`:
  - scope (offer / maybe / hold / out)
  - sales tax left in
  - no proof or sample add-ons
  - Quick Ship = 2.5× landed
  - sell only the quantities 4over runs
  - blind-ship return address = Handy
  - admin send module
  - holdovers
- **Card:** Visa ending 7557 is visible in `/paymentprofiles` since ~21:20 UTC. That was a delete-and-re-add on 4over.com; there's no "test mode" to flip. The "Dummy" 1111 is 4over's placeholder.
- **The "$75 sample-pack order" idea is dropped.** It was only Claude's suggestion. The first real API order will be our own small order, or the next paid Quick Ship order, sent from the admin panel.
- **Wave 1 = Majestic line.** Mirror counts:
  - Raised Spot UV: 2 business cards, 2 hang tags, 1 greeting card, 4 postcards
  - Dual Raised: 2 business cards, 2 hang tags, 2 greeting cards, 6 postcards
  - Raised Foil: 2 business cards, 1 greeting card, 4 postcards
  - Painted Edge: 3 business cards, 3 announcement cards, 1 postcard
  - EDGE (black core): 6 business cards, 4 hang tags, 4 announcement cards, 19 postcards, plus 1 social card and 1 trading card
  - Live today: only raised spot UV, raised foil and painted edge business cards.
  - Proposed new pages: dual raised business cards, black-core edge business cards (check against the existing Triplex Black Core page first), luxury hang tags (raised UV / dual raised / black edge), raised greeting cards, luxury postcards, edge-painted announcement and invitation cards.
- **Next:**
  1. The DATA-LAYER-1 finish + ORDER-BRIDGE-1 go at 06:05 UTC.
  2. Austin sets the secrets and publishes QS-PRICE-25-1 / HOLDOVER-2.
  3. Fill `vendor_product_map` (SQL from this chat) for the live Quick Ship pages plus Majestic.
  4. Run the cannibalisation check.
  5. Send MAJESTIC-PAGES-1 (pages read the price book; SEO/AEO/LLM).
  6. Place our own first real order from the admin panel before a client does.

## 17 Oct — Trade Printer Atlas (worldwide API / MCP / trade / reseller research)
- Austin asked for a big, thorough list of every printer we could connect to by API or MCP, or buy from at trade or reseller prices, worldwide.
- **Result:** 406 vendors (101 tier A connect, 43 MCP/agent-ready, 213 trade/reseller), plus 169 unverified long-tail names.
- **Where it lives:**
  - Summary: `claude/vendor-api/printer-atlas-2026-10-17.md`
  - Live filterable page (private): https://claude.ai/artifact/A9uAUn6bWcZ1FJpwMKZian
  - Full CSV/JSON: brain repo `docs/vendors/research/` (written to Austin's local clone; not yet git-committed)
- **Headlines:**
  - No premium-card printer with a trade API has an order-capable official MCP.
  - 4OVER4.COM's MCP gives live pricing with human checkout.
  - SinaLite API signup status is conflicting.
  - Sticker Mule has no API.
  - Cimpress now owns WMD, SAXOPRINT, viaprinto, LASERLINE, Pixartprinting and more.
- **Next (all new-vendor gates, Austin decides):**
  - Axiom reseller switch.
  - 4OVER4.COM reseller account plus read-only MCP pricing in the quote agent.
  - Chase Flyeralarm PRO.
  - Helloprint and Onlineprinters API thresholds.
  - StationeryHQ and Mixam API docs.
  - SinaLite API confirm.
  - Samples from MorningPrint (KR edge foil) and Copper Willow (letterpress).
- This sits beside, not inside, the 4over / Print.com builds. The router (plan step 7) can draw on it once those two run clean.

## 17 Oct — Print.com key live (read-only verified)
- Details, costs, shipping and the curation/pricing/shipping proposal live in `claude/vendor-api/printcom/00-status.md`. The engineering reference is in brain repo `docs/vendors/printcom/`.
- **Auth correction:** the header is `Authorization: PrintApiKey <key>`; `Bearer <key>` returns 401.
- Coverage: EU-27 + CH, GB, MC. Catalog: 1,039 products, 23 suggested keepers.
- Account pays per order by card and has no VAT ID. Both are gates for Austin.

## 17 Oct — 4over keys live (read-only verified)
- **Keys:** public `novaniche` + an 8-character private key (PDF from 4over). They work on BOTH production (`api.4over.com`) and sandbox. The signature is lower-case hex.
  - Org: "Nova Niche", uuid `69fe82be-5a42-4b0f-98c3-b7eaf2b38ce7`, job prefix Z, primary user info@printpeppermint.com.
  - They go into Lovable secrets `FOUROVER_PUBLIC_KEY` / `FOUROVER_PRIVATE_KEY` (Project Settings → Secrets).
- **Catalog:** 76 categories, 9,198 products; every product is in a category.
  - Largest categories: Window Graphics 1,485, Adhesive Vinyl 978, Custom Boxes 792, Postcards 749.
  - Premium card families: Suede 253, Silk 253, Business Cards 193, Foil Worx 153, Hang Tags 130, Pearl 58, Natural 55, Kraft 48, EDGE 35, Raised Spot UV 9, Dual Raised 12, Raised Foil 7, Painted Edge 7.
  - The raw dump is in the 4over chat's workspace.
- **Live costs:**
  - 500, 2×3.5: raised spot UV front $74.85; raised foil front $79.27; 32pt painted edge $77.85
  - 16pt matte 4/4: 100 = $8.25, 250 = $9.25
  - Raised products run 100/250/500; painted edge runs 250/500/1000.
- **Shipping:** ground is $10 to NY/TX/IL/MI and $13.25 to CA; Next Day $22–28; Toronto is international only (~$45). Sales tax runs ~6–8% by state.
- Every page of api-users.4over.com has been read. Mirror plus engineering reference: brain repo `docs/vendors/4over/` (`01-api-reference.md`, `api-docs/`, `tools/fourover.py`, which is read-only by design).
- **API notes:**
  - POST auth is a header (`Authorization: API pub:sig`).
  - Categories return `category_uuid`.
  - `productsfeed` max is 20 per page.
  - Delta sync uses `?lastupdate=`.
  - Pub/Sub pushes job status and product changes (we email 4over our listener URL).
  - Price = base + options (flat / per-qty / %) + turnaround.
  - There's no reprint API: claims go through 4over support, and we see the troubleshooting and reprint statuses.
  - Cancel works only before Batch Imposition.

## Plan (agreed shape, details together with Austin)
1. **Mirror** (server-side, $0 tokens): DATA-LAYER-1.
2. **Curate:** scope set 17 Oct (override above); wave 1 = Majestic, wave 2 = labels/stickers, plastic, notepads/booklets, wave 3 = packaging.
3. **Peppermint catalog:** our product names and option labels. Each item maps to one route per region (US → 4over, EU → Print.com). One vendor per recipe per region; reorders go to the same vendor.
4. **Price:** Quick Ship = 2.5× landed (Austin, 17 Oct), whole numbers, all currencies.
5. **Front end:**
   - pages read the price book
   - owner-checked landing pages (cannibalisation registry first)
   - JSON-LD, llms.txt and an agent-readable product feed
   - NB Pro images seeded from vendor refs
6. **Order bridge (ORDER-BRIDGE-1):**
   - The admin "send to production partner" panel first (manual).
   - Steps: build the vendor payload → upload files by URL → submit → poll status and tracking → write back to the order.
   - Auto-submit is a later switch.
7. **Network:** a router picks the vendor per order by region, date and cost. Candidate pool: the Trade Printer Atlas.

## Lane rules
- Firewall: vendor names, SKUs, UUIDs and costs never appear in public pages, URLs, file names, image names, schema or llms.txt.
- Vendor photos are seed references only; our NB Pro output carries no vendor marks.
- Sync, pricing and the order bridge are server-side code, not recurring tokens.

## Pending (Austin)
- ~~Enter the 4over secrets in Lovable.~~ Done 21 Oct.
- Sign in once on the preview admin (built-in browser) so an agent can run the PP-2026-0877 quote; then give the go to submit.
- Publish QS-PRICE-25-1 and HOLDOVER-2 (and DATA-LAYER-1 / ORDER-BRIDGE-1 front ends) in a release window. A publish also fixes the cron host still running the pre-keys build.
- Switch off the chase task.
- Holdover price: keep $20/set (break-even) or raise it.
- Decide on the resale certificate (later).
- Pick Atlas vendors.

## CATALOG-MIRROR-1 (superseded by DATA-LAYER-1, 17 Oct)
Kept for the Print.com adapter spec: header `Authorization: PrintApiKey <key>` (NOT Bearer). `GET /products` (1,039, no paging), then `GET /products/{sku}?view=reseller` per sku (6 parallel max). Delta via `GET /changelog`.
