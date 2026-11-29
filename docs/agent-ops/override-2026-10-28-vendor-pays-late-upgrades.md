# Override 28 Oct 2026: when a vendor's delay forces a free shipping upgrade, the vendor pays for it

Austin (28 Oct, on PP-2026-0659 Pooneh): "give her next-day air … email Hank and tell him we're going to reduce our payment on that order because we had to give her next-day air due to his delays."

Rules:
1. If a free upgrade (per `override-2026-10-28-shipping-upgrades-earned-not-guilt.md`) was needed because the vendor missed its own ship date, deduct the upgrade's label cost from the vendor's payment on that order.
2. Tell the vendor in writing (EN + 中文 for Hank) on the order's thread: the order, their ship date vs reality, the upgrade, the estimated amount, and that the final amount is the actual hub label cost, shown as a credit line on their next invoice.
3. Record it as a `vendor_credits` row: source `late_delivery_upgrade`, `needs_amount` true until the label cost is known. Record the upgrade itself in `shipping_goodwill`.
4. Only where the delay is really theirs. If we caused part of it (late files, our portal or Drive changes), say so in one line to Austin before sending.
5. Free Next Day remains Austin-only.

First case: PP-2026-0659. Upgraded to free Next Day Air, est. $55 deducted from Hank (Gmail 1a1820abbb4d0fc5). Note: we closed Drive 8 Oct and Hank acked 14 Oct, but he then missed his own 23 Oct date.
