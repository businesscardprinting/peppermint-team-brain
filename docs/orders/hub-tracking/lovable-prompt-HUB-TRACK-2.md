# HUB-TRACK-2 · Shipping-upgrade governor: who gets a free 2nd Day / Next Day, at what cost

BUILD only. Do not publish. No AI/model calls. Builds on HUB-TRACK-1 (`order_hub_eta`, `vendor_shipments`); run after it. One additive migration (06:00–12:00 UTC, else park in `.lovable/pending/hub-track-2.sql`).

## Why
We include free UPS Ground in every quote, and we told customers up front that the ship date is an estimate. Even so, we give away a lot of margin at the very end of the wait. We upgrade to 2nd Day / Next Day out of guilt, case by case, with no record of what it costs. Austin wants it managed. A free upgrade should go only to customers who really deserve it (we are clearly late, a real event date is at risk, a high-value or high-profile client, a relationship we must protect), with the cost visible before anyone clicks. Everyone else gets an honest date plus a paid upgrade offer.

## 1. Inbound ETA, simple (no paid API)
- **DHL email parser** (server-side, no AI): DHL Express notices already reach info@ ("DHL On Demand Delivery", "Sorry we missed you", delivered/exception). Use whatever Gmail ingestion we already run. Match the waybill to `vendor_shipments.tracking_number`. Set `tracking_last_status/at`. Set `exception` on "premises closed / delivery attempted / customs". Set `eta_hub` when the mail gives an "Estimated delivery" date. Set `actual_arrival` on "Delivered".
- If a `DHL_API_KEY` secret exists (free key from developer.dhl.com, Shipment Tracking – Unified), also poll in-transit boxes every 4 h. If it doesn't, the email parser alone is enough. Never sign up for anything paid.
- **Handy delivery window:** add setting `hub_receiving_cutoff_local` (default 15:00 ET) and show it on boxes. DHL's 27 Oct attempt came at 6:23 PM and the building was closed.

## 2. Transit from Handy (Clinton Twp, MI 48036)
- Table `ups_transit_from_hub(dest_zip3, ground_days, second_day_days, next_day_days)`. Seed it from any UPS transit logic we already have. Otherwise use zone rules:
  - Ground: MI/OH/IN/IL/WI/PA/NY = 1–2 business days; central = 3; mountain = 4; West Coast/AK/HI = 5.
  - 2nd Day = 2; Next Day = 1.
- Table `ups_upgrade_cost_estimate(zone, weight_band_lb, second_day_cents, next_day_cents)`. Seed it with conservative defaults and let admins edit it. Learn from real numbers: every time Francis or Handy enters a carrier rate (e.g. 2nd Day to Austin TX, small card box = $22.08, 24 Oct), store it in `shipping_rate_observations` and show the median. Use the order's own weight when known (`est_ship_weight_lb`, or its share of its carton's kg); otherwise the product default.

## 3. The judgement: `shipping_upgrade_advice(order_id)` → jsonb
Inputs:
- `order_hub_eta`
- our promise (`ship_window_end`, plus Ground transit = promised delivery)
- the customer's stated date (`in_hand_date` / `deadline_check`)
- order value
- customer lifetime spend and number of orders
- lead tier (LEAD-TIER-1 `lead_profiles`, A/B/C)
- a new `customers.relationship_flag` (none | careful | vip | high_profile, set by staff)
- channel heat (stall "mayday", 2+ channels within an hour, repeated chasers)
- whose fault (vendor past its own ETA = ours; the customer approved the proof late or asked for a date after ordering = theirs)

Output:
- `projected_delivery` per service
- `days_late_vs_promise` per service
- `upgrade_cost_estimate` per service
- `cost_pct_of_order`
- `score` 0–100 with reasons (chips)
- `recommendation`:
  - `none`: on time. Offer the paid upgrade only if they ask.
  - `offer_paid`: they're in a time bind of their own. Paid upgrade at carrier × 1.25, rounded up to $5, using the existing amendment flow.
  - `free_2nd_day`: we are ≥3 business days past promise on Ground, OR a stated event date is missed on Ground but met on 2nd Day, OR vip/high_profile/A-tier with any lateness. Only if the cost is ≤ 15% of the order value or the relationship flag is set.
  - `free_next_day`: only when a stated event date is missed even on 2nd Day and met on Next Day. **Always needs Austin.**
- A one-line customer-safe reason (firewall: never vendor, China, DHL, boxes or Handy).

Weights and thresholds live in a `shipping_upgrade_policy` settings row, editable in admin. Start with the defaults above.

## 4. Control and budget
- **Agents never give a free upgrade on their own.** They can only:
  - show the advice
  - offer a paid upgrade (amendment)
  - raise a Needs-you card "Free 2nd Day for <first name> @ <company>? est. $X, Y days late, reasons", with Approve / Paid offer instead / No
- Approve (Austin, Francis or Bailey; Next Day: Austin only):
  - sets `orders.shipping_service` with `shipping_service_source='goodwill'` through the normal staff path
  - writes a `shipping_goodwill` ledger row: order, from→to, est cost, actual cost (filled from Handy's invoice or rate entry), reasons, approved_by, created_at
- **Monthly goodwill budget** (`shipping_upgrade_policy.monthly_budget_cents`, default $300). The admin shows spend vs budget for the month. Past budget, free 2nd Day also needs Austin.
- Report on `/admin/vendor-shipments`, tab "Upgrades": this month's free upgrades, total cost, cost as a % of shipped revenue, top reasons, and the vendor that caused each lateness.

## 5. Where it shows
- Order page Box fact (HUB-TRACK-1): add "Upgrade advice" (recommendation chip + cost + one-line why + Approve button for staff).
- Bob tool `order.upgrade_advice` (read-only) and in the order context for the Orders Autopilot and live chat, so their replies follow the same rule. No more promising express on the house without an approved card.
- Handy portal: the order's current service shows prominently (it's what they ship), with "changed to 2nd Day (goodwill)" when that happens.

## 6. Seed today's case
PP-2026-0659: Austin approved free 2nd Day today (28 Oct). Create the ledger row (est from the table; actual later) and set the shipping service to `ups_2nd_day_air` with source `goodwill` through the proper staff path, if it isn't set yet.

## Don'ts
- No customer messages from this job.
- No writes to orders.status / shipped / tracking fields.
- Nothing customer-facing names a vendor, DHL, box or Handy.

## Reply with
The migration; screenshots of the order page advice for 0659 and one on-time order; the Needs-you card; the Upgrades tab; `select shipping_upgrade_advice(id) from orders where order_number in ('PP-2026-0659','PP-2026-0788','PP-2026-0731')`; and whether DHL emails are already ingested anywhere.
