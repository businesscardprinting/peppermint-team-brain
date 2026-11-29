# Override 2026-10-07 ~02:30 Berlin (Austin, Cowork, on Avi @ Erebor QR-2026-1313): **multi-name quotes: the tier qty is the TOTAL card count**

"I like to put the total quantities in the field where the price is so that the unit costs calculate properly … the per-card unit cost is spread over the full order of 400 cards, not just 100 cards." Austin confirmed this as a standard ("Save that as a standard").

Applies to every agent and human building quote options (`quote.set_options`, the admin option editor and checkout options) for multi-name or multi-version jobs: team business cards, suites with several names, and versioned sets.

1. **`tiers[].qty` = the total pieces across all names.** Example: 4 names × 100 → `qty: 400`; 4 × 200 → `qty: 800`. The amount is the price for the whole order. The quote page then shows the true per-card unit price ($1,575 / 800 = $1.97, not $15.75).
2. **The per-name split is in words, never in `qty`.** Use a spec line such as `"Qty": "4 names x 100/200"` and `"Names": "4 people, one design each. 400 = 100 per name, 800 = 200 per name (price is for all 4)"`. In the customer message, write both: "200 cards each (800 total): $1,575".
3. **Also set `sets` on the option** (= the number of names or versions, e.g. `"sets": 4`). GROUPQTY-1 (sent 2026-10-07, `umsg_01m49wk8j4eas9g46d62nr372x`) uses it to show "= 200 per name" in admin, "4 names × 200" plus a chip on the customer quote page, and "800 business cards (4 names × 200)" on Stripe. `sets` never changes a price; qty stays the source of truth. It's harmless to set before the build is published.
4. **This replaces** the earlier wording in standing-overrides (2026-10-06 Art Read block, item 3) and the 2026-10-06 autopilot template line **"Quantity shown is per name"**. Never write that line again on an option whose tiers are totals.
   - The rule that group pricing goes into the checkout options (not just the email) stands.
5. Check before every send: if the option text mentions "per name", the tier qty must equal names × per-name quantity (= `sets` × per-name). Mismatched text and qty is a QA fail.
6. Worked example: QR-2026-1313, sent 2026-10-07 00:27 UTC.
   - Next Day Air: 400 = $1,295, 800 = $1,575.
   - 2-Day Air: 400 = $1,170, 800 = $1,455.
   - The options carry `sets: 4`.
