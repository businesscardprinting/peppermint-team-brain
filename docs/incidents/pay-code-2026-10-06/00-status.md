# Incident: payer asked for a text code at checkout (QR-2026-1203, Isabella Jaramillo @ USNDA) + payment pings

**Opened:** 6 Oct 2026 ~20:00 Berlin, Cowork. **Severity:** P1 (a $2,150 payment blocked). Rule: `claude/agent-ops/override-2026-10-06-public-pay-no-codes.md`.

## 6 Oct summary (condensed 7 Oct)
- Root cause: Stripe Link sent a one-time code to Isabella's phone because her email was locked on the Checkout page while her boss Mina paid. Our site asked for nothing.
- Fixed: NOUN-1 (Stripe line says "1,000 bookmarks", `a078a2ae`), PAYER-OPEN-1 (open email on shareable pay links). Both published 18:48 6 Oct.
- Link usage: ~55% of payers use Link → recommendation **keep Link on** (Austin decides; off = Stripe Dashboard → Settings → Payment methods → Default → Link).
- Comms: quote-thread email 18:14 UTC (agent_commands `59db5fde`), Gmail backups `1a112732ee78bed3` and `1a11282457331f81` (forwardable pay link for Mina), internal note `8eab1fca`.
- Open: Mina's email from Isabella (also check Google Voice `[phone removed]`); QR-1203 ($2,150) still unpaid as of 7 Oct; Lovable Auth OTP length setting unverified.
- PAY-PING-1 (`umsg_01m496s5…`, commit `1bcbd989`, live 6 Oct): one idempotent Telegram ping per payment, `payment_alerts` log. It missed the Checkout-invoice case below.

## 7 Oct: double pings and double ledger rows (Austin: "it's coming through twice", Cowork)
- **Nobody was charged twice.** PP-2026-0779 (Dr. Ayub @ TRED, QR-2026-1201, $1,575): 1 order, 1 PaymentIntent `pi_3UNzjp…`, 1 charge `ch_3UNzjp…`.
- **Cause:** Checkout's own invoice (`invoice_creation` on) fires `invoice.paid` ~6 s before `checkout.session.completed`. Under Stripe API `2025-08-27.basil` the invoice no longer carries `payment_intent`, so `pingForInvoice` keyed the ping on `in_…` (session pings on `pi_…`) and `handleInvoicePaid` wrote a second ledger row `inv:in_…`. Every Checkout payment since 4 Oct pinged twice and **counted twice in revenue**.
- **Cleanup done 18:50 UTC:** 18 mirror rows ($8,582.50, 4–7 Oct) set `status='failed'`, `failed_reason` = `duplicate: Stripe checkout invoice mirror of <ch/py>` (revert: status back to `cleared`). All 9 linked orders still `is_paid`. Revenue screens for Oct now read correctly.
- **PAY-PING-2** sent ~18:52 UTC (`umsg_01m4bv2x44fcga2yzmenqwj1m0`, queued behind TRADE-2): basil invoice→PI resolver, no ping/ledger from Checkout-born invoices, DB guard on `inv:` rows, bell from the ledger so offline/check/wire/balance/amendment/$8 sample packs all ring once, labels + "Today: $X · N payments" line. Prompt `claude/checkout/lovable-prompt-PAY-PING-2.md`. Rule `claude/agent-ops/override-2026-10-07-payment-bell-everywhere.md`.
- **Channel (my recommendation, Austin decides):** keep Telegram (phone + Telegram Desktop, founder-only chat). A PWA push app is the fallback only if Telegram ever falls short.
- **Next:** read PAY-PING-2 report; check the test ping; re-run the `inv:` duplicate query after deploy (must be 0).

### Check-in 20:50 UTC
- PAY-PING-2 still **queued** in Lovable (position 4 behind TRADE-2 and others); not started.
- 3 more payments double-pinged meanwhile (PP-2026-0780 $121, PP-2026-0781 $3,221.25, PP-2026-0782 $105). Their 3 mirror ledger rows neutralised the same way → `inv:` cleared rows = 0.
- **Stopgap live in the DB (reversible, tested in a rolled-back block):**
  - `zz_stopgap_pay_ping_2` on `payment_alerts` (BEFORE INSERT): drops any claim keyed `in_…`, so the invoice mirror no longer pings; the `pi_…` ping with the order number still fires. Side effect until PAY-PING-2: a truly standalone Stripe invoice won't ping (still lands in the ledger).
  - `zz_stopgap_pay_ping_2_ledger` on `financial_transactions` (BEFORE INSERT): an `inv:` row with a `ch_`/`py_` row of the same amount + currency within 3 min (either order) is marked `failed` / `duplicate: …`.
  - Rollback: `drop trigger zz_stopgap_pay_ping_2 on payment_alerts; drop trigger zz_stopgap_pay_ping_2_ledger on financial_transactions;` then drop both `zz_stopgap_pay_ping_2_*` functions. **PAY-PING-2 must drop both when it ships** (its test 4 will fail while they exist).
- Next: watch the next Checkout payment (one ping, one ledger row); read PAY-PING-2's report when it runs.
