# Override · 2 Nov 2026 · Partial tracking never marks the whole order shipped

Source: Austin (Cowork chat, PP-2026-0915 Palram, 2 Nov 2026).

- Orders can ship in several parcels (several vendors, several addresses, one line split across parcels). Each parcel gets its own tracking on the order. Recording one parcel must never move the order to Shipped/complete.
- Until SHIP-SPLIT-1 is published: never write tracking into `orders.tracking_number` on a multi-item order (its trigger auto-ships the order). Add a row to `shipments` instead (label, carrier, tracking, ETA, status) and link the covered line item via `order_items.shipment_id`. Parcels without tracking yet go in as `status='pending'` with an ETA. Result is `partially_shipped` / `partially_delivered`, which is correct.
- After SHIP-SPLIT-1: use the order page "Add shipment" form or the `order.add_shipment` action (item + quantity picker).
- Blind-ship vendor orders: check the vendor's tracking page shows Print Peppermint as sender before sharing tracking with the client.
- Dev ticket: `claude/orders/split-shipments/lovable-prompt-SHIP-SPLIT-1.md`.
