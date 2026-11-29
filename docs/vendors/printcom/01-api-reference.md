# Print.com API — engineering reference (verified live 17 Oct 2026)

Source: every page of developer.print.com mirrored in `api-docs/` (58 pages, markdown + OpenAPI blocks). Numbers below were checked against the live API with Print Peppermint's own key on 17 Oct 2026.

## Access
- Base: `https://api.print.com` (live). Staging: `https://api.stg.print.com` (separate account; request from joris.peters@print.com).
- Auth header: `Authorization: PrintApiKey <key>` (a `Bearer <key>` header returns 401). Keys are made at app.print.com/account. Alternative: `POST /login` with username/password returns a JWT valid 168 h.
- Docs recommend a dedicated API user (e.g. api@…) so password resets don't break the connection and API orders are identifiable.
- Language: `Accept-Language: de-DE | da-DK | en-EN | es-ES | fr-FR | it_IT | nl-NL` localizes product/option names.
- Lovable secret name: `PRINTCOM_API_KEY`. Never commit the key to this repo.

## Account facts (17 Oct 2026)
- 7 past orders on info@printpeppermint.com (business cards, stickers, tape, LED frame, lookbooks). Region `de`.
- Payment method `psp` = pay each order through a payment link. API orders will sit in `WAITINGFORPAYMENT` until paid unless Print.com grants invoice terms or direct debit.
- Billing address: Berlin, no VAT number, so 19% German VAT is added to every order.
- Default sender on past orders: Austin Terrill, Frankenstrasse 4, 10781 Berlin.
- An account discount is already applied (about 8% on luxe cards: `discountPercentage` in price responses).

## Catalog
- `GET /products` → 1,039 active products (`sku`, titles, dates). No paging needed.
- `GET /products/{sku}?view=reseller` → `properties[]` (slug, title, locked, required, options[]), `propertyGroups`, `excludes` (invalid combinations), `warnings`, `maxDesigns`, `bleed`, `hsCode`, `category[]` (3-level path), `hasAccessories`.
  - Locked properties are set automatically and can be omitted. Properties in the `hidden` group can be hidden from customers.
  - `excludes` is an array of groups; a config is invalid if it matches every property list in one group. Validate before pricing or the API returns 400 "excluded configuration was provided".
  - `copies` either lists fixed run sizes or is free-range (the price call errors "does not match any range set" when out of range).
- `GET /changelog` → commits with `mutations[]`. Use it for delta sync instead of re-pulling all 1,039 products.
- `GET /accessories/{sku}`, `POST /products/{sku}/workfile` (die-lines/overlays per config), `POST /printjob` template generation (platform API).
- Category tops: gifts/merch 290, clothing/textile 171, indoor/interior 135, paper-print 105, packaging-bags 105, outdoor 101, material samples 95, stickers 17.

## Price
- `POST /products/{sku}/price` body `{sku, options:{…}, deliveryPromise:0}` → `prices.salesPrice` (net, ex VAT, after account discount), `normalPrice`, `urgencyPrice`, `deliveryPromisePrice` (insured), `deliveryPromisePremiumPrice`, `currency` EUR, plus `supplierId`.
- Platform API (`platform.print.com`): `/products/batch/prices` and `/products/batch/prices-per-country` (one price per production country, any currency). Use these for the weekly price mirror.
- `options.urgency`: `standard | moderate | quick | urgent`. On luxe cards urgency did not change dates; on standard cards `urgent` added €10.58 and pulled delivery forward by one business day.

## Shipping
- `GET /shipping/shippable-countries` → 30: all EU-27 plus CH, GB, MC (no Norway, no US). Includes national holidays.
- `POST /shipping/shipping-possibilities` body `{item:{sku, options, shipments:[{address, copies, price:0}], deliveryPromise}, address:{country, postcode}, numberOfDays}` → per delivery date: carrier method, `price.cost`, `price.urgency`, `pickupDate`, `transitDuration`, `reliability`; plus `supplierLocation` (production site).
- Carrier codes: DHL (DHG_*), UPS (UPS_STANDARD/SAVER/EXPRESS), DPD, PostNL, FedEx, Chronopost, pallet options (`reference/active-carriers.md`).
- Combined shipments (same sender + address + carrier + date + site, under 15 kg) get an automatic discount. Multi-address delivery on one item is supported.

## Orders
- `POST /orders`: `items[]` each with `sku`, `options`, `fileUrl` (or `designs[]` for multi-design), `fileOptions {isProduction, autoscale}`, `approveDesign` (true = skip their studio approval), `senderAddress` (+ `stickySlipImageUrl` logo for the packing slip), `shipments[] {address, copies, method, deliveryDate, shippingLabelUrl}`, `deliveryPromise`. Root: `billingAddress` (invoice goes to its email), `poNumber`, `customerReference`, `deDuplicationId` (idempotency), `webhookUrl`.
- Header `pdc-request-source` names the calling app.
- `GET /orders`, `GET /orders/{orderNumber}`, `?fields=item.trackingUrl` for tracking; `PUT /orders/{orderNumber}` updates the reference only.
- Webhook (`webhookUrl` on the order): three events (order placed, ACCEPTEDBYSUPPLIER, SHIPPED), payload `{event_type, payload:{order_item_id, status, order_number}}`.
- Statuses: DRAFT, WAITINGFORPAYMENT, ORDERRECEIVED, DESIGNADDED, DESIGNWARNING, DESIGNREJECTED, MANUALCHECK, DESIGNCONFIRMED, READYFORPRODUCTION, SENTTOSUPPLIER, ACCEPTEDBYSUPPLIER, PREPAREDFORPRINT, PRINTED, CUT, FINISHED, PACKED, SHIPPED, INTRANSIT, DELIVERED, CANCELEDBYUSER, CANCELEDBYSUPPLIER, REJECTEDBYSUPPLIER.
- Reprints show as `reprintOrderItemNumber` and `reprintCreditProduct/Shipping` on items. No reprint endpoint: claims go through Print.com support.
- Invoices: `GET /accounting/invoices`, `/accounting/invoices-by-status/{open|pending|paid}`, PDF download, billing-address change.
- PDF tools (platform API): preflight with auto-fixes, preview bitmap, merge, modify (PitStop). Could pre-check customer files before submission.

## Blind (neutral) shipping
- The packing slip shows `senderAddress`, which we control per item; `stickySlipImageUrl` puts our logo on it. `shippingLabelUrl` lets us supply our own carrier label.
- Still to verify with one physical test order: outer box branding, slip layout, label sender line, and carrier notification emails.

## Live samples (17 Oct 2026, net EUR, account discount applied)
| Config | Qty | Cost |
|---|---|---|
| Luxe card 85×55, cotton 600 g, 4/0 + letterpress 1 PMS front | 50 / 100 / 150 | 218.23 / 234.44 / 258.77 |
| same, gold hot foil instead of letterpress | 50 / 100 / 150 | 235.98 / 252.19 / 276.52 |
| same letterpress + metallic gold edge | 100 / 150 | 288.18 / 316.16 |
| Cotton 900 g, letterpress front + gold foil back | 100 / 150 | 441.63 / 478.09 |
| Standard card 350 g silk, soft-touch both sides, gold foil front, 4/4 | 100 / 250 / 500 / 1000 | 72.13 / 85.72 / 116.40 / 172.95 |
| Standard card 300 g cotton white 4/4 | 100 / 250 / 500 | 65.32 / 108.59 / 184.89 |
| Layered card 750 g 3-layer, red core, soft-touch | 100 / 250 | 119.83 / 173.54 |
| Layered card 1350 g 5-layer, black core | 100 / 250 | 122.24 / 182.93 |
| Luxe flat card A6, cotton 600, letterpress | 50 / 100 / 150 | 273.56 / 322.21 / 370.85 |
| Luxe flat card 120×170, cotton linen cream, gold foil | 50 / 100 / 150 | 421.80 / 528.64 / 625.06 |

- Luxe line caps: max 150 copies, 1 design, 4/0 or 4/4 digital base, 16 hot foils, 16 edge colours. Produced in Belgium.
- Standard cards produced in the Netherlands.
- The 5 Oct test noted €159.91 for 100 cotton letterpress cards; today's equivalent config is €234.44. Either the config differed or the price moved, so the mirror must alert on cost drift.

### Shipping (luxe 100 from BE / standard 500 from NL, cheapest standard option)
| To | Luxe | Standard |
|---|---|---|
| DE Berlin | €6.75 DHL | €6.95 DHL |
| FR Paris | €11.95 | €9.14 UPS Std |
| ES Madrid | €16.63 | €17.95 |
| IT Milan | €15.86 | €18.12 |
| PT Lisbon | €16.95 | €16.95 |
| SE Stockholm | €16.95 | €14.35 |
| GB London | €14.17 | €14.17 |
| CH Zurich | €59.95 | €23.48 |

Order on Sat 17 Oct: luxe picks up Fri 23 Oct and delivers Wed 28 Oct (DE/FR/ES/PT); standard delivers Mon 26 Oct, or Fri 23 Oct with `urgent` (+€10.58).

## Tool
`tools/printcom.py` is a read-only client (products, product, price, shipping, countries, orders). It reads the key from the `PRINTCOM_API_KEY` env var and never places orders.
