# SHIP-SPLIT-1: per-item, per-quantity tracking without shipping the whole order

BUILD only, do not publish. One additive migration: apply only 06:00–12:00 UTC; outside that window park it in `.lovable/pending/ship-split-1.sql` and build the code against it.

## Why
Real case, PP-2026-0915 (Palram): one order, 4 line items, three parcels from two vendors to two addresses. The roll-ups arrived today; the two catalogue parcels (100 + 100 from ONE 200-pc line item) are still in production.
- Putting tracking in the order-level tracking field fires `orders_tracking_ships_order` → `auto_ship_order`, which marks the order shipped. Staff can't safely record the first parcel.
- The DB already has partial logic (`shipments`, `order_items.shipment_id`, `order_shipment_state`, `recompute_order_shipment_status`, status `partially_shipped` / `partially_delivered`), but:
  1. a line item can only point at ONE shipment, so 200 catalogues split 100/100 can't be represented;
  2. fee lines ("Delivery 1 · 100 catalogues to Palram", "Delivery 2 · …") are `item_role = 'main'`, so an order with delivery-fee lines can never reach "fully shipped";
  3. the admin UI does not make it obvious how to add a second/third tracking number or choose which items a parcel covers.
- Today, Cowork entered the data by SQL: shipment #1 (DPD 01415054324811, delivered, linked to the roll-up line) and #2/#3 as `pending` FedEx parcels with ETAs and no tracking. Order went to `partially_delivered`, not shipped. The build must keep this order looking right.

## What to build
1. **`shipment_items` table** (id, shipment_id → shipments, order_item_id → order_items, quantity int > 0, created_at; unique (shipment_id, order_item_id); RLS like `shipments`). Backfill one row per existing `order_items.shipment_id` (quantity = full item quantity). Keep `order_items.shipment_id` working for old code (write-through: when an item is fully covered by exactly one shipment, keep it set; otherwise null).
2. **Coverage logic**: update `order_shipment_state()` and `recompute_order_shipment_status()` to use `shipment_items` quantities. An item is covered when the sum of quantities in shipped/in_transit/delivered (or tracked) shipments ≥ item quantity. Full = every deliverable item covered. Otherwise partial. Pending shipments (no tracking, status pending) never count.
3. **Fee lines are not deliverables**: add `item_role` value `'fee'` (shipping, delivery, rush, setup lines). Exclude `'fee'` from coverage everywhere `'main'` is counted today. Backfill: open orders whose item names start with "Delivery", "Shipping", "Express shipping", "Rush" and have no artwork/image → `'fee'`. Report the list of rows changed; do not touch closed orders' status.
4. **Order-level tracking field never ships a multi-item order by itself**: in `orders_tracking_ships_order`, if the order has more than one deliverable item, create a shipment row from the order field (covering nothing) and let staff assign items; do not call `auto_ship_order`. Single-item orders keep today's behaviour.
5. **Admin order page, "Shipments" card** (desktop + 390 px):
   - List every shipment: #, label, carrier, tracking link, status chip (Pending / Shipped / In transit / Delivered), ETA or delivered date, items covered ("Roll-ups ×2", "Catalogues ×100 of 200").
   - **Add shipment** button, always visible: label, carrier, tracking (optional → Pending), ETA, ship date, address (default order address, or pick another), and an **item picker with quantities** (defaults to the remaining unshipped quantity of each deliverable item; fee lines hidden). Multiple shipments per order are normal; no "replace tracking" behaviour.
   - Before saving, show the result in words: "Order stays Partly shipped (1 of 3 parcels)" or "This completes the order → Shipped".
   - Edit tracking/status on a shipment; mark delivered.
   - Remove the separate order-level tracking input from the UI (or make it open the Add shipment form).
6. **Status wording**: `partially_shipped` / `partially_delivered` show as "Partly shipped · 1 of 3 parcels" in admin lists, queues and the customer portal.
7. **Customer portal**: show each shipment with its label, carrier, tracking link, status and ETA; pending parcels show "Tracking to follow, due ‹ETA›". Shipment `notes` stay internal. Firewall: no vendor names anywhere customer-facing.
8. **Customer email per shipment**: "Send tracking to customer" checkbox on Add/Edit shipment, default ON for tracked parcels, OFF for pending ones. One email per shipment (no "your order has shipped" for partial parcels; wording "Part of your order is on the way: ‹label›"). Never fire for orders under an agent hold. Respect blind-ship (`blind_ship_enabled`): the blind checklist gate applies per shipment, not only on the order status change.
9. **Ops Bus / agent action** `order.add_shipment` (order_id, label, carrier, tracking?, eta?, items[{order_item_id, quantity}], notify_customer bool) using the same server function, so agents and Francis use one path. Tool name must be a valid Claude tool name (no dots in the Claude-facing name, same as the BOB-400-FIX-1 rule).

## Tests (must pass)
- 4-item order (2 deliverable + 2 fee): ship item A only → partially_shipped; ship B in two halves → still partial after first half, shipped after second.
- Order-level tracking on a multi-item order → shipment created, status unchanged.
- Single-item order with order-level tracking → shipped (unchanged behaviour).
- Pending shipment without tracking → no status change.
- PP-2026-0915 after backfill: fee lines become `fee`, status stays `partially_delivered`, 3 shipments listed, roll-ups shown delivered ×2, catalogues "0 of 200 shipped".
- Blind-ship order: shipment with notify on is blocked until the blind checklist is done.

## Do NOT change
Pricing, Stripe, publish, holdover/temp/sample label logic (keep it), vendor portal, Handy portal inbound, `vendor_shipments` group-box tracking, email infrastructure beyond the one per-shipment template.

Reply with: commit, files, migration name (applied or pending), backfill counts (fee lines changed, shipment_items rows), tests, screenshots (admin Shipments card desktop + 390 px, Add shipment form with item picker, customer portal for PP-2026-0915), credits used, one-line rollback.

Run the full build and fix until it passes. BUILD only, do not publish.
