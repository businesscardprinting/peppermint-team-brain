# Override 28 Oct 2026: group-box tracking is the source of truth for "where is my order"

Austin (28 Oct): Hank's Shipping List (which orders are in which DHL group box to Handy) gets stored in our system and queried, so order status for impatient customers can be worked out automatically. He prefers that Hank enters it in the vendor portal.

Rules for every agent:
1. "Where is my order?" on a Hank job: query `vendor_shipment_orders` → `vendor_shipments`. Once HUB-TRACK-1 is live, use `order_hub_eta(order_id)` instead.
   - Not in any box = still at the vendor. Never say "on its way" for it.
2. Hub ETA = box ship date + 2 business days, or Handy's actual_arrival. Handy dispatch is about 1 business day later, then UPS transit. Always give customers a range.
3. Firewall: customers hear "pressroom" and "our shipping department". Never mention Hank, China, DHL, waybills, boxes or Handy.
4. Before HUB-TRACK-1 is live, a new box in Hank's sheet is backfilled by SQL in the same style (`vendor_shipments.notes` carries carton details and label warnings). Never write order status or shipping fields.
5. A box with a carrier exception (missed delivery, customs hold) is a same-day item for Francis / Handy.

Status and data: `claude/orders/hub-tracking/00-status.md`.
