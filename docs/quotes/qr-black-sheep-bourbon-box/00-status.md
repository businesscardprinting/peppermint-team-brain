# QR-2026-1686 · Dean Massaro @ Black Sheep Distillery · Valley Heads bourbon box · 00-status

Updated 29 Oct 2026 ~06:30 UTC (Cowork, Austin chat). **ON HOLD: preliminary quote teed up, NOT sent.** Austin's words: "I wouldn't send it to the client just yet. Just build it out and get it teed up."

## Customer
- Dean Massaro, President, Black Sheep Distillery LLC, 8057 County Route 77, Prattsburgh NY 14873. blacksheepdistilleryny@gmail.com, cell [phone removed]. Veteran & woman owned. Came from Google Ads (gclid on consultation `cd0cfe17`).
- Phone consult with Bailey Wed 28 Oct 15:20 UTC (no recording; Bailey's notes via Austin's WhatsApp). Consult row was marked `possible_no_show`; it did happen. Linked consult → quote.
- He emailed 28 Oct 15:47 UTC (Gmail `1a18331eed4b8a12`, "Branding & additional information"): "The Penelope box is a better example of what I'm looking for in satin black & copper." Files: Black Sheep logo (JPG on black), Valley Heads 750 ml label PDF (outlined vector, copper foil satin + cream PMS 9060 C), 3 phone photos of the Penelope Estate bourbon box (book-style, magnetic side flap, foil inside cover).

## Ask (Bailey's notes)
Box + foam cutout for one bourbon bottle; print front and back; small paragraph inside; 200–500; flat oval bottle 13.5 in tall × 2.5 in wide (total width 3.75 in); regular print or a little raised foil (prefers foil); budget $1,000–2,500; no hard deadline, late winter / early spring; has logo, fonts, colours; magnetic flap on the side, front opens; black; smooth heavy cardboard feel.

## Build (our recommendation)
- Book-style rigid box, magnetic side flap. Closed ~150 × 396 × 81 mm (5.9 × 15.6 × 3.2 in). Tray inside 140 × 388 × 74. 2 mm greyboard.
- Bottle estimate 343 × 95 × 64 mm (13.5 × 3.75 × 2.5 in): read "2.5 in wide (total 3.75)" as 3.75 face × 2.5 depth (volume check works for 750 ml). **Confirm with the glass drawing or one empty bottle before production.**
- Satin black wrap (colour-through specialty paper preferred; art paper + matte lam as fallback, no emboss on lam). Copper foil = "Copper Foil Satin" to match his label. Front: crest + VALLEY HEADS raised (foil + emboss). Spine, back, inside cover: flat copper. Flap blank.
- Black EVA 72 mm (8 base + 64 cavity), bottle sits flush, two finger notches.
- Files (on the quote's storage + scratch): `RFQ_PP-BBX-2026-10.pdf` (spec ZH/EN, 2D proof, two 1:1 dieline pages, refs), `dieline_case_wrap_1to1.pdf`, `dieline_tray_liner_insert_1to1.pdf`, `proof_2D_PP-BBX-2026-10.jpg` (vendor version, has ZH labels: never customer-facing), `valley-heads-box-flat-preview.jpg` (customer-safe, English only). Builder script `build.py` lives in the chat scratchpad only (art cut from his label PDF by colour mask).

## Admin state
- `quote_requests` QR-2026-1686 (`cb420f35-b170-4f4d-acf1-cee3cfa7e9d1`), created via `staff_create_ai_quote` then `staff_ai_quote_set_mode(hold)`. Staff brief starts "HOLD". Internal note `🤖 Thread hold: cowork:bourbon-box` (not released) keeps the Autopilot gate off it.
- Options saved via Ops Bus `5bd5221c` (`quote.set_options`, done). quoted_at null, 0 public messages.

## Preliminary pricing (directional: no rigid-box cost rows exist in the cost book yet)
Cost model (est.): A unit $7.50 / $5.20 / $4.10 @100/250/500 + $300 setup; sea DDP ~$350 / $442 / $884; duty reserve 25% of goods; US ground Detroit→NY $150 / $300 / $400; +$30. Price = (goods + $30) × 3.0 + freight, duty, ground at cost (heavy-item rule).

| Option | 100 | 250 | 500 | landed est. | all-in multiple |
|---|---|---|---|---|---|
| A Signature book box, EVA, copper front/spine/back/inside (pick) | $3,950 | $5,950 | $8,950 | $1,842 / $2,772 / $4,252 | ~2.1–2.2× (3.0× on production) |
| B Lean: collapsible magnetic (ships flat), card cradle, copper front + inside only | $2,495 | $3,650 | $5,150 | $1,385 / $1,930 / $2,659 | ~1.8–1.9× (~2.45× on production) |

**Austin's question, "for $2,500 max, how many?"** On these estimates: ~100 of the lean version, or ~60 of the full Signature box. 200+ of the full spec lands around $5k. If factory prices come in ~30% under the estimate (common on rigid boxes at 300+), 200 lean boxes get close to $2,500 at a 2.2× floor. Decide after the RFQ replies.

## Draft reply to Dean (NOT sent; Austin or Bailey sends after vendor prices)
Hi Dean, thanks for the photos and the label file, that Penelope box is a great reference. We built your box flat (preview attached): satin black, the ram crest and VALLEY HEADS in raised copper on the front, copper inside the cover, and black foam cut to the bottle. Two ways to build it: the full presentation box at $3,950 for 100, or a lean collapsible version at $2,495 for 100 that keeps the front and the inside cover. My pick is the full box if the budget can stretch. One small ask: could you mail us one empty bottle so we cut the foam exactly to it? Which way are you leaning? -Austin

## Next
1. RFQ PP-BBX-2026-10 replies by Mon 2 Nov (status `claude/vendor-rfq/pp-bbx-2026-10/00-status.md`). Vendors WhatsApp Austin when they've emailed.
2. Re-price both options from real landed (reprice down if ≥10% under), then release the hold and send (Austin's call).
3. Ask Dean for the glass drawing / an empty bottle and the final inside-cover copy.
