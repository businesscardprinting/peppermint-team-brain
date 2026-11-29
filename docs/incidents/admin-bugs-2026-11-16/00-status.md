# Admin bugs 16 Nov 2026 (reported by Austin from team WhatsApp) · status

**State 09:15 UTC: both fixes BUILT, waiting on Austin's publish. Reid priced and sent pay links.**

## 1. PP-2026-1128 "paid" at $0 (Reid Rubsamen, portal reorder)
- **Root cause:** portal Reorder on legacy **SP-4962** (2022 Shopify import, total 0, line price 0; "$429 / 500" only in product_name text). `createCustomerReorder` passed `priceOverride = src.total_amount (0)` → $0 order → checkout completed a $0 Stripe session and set payment_date. Nothing charged. Only $0 reorder in 120 days.
- **Fix REORDER-ZERO-1** (`umsg_01m7hrk1h7fndrqd1zf79f0ccb`): BUILT 09:03 UTC. Legacy $0 reorders → Reorder request quote; admin $0 clones → price review + note; checkout refuses $0 sessions; red "Unpriced reorder" chip. DB migration 0729 (`zz_reorder_zero_before/after` on orders) is ALREADY LIVE: blocks non-exempt $0 orders from entering proofing/production. Report `docs/reorder-zero-1-report.md`. Not verified: signed-in priced-reorder → Stripe browser check (no customer test session).
- **Pricing (Austin's go, 16 Nov):** Nov 2026 cost book (Hank 48pt cotton 1 PMS letterpress: 250 ≈ $195 + $25 freight), +$30 fixed +$15 ground, ~2.6x landed. 100 **$545** · 250 **$695** · 500 **$895** · 1,000 **$1,295**. 250 matches the live Custom letterpress ladder ($700).
- **Sent 09:12 UTC:** 4 order_amendments (#1–#4, choice_group `pp-2026-1128-reorder`, status sent, /pay/amendment links) + one customer message via Ops Bus (`agent_commands` 9b7e7234…, message c2ab9f2c…); email queued in email_send_log (pending, goes out with the queue).
- **When Reid pays one:** void the other 3 amendments, set order item qty + price and `orders.total_amount` to that tier, lift `release_hold` (the new $0 guard blocks production while total is 0). Note left for orders-autopilot + internal note on the order.
- Rollback for the hold: `update orders set release_hold=false, release_hold_reason=null where order_number='PP-2026-1128'`.
- Watch: customer said "cream" but the 2022 line said Lettra bright white; we promised thick cream cotton (agent reply 07:19).

## 2 + 3. "Can't reply to ticket" / photos uploaded but not in chat (same bug)
- **Root cause:** the shared language reader (`translation.server.ts`) queried nonexistent column `order_messages.sender_type`, so every customer-facing staff reply that hit that path threw before inserting; the route hid it as "action failed". The upload ran first, so each retry left another file. The 422s are intentional production/readback guards (unchanged).
- **Fix ADMIN-THREAD-FIX-1** (`umsg_01m7hrjn3afmrt15n0wtc1d2cf`): BUILT 08:54 UTC. Correct reader + local English bypass (fixes "Translation failed"); retry keeps text and reuses the upload; toast shows the real reason; 6 duplicate files marked non-current (1e867003 kept; storage untouched). 57/57 tests, money canary 6/6, 0 new schema drift. Report `docs/admin-thread-fix-1-report.md`.
- Customer Elnaz (RPP-2026-0545) was answered 07:23 UTC by an agent (Matte Gold 171M). No resend needed.

## Next
- **Austin: publish** (both builds). Then purge Cloudflare cache (toolbelt).
- After publish: Francis sends one photo reply on any order to confirm.
- Watch Reid's payment; then the cleanup steps above.
