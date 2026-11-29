# Override 2026-10-18 (Austin, Cowork): PO / Net-terms customers → start the order on confirmation

Case: Royal Lahaina Resort (Eric Pali / Rhea Garcia), PO P10430000014352, Net 30, pays by paper check. QR-2026-1487 → **PP-2026-0857**.

Austin: "we need to say the customer's confirmed … it basically pushes this quote into an order object in our system, books the revenue for the month, and tentatively shows it as paid. It also has this kind of accounts receivable reminder … double-check that the paper check was received and then deposited either in our Prosperity account or in our Wise account."

## Rule
1. **A customer PO (or written confirmation on invoice terms) is enough to start.** Convert the quote to an order, put it in proofing, and don't hold production for the check. Proofing and vendor prep start right away.
2. **Record it as a payment awaiting clearance:** `mark_quote_paid_offline` with method = expected method (usually `check`), reference "PO <no> · Net <n> · payment to follow", payment_date = confirmation day (revenue month), `hold_for_clearance=true`, `production_hold=false`, `expected_clearance_date` = invoice date + terms. Set `orders.po_number`. Make sure `amount_usd` is filled (until TERMS-ORDER-1 ships it was NULL and dropped out of revenue). Revenue then shows in that month as "pending clearance".
3. **AR reminder, not customer chasing:** an AR case paused to the due date (kind `terms_receivable` once TERMS-ORDER-1 ships; until then `manual`). On the due date Austin checks that it landed in **Prosperity or Wise**, matching by check number and payer, not amount. Never email the customer for payment or send a pay link before Austin says so.
4. **Only Austin confirms the money landed** (agents can't see the bank). Then mark the payment cleared.
5. Open question for Austin (not a rule yet): put the Wise USD account on proformas instead of Prosperity, so incoming transfers are easier to spot.

## Worked example
PP-2026-0857 (order cf749a5f), created 18 Oct ~04:45 UTC:
- **Order:** 2,500 notecards $1,245 + 3,000 key card sleeves $1,765 = $3,010, PO saved.
- **Payment:** row `4bb79d78`, awaiting_clearance, expected 17 Nov; amount_usd fixed by hand.
- **AR:** case `548f71df`, paused to 17 Nov 16:00 UTC.
- **Handoff:** Orders Autopilot note `4254f5ce`.
- **Francis:** emailed (Gmail thread `1a14d3b2dba85e8f`).

## Why staff couldn't do it
`MarkAsPaidButton` renders only for quoted / payment_pending / approved quotes. Invoice quotes built by staff stay `new`. Fixed in TERMS-ORDER-1 (`umsg_01m56nbmhyf2pvmgfm9n3pfgqd`): "Convert to order" on any open quote, with a "pays on terms (PO)" path. Needs Austin's publish.
