# Override 2026-10-07 (Austin, Cowork): the payment bell rings for every payment, once

Austin: "every time a payment happens, anywhere on the site, we need to be ringing the bell. So if it's an $8 sample pack, if it's an amendment invoice, if it's a check cleared or an offline payment or whatever it is, we need to get the dopamine hit on the phone and on the desktop."

## Rule
1. **Every money-in event rings exactly once:** cart (incl. $8 sample packs), quote links, portal quotes, balances, amendments, staff payment links, standalone Stripe invoices, async methods once settled, and offline money (bank transfer, wire, check, cash) when it is recorded as received/cleared. A check logged `awaiting_clearance` gets a quiet "clearing" line; the 💰 comes when it clears.
2. **One payment = one ping = one ledger row.** Key on the Stripe PaymentIntent whenever one exists. Checkout's auto-created invoice is never a second payment.
3. **Channel: Telegram, Austin's own chat** (phone + Telegram Desktop). Staff are not added to it. Staff keep the in-admin bell.
4. Refunds, failed rows, reprint adjustments and test orders never ring.
5. If the bell double-rings again: check `payment_alerts` for two keys on one PI and `financial_transactions` for `inv:` rows that mirror a `ch_`/`py_` row; neutralise duplicates with `status='failed'` + `failed_reason='duplicate: …'`, never delete.

Build: PAY-PING-2 (`claude/checkout/lovable-prompt-PAY-PING-2.md`). Incident: `claude/incidents/pay-code-2026-10-06/00-status.md`.
