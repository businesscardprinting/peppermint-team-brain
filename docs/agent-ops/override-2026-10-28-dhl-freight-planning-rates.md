# Override 2026-10-28 · DHL Express inbound freight planning rates in every quote

Austin, 28 Oct 2026 (Cowork, after the per-kg benchmark): "Please make sure this knowledge is reflected in all our quoting… in our quoting engines wherever they are, here or on our site."

Evidence: `claude/pricing/dhl-express-per-kg-benchmark-2026-10.md`.
- 2024 waybills: $8.67/kg.
- Oct 2026 Hank effective: $12.01/kg (median $11.70).
- Boxes under 10 kg: $11–19/kg.

Applies to Quote Autopilot, Quote Closer, Estimating, the RFQ listener and Desk, Bob (staff assistant), Studio/instant estimates, every Cowork chat, and the site code (FREIGHT-RATE-1).

## The rates (China/Asia → US hub, DHL Express)
| Case | Planning rate | Minimum |
|---|---|---|
| Cards and flat paper, consolidated in a vendor group box (Hank default) | **$12/kg** | **$15 per order** |
| Single-order box under 10 kg, or direct from the vendor / to the customer | **$15/kg** | **$25 per shipment** |
| Heavy single job, 30 kg+, consolidated | $11/kg | $15 |
| Bulky (boxes, packaging, folders, rigid) | chargeable weight = max(actual, L×W×H cm ÷ 5000) × $12 | $25, or the vendor's own DHL quote, whichever is higher |

## How to apply
1. **Real numbers first.** The cost book (`cost_observations.inbound_freight_cents`) already carries Hank's billed freight per order. When the best-match rows have freight, use it. The planning rate fills gaps:
   - a vendor quote with no freight (EXW/FOB, or "check freight yourselves");
   - a row with 0 or null freight;
   - a new product family;
   - any estimate built from weight.
2. **Weight:** use `estimate_ship_weight()` (lb → kg ÷ 2.2046) or the vendor's stated gross weight. If the two disagree, take the higher one (Jinlicai's "25 kg" looked light).
3. **Sanity check:** when a vendor's stated freight works out under **$8/kg** on a box over 5 kg, use the planning rate and flag it as "vendor freight looks light".
4. **Freight is not marked up on heavy items** (pocket folders, metal, large format, boxes): production × markup, plus freight passed through at cost (MASTER QUOTING V6). On cards it stays inside landed: production + freight + $30.
5. **Duty is separate.**
   - China-printed cards that aren't DDP: 7.5% + 12.5% = 20% of goods.
   - Korea: 12.5%.
   - DHL duty processing: max($17.50, 2%).
   - Never fold duty into the per-kg rate.
6. **Smart cards (NFC/PVC/metal):** keep their own vendor DDP tables (`inbound_freight_rates`) and the consolidated rate in `estimate_smart_card` (currently $16.50/kg, derived). That rate is higher than this benchmark, so it stays. Never lower an existing higher freight assumption to these rates; they are a floor for "enough", not a target.
7. **Firewall:** freight, DHL, weights and routes never appear in anything customer-facing.
8. **Review:** re-run the benchmark when Hank sends the real DHL invoices (asked 5 Oct, thread 1a10a12289015742), or quarterly. Rates live in the DB (`inbound_freight_planning`, FREIGHT-RATE-1). Changing them is Austin's call (pricing rule).
