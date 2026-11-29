# Override 2026-10-07 ~19:15 Berlin (Austin, Cowork, on Corinne @ Altar'd Weddings, QR-2026-1322): **every request gets the full set; ask where their Pantone came from**

> Austin: "If she filled out the quote form, beautiful. If she came in as a support ticket, you move that over into a quote object and then you create a 2D proof and then the photographic render that we do and then of course the quote ... you might want to curate a [PMS] for her if she didn't already provide one. You might ask feedback questions and wire this into our repetitive process: whether they've chosen their red from a physical Pantone book or just from a digital swatch, so we can help curate one for them, and we definitely recommend choosing it from the physical book."

Applies to the Quote Autopilot, the Inbox Agent (ticket → quote conversion), live chat hand-offs and any Cowork chat that quotes.

## 1. The standard set for every new request with art (form or ticket)
1. **Ticket → quote.** A quote request that arrives as a support ticket or email becomes a quote object in the same run (the Inbox Agent converts; if it didn't, convert by hand and link the ticket). Files move with it.
2. **The quote itself** (prices, options, POSTURE, ART READ, vendor RFQ) as today.
3. **A 2D layout proof**: front and back at size on one branded sheet (real logo via `claude/brand/pp_brand.py` or the live-header SVGs), trim and safe lines, the spec block, and production notes as callouts (e.g. a QR that's too small for the process). JPG + PDF, rasters only. It supports the render; it never replaces it.
4. **A photographic render** in the house style. For Lane 1–2 art (finished files), the words must be exact, so: generate a blank scene in Higgsfield (no customer files uploaded; text-only prompt), then composite their own flats locally with the right finish look (letterpress impression, foil, etc.). QA the scene first: right card shape, clean cut edges unless deckle was asked for, proportions.
5. All three can ride in the first quote message. If the quote went out first, send the proof and render in one short follow-on message the same run.
- Reusable scripts from the first run: `claude/quote-autopilot/tools/layout_proof_sheet.py` and `claude/quote-autopilot/tools/letterpress_composite.py` (QR-2026-1322). Long-term this belongs in server code (Lovable), not tokens.

## 2. Ask where the Pantone came from (every quote that names a PMS or a brand colour)
- **One question, asked once, in the first reply or the follow-on:** "Did you pick {PMS} from a physical Pantone book, or on screen?"
- **Teach the C/U point in one line when it applies:** C is the coated swatch; on cotton and other uncoated papers the ink soaks in and reads like the U swatch, softer (curation rule 0894c500). Soft-touch and coated stocks use the C book.
- **We recommend the physical book.** Screen colours and hex/CMYK converters aren't reliable (curation rule 0012504f).
- **If it came from a screen, or they have no colour yet:** we curate it. Before payment, offer it as part of the service ("after you order I'll hand-pick it on your actual paper and send photos to approve"). After payment, the Prepress Desk does the post-payment colour step (pull the candidate on the real stock, photograph in good light, customer OKs). Never a separate charge, never a printed drawdown before payment (proof policy).
- **No PMS given at all:** propose one in the quote from their art or brand (name the PMS, show the chip on the layout proof as "screen preview"), and still ask the source question.
- Record the answer on the quote: internal note `🎨 PMS source: physical U book | physical C book | screen | none → curate`. Once BUDGET-ASK-1 / QUOTE-COACH-1 chips exist, this can become a one-tap question; until then it's one line in the message.

## 3. Feedback questions
At most two questions per message (v2.6). The Pantone-source question counts as one. Pair it with the in-hand date or the budget, whichever matters more for this job.

## 4. Worked example
QR-2026-1322 Corinne @ Altar'd Weddings (ticket ST-261007-115 → quote): first quote 16:38 UTC ($450 / $650 / $990, 48pt cotton, PMS 4975 C letterpress both sides); follow-on 17:16 UTC (msg 3d4d5acb) with the layout proof (QR 0.39 in → suggest ~0.5 in; C vs U note), the photographic render (Higgsfield clean-cut blank scene + her flats composited) and the Pantone-source question. Austin confirmed the price is right for a planner's business card (2026-10-07).
