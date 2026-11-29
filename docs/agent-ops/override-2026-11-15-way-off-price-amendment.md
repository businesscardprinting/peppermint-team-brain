# Override 2026-11-15 (Austin, Cowork, on PP-2026-1096 Evan's pocket folders): **way-off prices get an amendment invoice, never a silent loss**

"I want to make sure we send amendment invoices when the amount is really really way off like this one is ... I don't wanna eat all that loss. I'd rather refund the client their money in cases like these if they don't accept the amendment invoice."

**Supersedes** the Oct 2026 posture "if way off, requote, tell the customer the automated quote missed something, and accept losing customers who object" wherever it meant "honour the price and absorb it". Read with the 11 Nov PP-2026-0751 rule (scope added after checkout always gets an amendment).

## When it applies (paid order, price was our mistake)
Compute realized markup = paid price / true landed cost (real vendor price + vendor shipping + vendor tax + $30 fixed + ground if not in the vendor ship).
- **Under 1.5x (or a loss): "way off".** This rule. Amendment invoice, every time.
- **1.5x up to the category floor (normally 2x–2.5x):** honour the price, log it in the case file and the casebook, correct it on the reorder (Austin 3 Nov: tell them the reorder will cost more because this one was quoted low). Austin may still choose to amend; ask him in Needs you.
- At or above the floor: nothing to do.

## What the customer gets (one message, from Austin's voice, signed -Austin)
1. A real apology from Austin. Say plainly it was a mistake our AI quoting system made, and that it's on us. No vendor, cost, markup or margin words (firewall).
2. Our normal price for the job as built (3.3x true landed, rounded to a whole number) as the comparison, so they see the deal.
3. The corrected price: **2x true landed, rounded to a whole number**. Say we cut it way down as our apology.
4. Three choices, in this order: pay the difference (amendment pay link), take the amount already paid as **store credit**, or a **full refund**.
5. "Nothing prints until we hear from you."

## Mechanics
- **Hold first.** The order is not keyed or sent to the vendor until the difference is paid or the customer chooses. Post a `🛑 HOLD` internal note for Francis and set `release_hold` with the reason.
- Amendment = Ops Bus `order.amend` (`amount_cents` = corrected total − paid, `cost_basis_cents` = true landed, `customer_note` = the message, `description` = the math). Precedent: PP-2026-0751 (cmd 96e1cbbd), PP-2026-1096 (15 Nov).
- **Money gate:** the amendment itself is pre-approved by this rule when the math follows it exactly. Refunds, store credit, any price between paid and 2x, and any pushback go to Austin in Needs you (first name @ company, the job, the math, your pick). No timer on money.
- Refund chosen → full refund of what they paid; Austin eats only the Stripe fee. Store credit chosen → record it on the customer (credit note on the profile + internal note) and apply it to their next order.
- If the customer doesn't answer in 3 days: one short nudge. After 7 days silent: Ask Austin (default: refund).

## Prevention (open, see `claude/orders/pp-2026-1096-riecke/00-status.md`)
No auto-send on an estimated cost for non-card products; never below the cheapest mainstream retail comp; margin check at checkout and before keying (`price_review_required` + `margin_snapshot`); pull 4over baseprices for every product we sell.
