# QR-2026-1977 · Rachel @ Arc (joinarc.us) · team business cards · 00-status

Updated 12 Nov 2026 ~20:35 UTC (Cowork, Austin live). Owner now: quote-closer (thread hold "awaiting Austin" until 00:51 UTC). Quote id c005406a-5fb3-442d-8b39-d37183c0c6b2.

## INCIDENT 12 Nov: "Quote not found" on every public quote link
- Rachel (19:30 UTC) and Caoilfhionn @ North Star Law, QR-2026-1904 ($1,305, 3 × 250, proofs approved) (19:48 UTC) both got "quote not found".
- Cause: BUNDLE-PICK-2 edge functions deployed live at build time (19:17) and select 5 new columns that were parked, not migrated. Not a bundle-only bug: every quote page 404'd. Publishing the front end does not fix it.
- Fix: HOTFIX-QUOTE-404 sent ~20:27 UTC (Lovable msg `main:user#00000000013008#usr:UYGMD4LR`). Checked 20:3x UTC: all 5 columns now exist in the live DB (quote_requests.set_discounts / set_discount_label / set_discounts_carry, orders.discount_label / quote_lines). Lovable still running steps 2–4 (schema-tolerant fallback, check quote-pay + stripe-webhook, 200 check on 1904 / 1977 / 1998).
- Next: when Lovable reports 200s, open both quote links, then message both customers on their own threads (1904 on her Gmail thread only) with the same link. Fallback if checkout still fails: Stripe invoice (1904: $1,305; 1977: her pick).
- Lesson: an edge-function change that reads new columns must ship with its migration, or be schema-tolerant. Never park the schema while the function deploys.

## Customer
Arc = the parent brand of Ultimate Drill Book (UDBapp, Beam, Geo, StrideTV), marching-band / performing-arts software. Small team (Austin's read: about 3 people). Co-founder Luke Gall. Small business, tier C.

## Bailey's call (12 Nov) → what they want
32pt black uncoated, holographic foil logo on the front only, no emboss/deboss. Compare back in white vs white + a small holo line. 100 each for 2 people + one generic Arc card at 250–500. Asked if more people = better pricing.

## Shipped 12 Nov
- set_options 70e965fe: **bundle**, 3 lines, each with a Back choice (white / white + holo divider):
  | Line | 100 | 250 | 500 | + holo line |
  |---|---|---|---|---|
  | Arc team card (full price, carries setup) | $360 | $410 | $535 | +$50 / +$50 / +$60 |
  | Luke Gall · team price | $165 | $195 | $255 | +$20 / +$20 / +$25 |
  | Second teammate · team price | $165 | $195 | $255 | +$20 / +$20 / +$25 |
  - Likely pick 100/100/250 = **$740** (Build B $830). Est. landed $230 / $266 → ~3.2x / 3.1x. Every line/tier ≥2.88x.
  - Landed = cost-book estimates (Hank 32pt black holo+copper @250 $85 + $15; multi-name runs Nov 4; white-foil black @500 $90). Model: shared $80 (fixed $30 + freight $25 + front holo plate $25) + per set $45/$60/$80; holo back line +$12/set. **RFQ Hank at order** for the real number.
  - White on back = double-hit offset white ink (small 7pt type, icons, partner logos), per override 2026-10-29. Divider in white (A) or holo foil (B).
- Proof v1 (2 pages, new wordmark, flats + plates): `messages/c005406a…/agent-1794509285189-Arc_QR-2026-1977_Proof_v1.pdf` + page JPGs. Card 2 and Card 3 lines are placeholders.
- quote.resend eef7fa2a → msg 29012a87 (18:51 UTC), signed by the Estimators desk. Table of 1 / 2 / 3 cards + "more people $165 per 100 each".

## Open
1. Rachel: teammate name, title, email; which email on the Arc card (proof shows hello@joinarc.us as placeholder; subline "Ultimate Drill Book" is our suggestion).
2. Bundle lines are all required today. If she wants fewer cards, trim lines by hand (1 card = $360/100; 2 cards = $525). BUNDLE-PICK-2 adds optional lines + a live set-discount ladder; after Austin publishes, re-cut this quote: lines at solo price, ladder ~2 lines 25% / 3 lines 35% (check floors).
3. Default tier on the page is probably 100 on every line; the Arc card at 250 is her stated pick.

## Next
Closer: one light check-in Mon 16 Nov if silent; don't reprice. On payment: Orders Autopilot rebuilds plates from her PDF (vector, rasters only to customer), Hank RFQ/packet: 1 holo front plate shared, per-name offset white plate, holo back plate only on Build B lines.
