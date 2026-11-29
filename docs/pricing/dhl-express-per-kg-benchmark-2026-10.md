# DHL Express inbound freight: per-kg benchmark (28 Oct 2026, Cowork, Austin asked)

Purpose: the planning rate for China → US hub (Handy, MI) DHL Express in landed-cost quotes. Internal only (firewall).

## Status (28 Oct, ~10:40 UTC)
- **Austin approved the rates for all quoting.** Rule: `claude/agent-ops/override-2026-10-28-dhl-freight-planning-rates.md`.
- **Shipped:**
  - `curation_knowledge` row `ffbc5f04` (austin_stated).
  - `cost-book-lookup.md` freight section.
  - Bob canon seed `pricing-method`.
  - Project memory `quoting.md`.
  - `peppermint-quote-builder` skill v1.1.0 (proposed; Austin saves it from the card).
- **Pending:** FREIGHT-RATE-1 on the site (`umsg_01m610qneefywvzbc5nh6rbxhr`, queued). After the build, read the reply: grep inventory, migration applied or parked, ladder check. Then Austin publishes.
- **Next step:** chase Hank for the real DHL invoices, re-run this benchmark when they arrive, and later move to a rolling median from `vendor_shipment_cartons` + invoice freight.

## Data
**A. 2024 Hank monthly sheets (Drive: "Hank April/May/Aug/September 2024"): real waybill weight + freight, 16 DHL shipments to the US hub, 504.5 kg, $4,376**
- Weighted **$8.67/kg**, median $8.44. Boxes ≥10 kg: $7.33–11.57/kg (weighted $8.59). Boxes <10 kg: $11–19/kg.
- Two Hawaii direct shipments: $7.36/kg (50 kg) and $12.25/kg (68 kg).
- June/July 2024 sheets have freight but no weights (excluded). FedEx parcels to Berlin excluded.

**B. Oct 2026: Hank's per-order freight (`cost_observations.inbound_freight_cents`) against carton weights from his Shipping List sheet. 9 cartons/boxes, 179 kg, $2,150**
- Weighted **$12.01/kg**, median $11.70, range $7.35–15.78.
- Reprints ride free in these boxes (no freight line), so this is the effective rate we pay.
- PP-0557 ($565 for ~35.8 kg, $15.8/kg) is the high outlier. Weight is taken from its reprint RPP-0557.
- Caveat: these are Hank's billed allocations, not DHL invoices. The original DHL bills asked for on 5 Oct (thread 1a10a12289015742) have not arrived.

**C. Other Asian vendors (quotes, not bills)**
- Jinlicai (CN): ¥2,000 for ~25 kg, about $12/kg (estimate).
- L-BON (KR), DDP: $65 / $81 / $111 for ~1 / 2 / 4 kg, i.e. $28–65/kg. Minimum-charge territory.
- Korea Express Easy list: $36 / $24 / $21 per kg at 5 / 10 / 20 kg.

## Read
- Hank's 2026 effective rate is about **+38% vs 2024 actual waybills** ($12.0 vs $8.7/kg). Possible causes: DHL rate and fuel increases, duty folded in, or margin on freight. Only the actual DHL bills can tell which.
- There is a per-order floor: the smallest card jobs carry $15 freight no matter how light they are.
- Volumetric weight (L×W×H cm / 5000) governs bulky items such as boxes and packaging; Hank's 450 mailer boxes were quoted at $2,390 by DHL. Card cartons are close to their actual weight (a 55×43×39 carton = 18.4 kg volumetric vs 22.3 kg actual).
- Not included: import duty on China-printed cards (7.5% + 12.5% = 20% of goods, if not DDP) and DHL's duty-processing fee (greater of $17.50 or 2%).

## Planning rates (approved 28 Oct)
- Cards and flat paper, consolidated in a Hank group box: **$12/kg**, minimum **$15/order**.
- Single-order boxes under 10 kg, or a direct ship: **$15/kg**, minimum $25.
- Heavy single jobs (30 kg+, consolidated): $11/kg.
- Bulky or packaging items: use the volumetric weight × $12, or get the vendor's DHL quote.
- $12 sits just above the 2026 median ($11.70) and well above 2024 ($8.67). The per-order minimums carry the buffer on small jobs.
