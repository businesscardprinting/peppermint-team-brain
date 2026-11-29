ORDER-BRIDGE-1 · "Send to vendor A" admin module + job tracking (Austin, 18 Oct 2026). Build after DATA-LAYER-1. BUILD only, do not publish. Migrations and edge functions only in the 06:00–12:00 UTC window.

**Goal:** any paid order or order item can be sent to our US trade printer ("vendor_a"; the real name only in secrets and the staff vendors row) from the admin. This covers:
- self-serve Quick Ship orders
- quote-request orders paid by old-school clients
- holdover child orders

v1 is manual: a person presses Send. Auto-submit comes later as a switch.

## 1. Data
**`vendor_api_jobs`** (staff-only RLS):
- id
- order_id, order_item_id, parent_kind ('order' | 'holdover' | 'reprint' | 'test')
- vendor, vendor_order_id (ours, e.g. PP-2026-0812-A1), vendor_job_id (e.g. Z…-001)
- product_vendor_id, runsize_uuid, colorspec_uuid, turnaround_uuid, option_uuids uuid[], sets int
- ship_to jsonb, ship_from jsonb, ship_service_code, dropship bool
- file_uuids jsonb (`{set_001:{fr,bk,…}}`), preflight jsonb
- Quote and cost: quoted_cost_cents, quoted_ship_cents, quoted_tax_cents, charged_total_cents (from `job_cost_breakdown`)
- Request and response: request jsonb (redact payment token), response jsonb
- Status: status ('draft' | 'submitted' | 'failed' | 'in_production' | 'needs_us' | 'shipped' | 'delivered' | 'canceled'), last_vendor_status, last_vendor_status_at, tracking text[]
- is_test bool, submitted_by, submitted_at, created_at

**Settings `vendor_api_settings`** (owner-only edit):
- daily_spend_cap_cents (default 50000)
- per_job_cap_cents (default 30000; over that it needs the owner)
- default_ship_from: company "Peppermint", 23170 Giaoma Ct., Clinton Township, MI 48036, US, phone [phone removed]
- auto_submit bool (default false)
- test_mode bool (default false)

## 2. Edge function `vendor-order-bridge` (no AI calls)
Signature as in DATA-LAYER-1 core. Actions:
- **`quote`:** productquote + shippingquote for the draft (live cost, ground and upgrade options, production estimate, in-hand dates, tax).
- **`upload`:**
  - For each file reason (fr, bk, and masks if required), take the order's PUBLISHED print-ready package file. Never a customer upload, never a proof raster.
  - Make a 7-day signed URL and `POST /files {path:[url], preflight:true, width, height, bleed:0.125, safe:0.125}`.
  - Store file_uuid + preflight (status, message codes, preview_uri).
  - Use `POST /requirements/products` to know which reasons are required.
- **`submit`:** `POST /orders` with:
  - `order_id`, `skip_conformation:true`, `display_breakdown_prices:"job"`, `is_test_order` = test_mode or job.is_test
  - `jobs[{product_uuid, runsize_uuid, colorspec_uuid, turnaroundtime_uuid, option_uuids, dropship:true, sets, files:{set_001:{job_name, files:{fr,bk}}}, ship_to, ship_from, shipper:{shipping_method, shipping_code}, ship_from_facility:""}]`
  - `payment:{profile_token}`: the stored Visa (from `GET /paymentprofiles`, type ≠ "Dummy"; use the Dummy profile when is_test).
  - Never send `requested_amount`.
  - The `files` block must always contain `set_001…set_N` entries matching `sets`, even with `skip_files` (otherwise 409 "Nr of sets different than nr of files"). This was verified with a live test order on 18 Oct.
  - Do NOT add the "Additional Options" proof/sample add-ons: the vendor accepts orders without them (verified 18 Oct).
  - Parse `order_status` Success | Warning | Fail. Keep the job ids, `job_cost_breakdown` and `errors[]`.
- **`cancel`:** `DELETE /orders/{job_id}`, only while status is before "Batch Imposition". Show the vendor's reply.
- **`attach_files`:** `POST /jobs/{job_id}/files` for jobs sent with skip_files.
- **Poll** every 2 h (pg_cron, outside the vendor maintenance windows: not 00:00–05:00 PT weekdays, not 22:00–05:00 PT weekends):
  - `GET /orders/{job}/status` and `/tracking` for open jobs.
  - Map statuses: accepted / production / shipped / delivered / canceled, and "needs us" = Awaiting Artwork, Awaiting Preview Approval, any "On Hold: …", Awaiting New Files, Delivery Rejected, In Troubleshooting.
  - On "needs us": a staff alert (existing alert channel) plus a Needs-you card.
  - On "shipped": write tracking into `order_item_vendor_assignments.tracking_numbers` and run the existing shipped flow (customer email unbranded for blind/trade orders).
  - Leave a stub to switch to the vendor's pub/sub webhook later (we'll email them a listener URL).

## 3. Admin UI: "Send to production partner" panel
Show it on the admin order page and on each order item. Visible to staff roles; Submit allowed for Austin, Francis, Bailey.
- **Recipe:**
  - If the item matches an active `vendor_product_map` row (Quick Ship), prefill everything.
  - Otherwise there's a picker: category → product (from `vendor_catalog_raw`) → runsize, colorspec, turnaround, and the optional option groups (minoccurs=0). Required groups are enforced, except the "Additional Options" proof/sample group, which is skipped.
- **Ship-to:** default the customer's shipping address, validated with `/addressvalidation`; candidates appear if ambiguous. A "Ship to Handy instead" toggle (internal label only) is there.
- **Ship-from:** default_ship_from (blind, "Peppermint"). Trade orders use the member's ship-from (existing trade rule).
- **Shipping:** live options with in-hand dates; Ground is preselected; if the customer paid an upgrade, preselect that service.
- **Files:** pick from the published print-ready package. Run Upload + preflight and show warnings with preview images. Block submit on preflight status "fail".
- **Cost block (staff only):** live cost, ship and tax, plus what the customer paid and the realised multiple. Warn if under 2.0×.
- **Submit:**
  - The confirm dialog shows "This charges the stored card about $X" and the test-mode badge.
  - It respects per_job_cap and daily_spend_cap (over cap = owner only).
  - After success it shows the vendor job id and status and logs to the order timeline.
- **Cancel** button while cancelable.
- **Holdover child orders:** one button, "Send holdover": fixed recipe 16pt matte business card 2×3.5, 4/4, 100, standard turnaround, Ground, ship to the customer; files = the approved holdover proof's print file.
- **Reprints:** a "Send reprint" variant prefilled from the original job. There's no vendor claim API, so a vendor-fault reprint is still raised with vendor support by a person. The panel stores the claim note.

## 4. Firewall
Vendor name, costs, multiples and vendor ids are never visible to customers, the customer portal, Handy portal, emails, feeds or public APIs. Handy only sees "ships direct" plus tracking.

## 5. Tests and report
Unit tests:
- payload builder: the sets/files rule, no requested_amount, Dummy profile only when test
- status mapper
- cap checks

Run the full `bun run build`. Report the tables, function, cron, UI routes, and confirm no AI calls.
