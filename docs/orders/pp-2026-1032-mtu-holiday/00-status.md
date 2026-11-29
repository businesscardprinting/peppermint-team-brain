# PP-2026-1032 · Allison Carter @ Michigan Technological University · President's holiday card · 00-status

Updated 6 Nov 2026 ~22:55 UTC (Orders Autopilot run 340, fork P2). Internal only.

## Origin
- Organic: landed on /greeting-cards 5 Nov 13:22 UTC (no gclid/utm), quote form 13:30 → QR-2026-1819 ("President Holiday Card"). PO 49931-1200, tax-exempt (certificate on the order thread 6 Nov 14:38).
- Quoted by Quote Autopilot (first quote 13:45, 15 min); follow-ups by Quote Closer (15:17, 16:12) and Autopilot (15:44). No human touched it. Austin was out sick 5 Nov.
- Paid 6 Nov 14:10 UTC by card (Stripe, Link), **$3,595**, no tax charged. Order id 10fd7c6b-5474-4dc4-9409-dad0e47935d0.

## Build sold (option index 1)
- 1,500 × 5x7 portrait, rounded corners (R 1/8 in), 16pt + soft-touch both sides, CMYK 4/4, flat copper foil both sides (script "Season's Greetings" front ~0.8 mm strokes incl. her stroke; MTU logo back, finest ~0.13 mm = PAY-ATTENTION).
- Foil picked on proof v1: **HF-CH-199 Peach Copper** (closest to file colour C6 M44 Y58 K1); alt 115-1 Copper Bronze.
- 1,500 × A7 white ~70 lb, copper foil liner, unprinted. Square flap + gummed preferred; pointed + gummed OK (she said).
- **Card foil must match the envelope liner copper** (Allison, 6 Nov 19:10 UTC).
- Vendor: Hank (only route for copper on soft-touch). Ship to our MI address → last leg to Houghton MI 49931 (her FedEx account, 2-day).
- Landed estimate (LOW confidence, Hank not priced): cards $671 + envelopes $600 = $1,271 → 2.83×. RFQ VQR-2026-0420, Gmail thread 1a1abf1aebc71992, due Fri 6 Nov 18:00 UTC: **no answer as of 22:55 UTC**.

## What we told her (customer-facing)
- 5 Nov 13:45: "About 3 weeks from proof approval, US shipping included. Early December if order + proof approved by ~13 Nov."
- 5 Nov 16:12: lined envelopes ship with the suede cards, ~3 weeks from approval; no guaranteed date. FedEx 2-day on her account OK. Square flap "checking, will confirm".
- 6 Nov ~18:12 (proof v1 msg 79729df2): no packaged INDD needed; tax cert on file, no tax charged; wrong card → accounts team will email; ~3 weeks from approval to our Michigan dock + last leg, early December if approved early next week, Thanksgiving in the window, no guarantee; FedEx account + service with approval.
- 6 Nov 22:47 (msg 03cd1c7c): yes, we'll match; production asked to line the envelopes in the same copper as the card foil (Peach Copper 199); if the liner only comes in a warmer/cooler copper, we move the card foil to the liner and send v2 before anything prints. Asked if the rest of the proof is good.

## State 6 Nov ~22:55 UTC
- Proof v1 + plates v01 posted (cmd b9f34a04, proof ecd71277, review f90d0f43). Plates: FRONT_1-CMYK, FRONT_2-HF-CH-199-K100, BACK_1-CMYK, BACK_2-HF-CH-199-K100, CUT-R0.125 (messages/order-10fd7c6b…/ in quote-attachments).
- Orders Autopilot owns the order. Customer replies emailed:false → Francis forwards.
- **Promise owed (internal note 7b51ee93):** on the Hank RFQ thread: liner must match HF-CH-199; ask for a photo of the liner copper next to 199 (or the liner's code) with the price. Francis backup if the V lane hasn't chased by Sat 14:00 UTC.
- **Wrong card (money):** READY note for Francis (cmd 3934d3da). Stripe = Austin if unsure.
- Open: square flap + gummed confirmation (quote-closer promise, was due 6 Nov 19:00 UTC).

## Realistic timeline (if nothing slips)
- Approval Mon 9 Nov → Hank ~3 weeks door to MI ≈ 30 Nov (Thanksgiving 26–27 Nov in the window) → 2-day to Houghton ≈ 2–3 Dec. Every day of approval delay = a day later.

## Next
1. Hank: price, liner copper vs 199 (photo/code), copper-lined A7 square flap, lead time. If the liner copper differs from 199 → proof v2 with the card foil moved to the liner copper (foil code change only, plates FRONT_2/BACK_2 renamed).
2. Proof nudge at 12 h after her last message if no answer (~2026-11-07T10:47Z).
3. On approval: publish PR package from the current plates and assign Hank the same run (with the lined A7 spec + liner match); set in_hand_date / ship window once Hank gives a date.
4. Card swap: Francis / Austin.
