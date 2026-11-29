# Override · 2026-11-01 · Every refund on the order in admin; agents may change order status

Source: Austin, Cowork chat, Sun 1 Nov 2026 (verbatim): "all refunds and partial refunds need to be shown in our order admin panel as we will use this data later to do taxes and check monthly profit n loss" · "why cant agents change order status, they should be able to I think". Fold into `standing-overrides.md` on the next board run.

## Rules
1. **Every refund and partial refund is recorded on its order** (the `refunds` table, mirrored 1:1 in `financial_transactions` by stripe_refund_id) with amount, reason, who and the Stripe id, whether it was issued by an agent, by staff in our admin, or directly in the Stripe dashboard. This is the data for taxes and monthly P&L, so the totals must equal Stripe.
2. **Before any refund:** check Stripe (refunds by payment intent) AND our `refunds` table for that order, so nothing is refunded twice. Note what you found in the internal order note.
3. **Agents may change order status** through the Ops Bus action `order.set_status` (being built: ORDER-STATUS-ACTION-1), within its policy: normal-flow moves allowed; `cancelled` only when fully refunded or Austin-approved; shipped needs tracking; never reopen cancelled orders or touch money fields; a reason is always required. Until it ships, agents post the status change for Francis.
4. When a refund is issued on a thread a teammate owns, the customer still hears about it promptly: post it (or queue it) on the thread and tell the owner, rather than waiting for the owner's next reply.

## State 1 Nov (Cowork)
- Stripe: 33 refunds since 1 Mar 2026 = $6,704.89. `financial_transactions` has all 33 (3 without stripe_refund_id). `refunds` has 26 = $4,707.60; 7 missing ($1,997.29: PP-2026-0002 $282, PP-0358 $63.21, PP-0367 $28 + $64.08, PP-0387 $55, PP-0384 $1,470, PP-0595 $35).
- REFUND-LEDGER-1 sent to Lovable (umsg_01m6av9qwjegcv4qashhnfyqaf): backfill, Stripe refund webhooks + nightly reconcile, "Payments & refunds" block with Net received on the order page, refund badge on the list, monthly gross/refunds/net + CSV.
- ORDER-STATUS-ACTION-1 sent (umsg_01m6av9zzce7yaykcsgw83haww); first use: cancel PP-2026-0589 (fully refunded 29 Sep).
- The four refunds Austin approved 31 Oct/1 Nov are each exactly once in Stripe and on the order: PP-0945 Brandey $59.50, PP-0595 Ken $47.50, PP-0685 Pearce $390 (Francis, 28 Oct), PP-0589 Heather $485 (Austin, 29 Sep).
