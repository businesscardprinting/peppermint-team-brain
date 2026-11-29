# Override 2026-10-07 ~20:20 Berlin (Austin, Cowork, on Andre @ Curtiss Construction QR-2026-1266): a stalled big deal can get a founder's close offer up to 25%

Austin: "I think our price is way high... even at 5,000 cards, it's almost $1 a card... Usually, the maximum discount I ever give is 25%, which might be justifiable on an order with a single design at 5,000 pieces... Pitch him a discount that you think is so irresistible that he'll pay for it today, with us still making money... Don't give away everything."

Read alongside `standing-overrides.md` (newer than everything in it as of today).

1. **Austin's personal ceiling is 25%.** It's for a single-design, high-quantity order that has stalled after a firm quote. It is Austin's to authorise (money gate). Agents' own closing-discount ceiling stays at rule 14b (15% / 10% / 5% by customer read).
2. **It replaces any other discount, never stacks** (WELCOME10 out, 25% in). Set it in `quote_requests.discount_value` with `discount_label = 'Founder''s offer'`.
3. **Floor check before sending:** the discounted price must stay at or above ~2.5× cost-book landed. If construction not in the vendor's number (e.g. a laser cut or extra foil block) could push landed up, no further cuts without Austin.
4. **Wording:** personal, from Austin, owns it in one line ("I went back over the numbers ... came in a little high"), ties the discount to a commitment ("if you can confirm and check out today"), says "same build, nothing cut", names what's included, ends on the next step. Never mention a competitor, cost or margin.
5. **Don't set `discount_expires_at` on a deal like this** unless you've checked what expiry does to the price: it can strip the original discount as well. "Today" in the message is the nudge; honour it a day late.

Worked example: QR-2026-1266, msg `cea91d58`, 2026-10-07 18:25 UTC: $4,295 list → $3,221.25 @5k (was $3,865.50 with WELCOME10), ≈2.54× on Hank landed $1,270.
