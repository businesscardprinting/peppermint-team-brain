# Override 12 Nov 2026 (Austin, Cowork, QR-2026-1977 Arc): team sets on one quote, and our logo on every proof

1. **Team / multi-set quotes show the price of 1, 2 and 3+ sets and push the full group.** Quote 100 / 250 / 500 per set. Customers can mix quantities per set (bundle mode, one line per set). The first set pays full price; every added set on the same run is a "team price" line (shared front plate, setup and one shipment). Say "on its own this would be $X" on the added lines so the saving shows on the page.
2. **Markup for team sets:** 2.5x landed minimum on the whole order; 2.75–3.0 good; 3.3 great. Use judgement for small startups (Arc ~3.2x on the likely pick).
3. **One switch per line for a simple back variant** (e.g. white back vs white + one holo line) via `choices`. Adding one foil colour to one side ≈ +$50 on the full-price set, about +$20–25 on each added set.
4. **White on black for small type = double-hit offset white ink** (override 2026-10-29), even when the customer said "white ink" or "white foil".
5. **Our logo always goes on the proof presentation.** The new wordmark (coral asterisk as the i-dot), once, top left. Source: `claude/brand/logo-svg/peppermint-wordmark-site-2026-11-04-*.svg`. Never the old icon-in-front lockup (pp_brand.py still has it, see 4 Nov inbox).
6. **Modify the existing quote; never create a duplicate** for a requote. A sent quote is updated with `quote.set_options` + `quote.resend` (quote.send fails with "already sent").
7. Until BUNDLE-PICK-2 is published, bundle lines are all required: build the group the customer asked for and list the 1- and 2-set prices in the message.

Applies to: Quote Autopilot, Closer, Estimating, Cowork. Fold into standing-overrides on the next board run.
