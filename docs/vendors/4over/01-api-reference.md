# 4over Core API — engineering reference (read 17 Oct 2026)

Source: every page of https://api-users.4over.com (71 reference pages, mirrored in `api-docs/`). Core API v1.0 (= DirectConnect 3.0; DC 1.0/2.0 being deprecated). Docs are partly stale (2014–2018 samples), so verify each route live with our keys before building on it.
INTERNAL ONLY. 4over's API agreement treats these docs and our prices as confidential, and the firewall applies too: nothing below goes in anything customer-facing.

## 1. Environments and auth
- Production `https://api.4over.com`; sandbox `https://sandbox-api.4over.com` (for orgs in "Test Mode"). Matt said keys arrive as a pair and there's no early sandbox, so check which environment they're for.
- Signature: `HMAC_SHA256(key = sha256_hex(PRIVATE_KEY), message = "GET" | "POST" | "DELETE" …)`. One signature per HTTP method; no timestamp or nonce, so it never expires and a leaked signature acts like a password. Keep keys server-side only.
  - GET/DELETE: `?apikey=PUBLIC&signature=SIG`
  - POST/PUT/PATCH: header `Authorization: API PUBLIC:SIG`
  - The 2017 startup kit says "uppercase signature string". Probe lower and upper hex (`tools/fourover.py probe`).
- Pagination: `max` + `offset` (defaults 20/0). `productsfeed` caps `max` at 20.
- Maintenance windows: Sat/Sun 22:00–05:00 PT, Mon–Fri 00:00–05:00 PT. Run syncs outside them and retry on 5xx.
- 4over gives 30 days' notice of breaking changes. Each party bears its own integration costs.

## 2. Catalog model (the most important concept)
- **A 4over "product" is already a fixed recipe:** size + stock + coating (+ sometimes shape or foil type) are baked into one `product_uuid` / `product_code`.
  - Example: `16PT-BCSPUVFR-1.75X3.5` = 1.75×3.5 16pt card, spot UV front only.
  - So one Peppermint product (e.g. "Silk business card") maps to many 4over products, one per size/stock/coating variant.
- **What you choose per order** is the option groups on that product:
  - Required (`minoccurs=1`): Size, Stock, Coating, Colorspec, Runsize, Turnaround-times. Most have exactly one value because they're baked in.
  - Optional (`minoccurs=0`): finishing groups such as folding, scoring, bundling, round corners and hardware. `maxoccurs` can be greater than 1.
  - Some products carry extra groups: Product Type, Majestic Type (e.g. Akuafoil), Orientation, Shape.
- **Colorspec carries foil in some products:** e.g. `5/4 (4/4 with Foil on Front)`.
- **Turnaround options are per runsize × colorspec pair.** Option codes like `224` = 2–4 business days and `527` = 5–7. Each has its own price.
- Routes:
  - `GET /printproducts/categories`, `/categories/{uuid}`, `/categories/{uuid}/products`
  - `GET /printproducts/products`, `/products/{uuid}`, `/products/{uuid}/categories`, `/products/{uuid}/optiongroups`
  - `GET /printproducts/optiongroups`, `/optiongroups/{uuid}/options`
  - `GET /printproducts/productsfeed[?product_uuid=]`: the hydrated product (all option groups plus inline `option_prices_list`), max 20 per page. Their sample shows `totalResults: 2043`.
  - `GET /printproducts/categoryproductslist?category_uuid=&size_uuid=&stock_uuid=&coating_uuid=&filter=size|stock|coating`: returns facet lists (sizes, stocks, coatings) plus the matching products. Best route for building our configurator mapping.
  - `GET /products_search?option_uuids[]=…`: finds products by option UUIDs.
- Delta sync: `?lastupdate=YYYY-MM-DD&time=HH:MM:SS` on categories, category products, products and productsfeed.
- Pub/Sub: we email 4over a listener URL per route.
  - Job status pushes: `{source_job_id, job_name, resource}`.
  - Product and productsfeed change pushes, daily, weekly or monthly.
  - This replaces polling.
- UUIDs and data change about monthly, so the mirror has to diff and re-validate before checkout and before submission.

## 3. Pricing math (our cost)
- `GET /printproducts/products/{uuid}/baseprices` returns one row per runsize × colorspec: `product_baseprice`, plus `can_group_ship`.
- Option price: `GET /products/{p}/optiongroups/{g}/options/{o}/prices` returns rows with `startqty`, `endqty`, `price`, `price_per_qty`, `qty`, `is_flat_fee`, `is_percentage`.
  - Not a percentage: `option = price + (runsize / qty) × price_per_qty`
  - Percentage: `option = price × base_price`
  - A row applies to one runsize if `startqty == endqty`, otherwise to the whole range.
- Turnaround is priced as an option (`turnaroundtime_price`).
- **Ground truth:** `GET /printproducts/productquote?product_uuid=&colorspec_uuid=&runsize_uuid=&turnaroundtime_uuid=&options[]=` returns `base_price`, `options_price`, `turnaroundtime_price` and `total_price`. It 404s on an invalid combination. Use it to check the mirror's maths and to re-price right before submission.
- `GET /products/{uuid}/quantitydiscounts`: multi-set discount, e.g. 7% for 4–9 identical sets (same product, runsize, colorspec and turnaround).
- Prices are our account's trade prices, in USD only.
- **Sales tax:** the shipping quote returns `total_tax` and the order breakdown has `product_tax` and `shipping_tax`. 4over charges sales tax unless a resale/exemption certificate covering the ship-to state is on file.

## 4. Shipping
- `POST /shippingquote` with body `{product_info:{product_uuid, runsize_uuid, turnaround_uuid, colorspec_uuid, option_uuids[], sets}, shipping_address:{address, address2, city, state ("XX" outside US/CA/MX), country (ISO-2), zipcode}, bypass_address_validation}`.
- It returns:
  - `box_count` and `box_weight`
  - the validated ship-to, with `is_residential`
  - one or more `facilities`, each with:
    - `shipping_options[]`: `service_code`, `service_name`, `service_price`, `in_hand_delivery`, `shipping_time`
    - `production_estimate`
    - `total_tax`
    - `cutoff_options` (cutoff times by zone, plus `cutoff_date`)
- 4over picks the closest facility that can make the job in the chosen turnaround. If that facility can't, it falls back to the next closest and also lists the turnarounds the closest one can do.
- Service codes seen: 03 Ground, 12 3-Day, 02 2-Day Air, 59 2nd Day Air AM, 13 Next Day by 5pm, 01 Next Day by noon, 14 Next Day Early AM. Order samples also show `"FREE UPS Ground" / "03f"`.
- `POST /addressvalidation` returns `isValidAddress`, `isResidential`, `exactMatch`, or `ambiguous_address` with `Candidates[]`. Only use `bypass_address_validation` when validation loops on the same address.
- Group shipping: several sets of an identical job to one address. Allowed only where `can_group_ship` is true; the order route enforces this (the quote route doesn't).

## 5. Files and preflight
- `POST /files` with `{path:[url|ftp…], preflight:true, width, height, bleed, safe}`. 4over pulls the file from our URL, so use a long-lived signed URL.
- Each file returns `file_uuid` and `uri`. With preflight on, it also returns:
  - `status`: success, warning or fail
  - `pdf_uuid`, `preview_uuid` and `preview_uri` (a raster preview)
  - box dimensions
  - `message` codes: 101 fonts / 102 under 250 dpi / 103 RGB / 104 Pantone / 105 overprint / 106 empty page / 107 multipage / 108 transparency / 109 ink over 390% / 110 named font not embedded / 501 download failed / 502 encrypted / 500 internal
- `GET /files`, `GET /files/{uuid}` (binary), `DELETE /files/{uuid}`.
- `POST /requirements/products` with `{products:[{product_uuid, option_uuids[]}]}` returns the file reasons each product needs:
  - fr / bk = front / back
  - fm / bm = front / back mask
  - ffm / bfm = front / back foil mask
  - cm = cut mask
  - in / out
  - l1–l3 = lenticular
  - cvr = cover
  - multipagepdf
- Agreement file spec: flattened PDF, CMYK, no embedded colour profile, 300 dpi at 100%.

## 6. Orders
- `POST /orders` top level: `order_id` (ours, required), `is_test_order`, `display_breakdown_prices` (job, order or all), `coupon_code` (one per order), `skip_conformation` (true = no preview email), `jobs[]`, `payment{profile_token}`.
- Job fields:
  - Product and options: `product_uuid`, `runsize_uuid`, `colorspec_uuid`, `turnaroundtime_uuid` (if omitted, the shortest free turnaround), `option_uuids[]` (required, may be empty).
  - Files: `sets`, `skip_files`, `files:{set_001:{job_name, files:{fr, bk, …}}}`, where each file is a file_uuid or URL.
  - Shipping: `dropship`, `ship_to{company|first+last, email, phone, address, address2, city, state, zipcode, country}`, `ship_from{…}` (required when dropship is true; this is the blind return address), `shipper{shipping_method, shipping_code}`, `ship_from_facility` (leave blank).
- Response: `order_status` is Success, Warning or Fail.
  - `job_ids{ "X…-001": {customer_job_id, status, messages} }` and `errors[]` (jobs to fix and resend).
  - `payment_response` and `job_cost_breakdown` (product / option / turnaround / tax / shipping / postage).
- **Payment:** `GET /paymentprofiles` lists stored cards (`profile_token`, last four, type).
  - Cards must be added on 4over.com after the keys are generated. Older cards don't sync; re-add them.
  - Leave `requested_amount` out (4over computes it). If it's present with 0 or null, the order fails.
  - Error "You must post a payment at the time of order" means a missing or invalid payment profile.
- `GET /orders/{job_id}/status`: status history, newest first, with about 95 status UUIDs. See section 7.
- `GET /orders/{job_id}/tracking` returns `{tracking}` (one number).
- `DELETE /orders/{job_id}`: cancel, only before "Batch Imposition". Returns true or "Job has progressed too far for cancellation".
- `POST /jobs/{job_id}/files` with `{files:[{fr, bk}]}` attaches files to a job sent with `skip_files`.
- Also available, not needed for v1: Organizations (read-only), Users, Logins, Addresses, EDDM (route groups, carrier routes, USPS search, delivery date, iframe), and Direct Mail (address validation, presort, order).

## 7. Status groups we care about (map to our order states)
- **Accepted:** New, Order Pending, Pre-Flighting, Batch Prep.
- **Last cancel point:** Batch Imposition.
- **Production:** Plated, On Press, Post-Press, UV Coating, Silk Coating, Cutting, Finishing, Foiling, Bindery, Packaging.
- **Shipped:** Complete: Shipped (then pull tracking), Shipment Delivery Confirmed, Delivered, Picked Up.
- **Needs us (alert at once):**
  - Awaiting Artwork
  - Awaiting Preview Approval
  - On Hold: Contact Processing / Contact Accounting / Awaiting Revised Upload / Contact Imposition / Awaiting Proof Approval / Troubleshooting Review / Awaiting Reprint Upload
  - Awaiting New Files, Delivery Rejected
- **Reprint and claims lifecycle (there's no API to file a claim; it's started with 4over customer service):**
  - In Troubleshooting, then Assigned to Troubleshooter, then Awaiting Customer Response / Awaiting Samples / Received Samples
  - Then one of: Sent to Reprint, Complete: Reprint / QC Reprint, Cost Split With Customer, Discount Applied, Coupon Given, or Denied (no reprint, discount or coupon)
- **Ended:** Canceled, Complete: Discarded.

## 8. Agreement constraints that shape the build
- Use only for placing orders into our 4over trade account from our e-commerce front end. No re-licensing.
- PII sent is limited to product details, contact, ship-to and front-end info. Never send card data.
- Confidentiality: the agreement, the docs and 4over's non-public data (our prices) stay internal. This matches our firewall.
- California law, LA courts. Organization is read-only; one customer_id per org.
