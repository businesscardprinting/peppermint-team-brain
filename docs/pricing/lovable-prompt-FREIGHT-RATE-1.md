# FREIGHT-RATE-1 · One inbound-freight source of truth (DHL Express planning rates) in every quoting path

BUILD only. Do not publish. No AI/model calls, no cron, $0. One additive migration. Apply it 06:00–12:00 UTC. If you start after 11:30 UTC, park it in `.lovable/pending/freight-rate-1.sql` and tell me; I'll send "apply FREIGHT-RATE-1 migration" in the next window. Read `src/lib/vendors/AGENTS.md` first and follow it. Run the full build and fix until it passes.

## Why (Austin, 28 Oct 2026)
"Please make sure this knowledge is reflected in all our quoting… in our quoting engines wherever they are."

We benchmarked DHL Express from our China/Asia vendors to the US hub:
- 2024 real waybills: $8.67/kg.
- Oct 2026 Hank billed freight against carton weights: $12.01/kg (median $11.70).
- Boxes under 10 kg: $11–19/kg.

Today freight in our code is whatever a vendor typed, or 0 when they quoted ex-works. So some landed costs (and the price checks built on them) are too low. These planning rates fill those gaps everywhere. They never replace a real freight number we already have, and they never lower a higher assumption that already exists.

## 1. Schema (additive)
Table `inbound_freight_planning`:
- `mode` text PK, one of:
  - `consolidated`: cards/flat paper in a vendor group box
  - `direct_small`: single-order box under 10 kg, or direct shipment
  - `consolidated_heavy`: 30 kg+
  - `bulky`: boxes, folders, rigid
- `cents_per_kg` int
- `min_cents` int
- `note` text
- `updated_at`, `updated_by`

Seed:
| mode | cents_per_kg | min_cents |
|---|---|---|
| consolidated | 1200 | 1500 |
| direct_small | 1500 | 2500 |
| consolidated_heavy | 1100 | 1500 |
| bulky | 1200 | 2500 |

Settings, in the same table or in `agent_settings` (your choice, one place):
- `volumetric_divisor` = 5000
- `light_flag_cents_per_kg` = 800
- `light_flag_min_kg` = 5
- `heavy_from_kg` = 30
- `source_note` = "DHL Express benchmark 28 Oct 2026 (Austin): claude/pricing/dhl-express-per-kg-benchmark-2026-10.md"

RLS: staff read; owner-only write.

## 2. One calculator, SQL + TS
SQL function `estimate_inbound_freight(p_kg numeric, p_mode text default 'auto', p_dims_cm jsonb default null) returns jsonb`:
- **Chargeable kg** = max(p_kg, L×W×H ÷ divisor) when dims are given (`[[55,43,39], …]`, one entry per carton).
- **Mode `auto`:** `consolidated_heavy` when kg ≥ heavy_from_kg, else `consolidated`.
- **Cents** = max(min_cents, round(chargeable_kg × cents_per_kg)).
- **Returns:** `{cents, chargeable_kg, mode, cents_per_kg, min_applied, source:'planning_rate'}`.
- `security definer`, staff + service role only.

TS mirror: `src/lib/pricing/freight.ts`.
- Pure functions: `estimateInboundFreight(kg, mode, dims?, rates)` and `freightLooksLight(vendorFreightCents, kg, rates)`.
- Rates come from the table through a server function. Constants are only a fallback when the table is unreachable.

Weight: reuse the existing `estimate_ship_weight(items jsonb)` (returns lb; kg = lb ÷ 2.2046). When the vendor gives a gross weight, use the higher of the two.

Unit tests:
- 5 kg consolidated → $60
- 0.8 kg consolidated → $15 (minimum)
- 8 kg direct_small → $120
- 35 kg auto → $385 (heavy)
- one 50×40×30 cm carton at 4 kg, bulky → 12 kg chargeable → $144
- vendor $40 on 10 kg → `freightLooksLight` true
- vendor $150 on 10 kg → false

## 3. Wire it into every quoting path
First grep the repo (src + supabase/functions) for: `freight`, `landed`, `inbound_freight`, `shipping_cost`, `DEFAULT_HANDLING_CENTS`, `normaliseCost`, `recordedLandedTiers`, `cost_observations`, `estimate_price_from_history`, `estimate_ship_weight`, `ddp`, `exw`. In your reply, list every place that computes or shows a landed cost or freight, and say for each one whether you changed it and why.

Then:
- **(a) VRFQ / RFQ Desk / vendor portal** (`vendorRfq.ts` `normaliseCost` + `portalToCost`, `vendor.server.ts` `recordedLandedTiers`, RFQ Desk compare views):
  - When a tier's freight is 0 or missing and the vendor didn't mark it DDP / freight included, fill `freight_cents` from the calculator. Use the option's spec (`estimate_ship_weight` × tier qty), or the vendor's stated weight if entered.
  - Store `freight_source: 'vendor' | 'planning_estimate'` per tier and show a small "est." chip in staff views.
  - When the vendor's freight looks light (rule above), keep the vendor number in the record but use the planning number in landed. Show "vendor freight looks light" in the price check row and in `costNoteLine`.
- **(b) Every server path that builds landed from `cost_observations`:** rows with `inbound_freight_cents` 0 or null get planning freight before medians are taken. This covers any pricing hint in `agent_quote_context`, the staff assistant's estimate tool if it exists (STAFF-ASSIST-11 `estimate_price`), and the Agent Quote Desk.
  - Rows that have real freight are used as they are. Never add planning freight on top of real freight.
- **(c) Context for agents:** add a `freight_planning` block (the 4 modes, minimums, the duty reminder text, source note) to `agent_quote_context` and `agent_order_context`, and to Bob's pricing context. That way Cowork agents and Bob read the same numbers.
- **(d) Studio / instant / AI estimators:** any code that adds a freight or shipping-in line to a cost estimate uses the calculator. Customer-facing prices from public ladders are **not** changed in this job (see e).
- **(e) Public ladders, report only:** do not change any site price.
  - Add a read-only staff function `freight_rate_ladder_check()`. For China/Asia-made products whose ladder stores or can derive a landed cost, it returns the ladders where landed with planning freight would drop the multiple below the category floor (`agent_settings.markup_floors`).
  - 4over / Print.com products are domestic: skip them.
  - Put the result rows (or "no ladder stores landed") in your reply.
- **(f) Smart cards:** leave `estimate_smart_card`, `_sc_core`, `inbound_freight_rates` and `smart_card_settings` untouched. Their consolidated rate ($16.50/kg, derived) is already above this benchmark. Just confirm it in the reply.

## 4. Admin
In Settings → Pricing, add a card "Inbound freight (DHL Express)":
- the 4 rows, editable by the owner only, everyone else read-only;
- the settings;
- the source note;
- "last changed by / when".

Every edit writes a `price_change_events` row (or the existing audit pattern).

## 5. Firewall
- `freight_source`, per-kg rates, weights and DHL never reach a customer surface: public quote page, checkout, customer emails, portal, public API.
- Add a test that the public quote payload has none of these keys.

## 6. Report back
- the grep inventory (§3)
- the migration (applied or parked)
- test results
- the ladder check output
- one screenshot of the Settings card
- one RFQ Desk price-check row showing "est." freight on an ex-works tier (fixture is fine)
