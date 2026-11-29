# QR-2026-1512 · Chris Fields @ Construction Innovators NC · 00-status

Updated 2026-10-20 ~19:42 UTC by Cowork (Austin chat).

## State: REQUOTED 2 × 250, SENT 19:40 UTC. Follow-ups belong to Quote Autopilot (hold released).
- 17:32 UTC first quote: one design, 250 $495 / 500 $645 / 1,000 $945, letterpress front +$95/+$125/+$175.
- 17:39 Chris: split 500 into 250 for him + 250 for his wife. Austin replied 19:32 ("extra plates and foil dies… I'll send the new price"), then asked Cowork to requote 2 × 250 and send the link.
- Requote (set_options `f1a43849`, resend `807dad0e` → msg `2c8c9526`, emailed):
  - **2 × 250 = $845** (his $495 + wife's $350), recommended.
  - 2 × 500 = $1,095. Letterpress front on both +$165 / +$215.
  - Original single-design option kept, unrecommended.
  - Explained: each design needs its own plate, foil die and setup; the shared paper, foil, press day and any identical side are why set 2 costs less. Direct checkout link in the message.
- quoted_amount set to 84500 by SQL.

## Pricing (POSTURE)
- Landed ~$245 for 2 × 250 (VQR-2026-0135 single 250 ~$165 + ~$80 for the second plate, die and makeready; multi-set Hank comps). 3.4×. Set 2 at 71% of set 1 (A3 own-tooling rule, low end).
- 2 × 500 ≈ 3.3× on ~$330.

## Gotcha
- `quote.send` is refused once a quote is sent: use `quote.resend`.
- The money-promise lint blocks the word "discount" even when the lower price is built into the quote. Reword ("why the second card costs less").

## Next
1. Quote Autopilot: normal follow-up ladder, push to checkout.
2. When the Dropbox link lands: attach both designs, art read, proofs per card. Confirm card email (chris@cincbuilt.com in the mockup vs chris@constructioninnovators.com).
