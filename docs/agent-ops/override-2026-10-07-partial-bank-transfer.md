# Override 2026-10-07 (Austin, Cowork): partial bank transfer → convert, proof now, collect the balance

Case: QR-2026-1182 Noa @ NDC Studios (client Northstar NV), 35 stainless NFC cards, €880 net reverse charge. Northstar wired €800 (not €880) on 5 Oct to the Berliner Sparkasse account, ref QR-2026-1182.

Austin: "They did pay, I see the 800, but ask them why they didn't pay everything. Yes, please start proofing and please … convert it to an order too. Since they paid, you can mark it as paid offline, but make sure you collect the other 80 euros." / "The Sparkasse is fine."

Austin, later 7 Oct: "Make sure that Noah's transfer is shown in our revenue for the day or for yesterday … Send them an amendment invoice. Make sure they pay it. Tell them they can pay it on a card. You don't have to wait for another bank transfer for €80."

## Rule
1. **A short bank transfer that Austin has confirmed landed is enough to start.** Convert the quote (`mark_quote_paid_offline`, as Austin), record the amount actually received, and start the proof at once. Order total stays the quoted total.
2. **Track the gap as a balance:** `orders.balance_amount_cents` = shortfall, `balance_status='pending'`. Ask the customer once, kindly, why it came through short.
3. **Collect the shortfall by card, right away. Don't wait for a second bank transfer** (Austin 7 Oct). Use the existing balance flow, NOT `order.amend` (an amendment adds to `total_amended` and would inflate the invoice total):
   - Set `orders.deposit_enabled = true` and leave `deposit_amount_cents` NULL (with a deposit amount set, `order_is_paid` flips to false and the order drops out of the paid workflow). Needs `set_config('request.jwt.claims','{"role":"service_role"}',false)` first.
   - Send the public link `https://www.printpeppermint.com/pay/balance?id=<order_id>` in a normal `order.post_message` (charges `orders.currency`, no VAT line, forwardable, no login). Say: if they already sent it by transfer, ignore; if both arrive we refund one.
   - On payment the webhook sets `balance_status='paid'`. The new ledger row has `amount_usd = NULL` for non-USD: set it by hand (ECB rate of the payment day). Then send the final invoice for the full total.
4. **Revenue date for an offline payment = the day it landed in the bank** (`financial_transactions.transaction_date` + `occurred_at`), not the day the customer sent it. Revenue screens read `admin_monthly_revenue` (Berlin months, `coalesce(occurred_at, transaction_date)`, `amount_usd`); Financials lists by `transaction_date`.
5. **EUR orders:** set `currency='EUR'`, `fx_rate_used` (ECB rate of the payment date, EUR per USD) and `total_amount_usd` by hand. The insert trigger only fills USD for USD orders. Set the payment row `currency='eur'`, `amount_usd`.
6. **Only Austin confirms a bank receipt** (agents can't see the bank). Until he does, it stays an Ask; never tell a customer money arrived on their slip alone.
7. **Euro transfers to Berliner Sparkasse are fine.** (Idea for Austin, not a rule yet: open the EUR balance in Wise and put that IBAN on proformas so EU payers have one obvious account.)

## Worked example
PP-2026-0777 (order 1447b719), created 2026-10-07 07:44 UTC: offline payment €800 (wire_international), total €880, balance €80 pending, fx 0.887390 (ECB 6 Oct 1.1269), fulfillment_origin de_eu, DHL Express Berlin → NDC Studios Antwerp. Customer message edb7f6bf (asked why short). Ask 948f5aab closed.
- Why short (Noa, 07:47 UTC): Northstar misread the proforma amount. Not a bank fee, not shipping (DHL €25 is inside the €880).
- ~08:35 UTC (Cowork): €800 ledger row fabf9cba re-dated to 6 Oct (shows in October revenue, $901.52). `deposit_enabled=true`; balance card link sent to Noa (cmd d91e876c, msg 75d9965b). Handoff inbox note d2e53faa to orders-autopilot (fx backfill on payment, final invoice, refund if double-paid, mockup PNGs still unopened).

## Known gaps (for a Lovable fix later)
- Balance/amendment Stripe payments in EUR write `amount_usd = NULL`, so they drop out of revenue until backfilled.
- Financials shows EUR rows with a `$` sign (formatCents ignores currency).
- `order-balance-pay` line description says "deposit order" when `project_name` is empty.
