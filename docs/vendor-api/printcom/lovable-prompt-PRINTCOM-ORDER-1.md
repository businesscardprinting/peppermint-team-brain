# PRINTCOM-ORDER-1 · EU order bridge for vendor_b (submit, pay-link, status, tracking)

**Goal:** a paid EU order line can be sent to vendor_b (the EU print partner, `vendors.code='vendor_b'`) from the admin "Send to production partner" panel or by an agent ops action, with nobody keying anything into the vendor's web app. Today vendor_b is read-only (ping / catalog_get / price / shipping_options / workfile from PRINTCOM-DATA-1). This adds the write path. vendor_a must behave exactly as it does now.

## Verify first (read before writing anything)
- The vendor_a bridge: `src/lib/vendor-bridge/*`, ORDER-BRIDGE-1 admin panel ("Send to production partner"), BRIDGE-AUTO-1 ops actions `vendor_job.draft/quote/upload/submit/status`, the submit policy, `markShipped` → `shipments` + `notify-order-status`, the 2-hourly poll (`/api/public/vendor-order-bridge`, cron 1799).
- vendor_b modules: `src/lib/vendor-data/*B*` (rulesB `prepareOptionsB`, transportB rate slot, readB audit to `vendor_agent_calls`).
- Tables `vendor_api_jobs` (has a `vendor` column, 0 rows today), `vendor_api_settings` (single row today), `vendor_product_map`.
- Reuse these. No parallel jobs table, no second panel. New vendor_b code goes in isolated `*B` modules, as AGENTS.md says.

## Vendor API facts (verified against the live API and developer docs)
- Base `https://api.print.com`, header `Authorization: PrintApiKey ${PRINTCOM_API_KEY}` (Bearer returns 401). Also send `pdc-request-source: printpeppermint`. Use the existing vendor_b rate slot.
- `POST /orders` body: root `deDuplicationId`, `poNumber`, `customerReference`, `billingAddress`, `webhookUrl`; `items[]` each with `sku`, `options` (must pass `prepareOptionsB`; set `printingmethod` before `copies`), `fileUrl`, `fileOptions {isProduction:true, autoscale:false}`, `approveDesign:true`, `customerReference`, `senderAddress`, `stickySlipImageUrl`, `shipments[] {address, copies, method?, deliveryDate?}`. Address fields: `firstName, lastName, companyName, fullstreet, postcode, city, country (ISO2), telephone, email`.
- Response: `orderNumber`, `orderTotal`, `orderTax`, `orderDue`, `paymentRef`, `items[]` (orderItemNumber, status), `shipments[]`.
- Our account pays per order (`psp`): new orders sit in `WAITINGFORPAYMENT` until paid. `GET /accounting/invoices-by-status/open` returns invoices with `paymentUrl` (checkout link, present only while open).
- Status read: `GET /orders/{orderNumber}`; tracking via `?fields=item.trackingUrl`.
- Webhook (per order `webhookUrl`): events for order placed, ACCEPTEDBYSUPPLIER, SHIPPED; payload `{event_type, payload:{order_item_id, status, order_number}}`.
- Statuses: DRAFT, WAITINGFORPAYMENT, ORDERRECEIVED, DESIGNADDED, DESIGNWARNING, DESIGNREJECTED, MANUALCHECK, DESIGNCONFIRMED, READYFORPRODUCTION, SENTTOSUPPLIER, ACCEPTEDBYSUPPLIER, PREPAREDFORPRINT, PRINTED, CUT, FINISHED, PACKED, SHIPPED, INTRANSIT, DELIVERED, CANCELEDBYUSER, CANCELEDBYSUPPLIER, REJECTEDBYSUPPLIER.
- Ships to EU-27 + CH, GB, MC only. Product-level `bleed` from the catalog detail is the truth (1.5 mm on standard cards, 2 mm on PVC cards, 10 mm on fabric).

## Build
[line removed: personal]
2. **Draft + quote (vendor_b).** From an order line: sku + options from `vendor_product_map.option_map` when mapped, otherwise an admin picker driven by the cached `product_detail` (validated with `prepareOptionsB`). Copies = line quantity. Ship-to = the order's shipping address (refuse with a clear reason if the country isn't shippable). Price via the existing vendor_b price action; delivery dates via shipping-possibilities, default = cheapest non-express option that lands by the order's due date, with the choice shown. Store everything on the `vendor_api_jobs` row (`vendor='vendor_b'`, `quote`, `quoted_cost_cents`, `quoted_ship_cents`, `request`).
3. **File.** `fileUrl` = a signed URL (7 days) to the approved print-ready PDF already on the order. Before submit, check page size = trim + 2 × product bleed (±0.5 mm) and page count matches sides; reuse VENDOR-FILES-SAFE-1's checks if they exist. Fail → Needs-you, no submit. Never send a raster proof or a source file.
4. **Submit.** `deDuplicationId` = job id (retries can never double-order); `poNumber` = PP number; `customerReference` = PP number + line no. (no customer name); `webhookUrl` = new endpoint below with a per-job signed token. Enforce caps, `submitter_user_ids` for humans, and the existing agent policy gate (`auto_submit` + `auto_submit_max_job_cents`) for agents. `test_mode` = build and store the exact payload, call nothing. Save `orderNumber` → `vendor_order_id`, item numbers → `vendor_job_id`, totals → `charged_total_cents`, full response, `submitted_by` / `submitted_by_agent`.
5. **Payment link.** Right after submit, if status is `WAITINGFORPAYMENT`, fetch open invoices, match by `paymentRef`/order number, and post an internal Needs-you card: "Pay EU partner order €X for PP-xxxx" with the `paymentUrl` (internal only, Austin + submitters). Re-check every 2 h; alert again at 4 h unpaid; close the card when status moves past payment. If the account later gets invoice terms (orders land straight in ORDERRECEIVED), this step silently does nothing.
6. **Status + tracking.** New `/api/public/vendor-b-webhook`: verify the token, log the call, then re-read `GET /orders/{orderNumber}` (never trust the payload), append to `status_history`, set `last_vendor_status(_at)`. Add open vendor_b jobs to the existing 2-hourly poll as the backup. On SHIPPED: tracking URL → existing `markShipped` → `shipments` + our own customer shipping email (carrier is fine to name, the partner never). DESIGNWARNING / DESIGNREJECTED / MANUALCHECK / REJECTEDBYSUPPLIER / CANCELEDBYSUPPLIER → Needs-you with the vendor's reason.
7. **Panel + ops actions.** The "Send to production partner" panel offers the EU partner when the ship-to country is shippable: shows sku/options, cost, ship + delivery date, file check, then Quote → Submit (and the pay link once placed). `vendor_job.*` ops actions accept `vendor:'vendor_b'` so agents can draft/quote/submit/status under the same policy.
8. **Firewall.** Nothing customer-facing names the partner, its order numbers, costs or production country.
9. **Tests.** Payload builder snapshot, dedupe id stability, cap + policy gates, test_mode makes no network call, webhook token rejection, status mapping, unpaid-alert timing. All existing vendor_a / vendor_b tests still pass.

## Out of scope
EU self-serve checkout and market-keyed pricing (MARKET-1), the EU price book, reprints/claims (they go through the partner's support), any change to vendor_a.

## Report back
Files touched, migration name, test count, and the exact JSON your builder would send for this dry-run example: sku `pvc-cards`, creditcard_landscape, 0.76 mm white matte laminated, 4/4, 500 copies, ship to Berlin 10781, with `test_mode` on.
