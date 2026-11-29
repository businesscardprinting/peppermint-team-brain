MARGIN-GUARD-2 · BUILD (no publish). One job, run after PRICE-BOOK-ALL-1 (it reads `vendor_a_landed`). Austin, 15 Nov 2026: "check margin at checkout" / "when a project is abnormally big or unsure, send a preliminary quote but block the buy button and force a call appointment BEFORE they can pay" / "build a way to check on-going for stuff like this to warn me or Francis or Suzanne ... to protect our running profit margin".

## Why (live data, 15 Nov)
- PP-2026-1096 sold at 0.96x of true landed. No guard fired: `margin_guard_events` has no row for its quote (QR-2026-1995), `orders.price_review_required` false, `margin_snapshot` null.
- `margin_findings` exists and has **0 rows ever**. `order_margin_v` returns **0 rows** for orders paid in the last 30 days (286 orders, $135k). `order_cost_ledger_v` has real costs for 119 of them.
- From the ledger, paid orders under 2x true landed in 30 days: PP-2026-1049 (1.32x, self-serve painted edge), 0865 (1.64x, self-serve letterpress), 0853, 0950, 0908 (pocket folders), 0967 (bags), 0857. Heavy items (folders, bags, hotel stationery) lose margin to freight; two self-serve ladders sit under the rule.

## Verify first
Read and extend: `margin_guard_events` + the quote send/resend/set_options guard, `margin_findings`, `order_margin_v`, `order_cost_ledger_v`, `agent_settings.markup_floors`, `orders.price_review_required` / `margin_snapshot` / `release_hold`, the payment gate (`order_payment_gate`, PAY-GATE-OVERRIDE-1), `quote-pay`, `stripe-webhook`, Needs you (`/admin/agents`), Today board. **No parallel tables or engines.**

## 1. One cost function
`order_best_cost(order_id)` / `quote_tier_best_cost(quote_id, option_idx, qty)` → `{landed_cents, source, confidence, priced_at}`. Precedence: approved vendor invoice / ledger actuals → partner live or cached (`vendor_a_landed`, incl. sales tax) → answered vendor quote (`vendor_quote_requests.vendor_cost` + freight) → cost book → the quote's own estimate (`confidence:'estimate'`). Landed always = print + options + freight/ground + vendor sales tax (8.25% when not returned) + $30 fixed. Fix `order_margin_v` to use it so it returns every paid order.

## 2. Quote send guard: never send a guess on the risky jobs
- The guard must run on **every** path that sends or changes prices (quote.send, resend, set_options, staff UI send, live-chat quotes). 1995 slipped through: find the path and close it.
- New field `quote_requests.checkout_mode` = `'open' | 'call_first'` (+ `checkout_mode_reason`, `unlocked_by`, `unlocked_at`).
- Set `call_first` automatically when any of:
  - (a) cost `confidence` = 'estimate' (no partner price, no vendor answer, no cost-book match) on a **non-business-card** product;
  - (b) lowest offered tier ≥ `agent_settings.call_first_min_cents` (default **$3,000**);
  - (c) heavy/bulky family (folders, boxes/packaging, bags, booklets/catalogs, large format, notebooks) **and** cost confidence below 'high'.
  Agents and staff can also set it by hand; settings live in `agent_settings` so Austin can tune them.
- Customer quote page when `call_first`: prices stay visible, the pay/checkout buttons are replaced by **"Book a quick call to confirm your specs"** (booking link with the quote number prefilled) + one line: "Projects like this get a short call with our team before checkout, so we lock the exact specs and price together." Quote-ready email uses the same CTA. `quote-pay` refuses checkout server-side while `call_first`.
- After the call: Ops Bus `quote.unlock_checkout` (staff or agent, records who/why); it re-runs the margin check first. Admin quote page shows a "Call first" chip and the unlock button.

## 3. Checkout margin check (the moment money arrives)
In the paid path (stripe-webhook / quote-pay / offline mark-paid / self-serve checkout): compute best cost vs amount paid, write `orders.margin_snapshot` `{paid_cents, landed_cents, multiple, source, confidence, floor}`.
- multiple < 1.5 → `price_review_required = true`, `release_hold = true` (reason "Margin below 1.5x"), Needs you card for Austin (first name @ company, product, paid, landed, multiple, pick = amendment per override 2026-11-15) + order internal note `🛑 HOLD … do not key`.
- 1.5 ≤ multiple < category floor (`markup_floors`, default 2.0 for this check) → amber finding, Francis's Today lane, no hold.
- confidence 'estimate' on a non-card product → `price_review_required = true` until a real cost lands; the vendor-release/keying screens show the warning and require a reason to proceed.
- Customers never see any of this.

## 4. Ongoing margin watchdog (server-side, no AI)
Daily pg_cron at 05:40 UTC (`margin-watchdog-daily`) plus on every new vendor invoice / ledger row:
- Re-check every paid, unshipped order and every order shipped in the last 45 days with the best cost now known. Upsert `margin_findings` (reason: `below_floor`, `below_1_5x`, `estimate_unverified`, `vendor_invoice_over_expected` (>15% over the cost used), `freight_over_expected`, `fulfillment_over_expected`, `selfserve_ladder_below_rule`).
- Self-serve ladders: weekly, compare every live ladder tier with current landed (incl. tax + ground + $30) and flag tiers under 2.5x. Never change a public price automatically; list them for Austin.
- Routing: red (`below_1_5x`, unverified estimate on an unkeyed order) → Needs you for **Austin** + Francis Today lane; amber → Francis Today lane; `fulfillment_over_expected` / `freight_over_expected` on fulfillment/mailing lines → a short email to **Suzanne** (fulfillment) at `agent_settings.fulfillment_contact_email` with order number, her cost line, the expected amount and the difference only. **Never** our sale price, margin or the customer's details beyond the order number.
- `/admin/margin` page: running 30-day realized multiple (revenue ÷ best landed, by month, by product family, by source quote vs self-serve), open findings with one-click actions (amend per override 2026-11-15, mark accepted with reason, open order). Mobile-friendly.
- Weekly Monday 07:10 UTC digest to Austin (email + Needs you summary): realized multiple last 7/30 days, top 5 leaks, findings opened/closed.

## 5. Backfill
Run the checkout check once over all orders paid since 16 Oct 2026 (snapshots + findings, **no holds on orders already shipped**, holds only on unkeyed orders under 1.5x). Report the list.

## Report back
Migration name(s) (outside 06:00–12:00 UTC → park in `.lovable/pending/` and say so) · which send path let QR-2026-1995 through and the fix · backfill table (order, paid, landed, multiple, source, finding) · ladder tiers under 2.5x · tests.

Cost: SQL + edge functions, **$0 AI tokens**. One new daily cron + one weekly digest (both server-side, no model calls). Lovable credits for the build only.

Run the full build and fix until it passes.
