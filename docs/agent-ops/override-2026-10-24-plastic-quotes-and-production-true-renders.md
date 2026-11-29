# Override 2026-10-24 ~04:00 UTC (Austin, Cowork, on QR-2026-1581 Chad @ Shower Door Specialists): plastic means plastic; renders show what actually prints

Fold into `standing-overrides.md` (top) on the next board run. Applies to Quote Autopilot, Closer, Estimators, Prepress, Studio and every Cowork chat that quotes or renders.

> "The specs we listed on our quote talk about soft-touch paper when he quite clearly asked for plastic … make sure that doesn't happen again." / "Our prepress or quoting agent team sent him a render that is completely not production-feasible or realistic at all." / "Don't make false promises and don't make us look stupid."

## What went wrong on QR-1581
- The intake text asked for clear smoky plastic AND "a standard printed version". The autopilot added a 16pt soft-touch paper option from the public ladder, and `quoted_amount` (lowest tier) put **$143 paper** as the headline. Austin read the quote as paper.
- The NB Pro render was a material edit of the customer's AI image: 3D bevelled SDS logo, raised 3D hinges and handle, a shaded 3D shower head, and one wrong phone digit. None of it can print on plastic.
- The plastic was 2 x 3.5 in, not the standard card size, and priced from a CMYK-only rate (no white, no second foil).

## Rules
1. **A plastic request gets a plastic quote.** Never lead with paper and never let a paper tier become the headline or `quoted_amount`. Add a paper version only when the customer explicitly asks for it, as a clearly secondary option, and never in the render.
2. **Default plastic spec:** CR80 (3.375 x 2.125 in, bank-card size), 30pt / 0.76 mm, 1/8 in (3.2 mm) rounded corners, frosted as the pick, fully clear at the same price. Say "bank-card size" (the money lint blocks the other word).
3. **Clear / frosted print physics in every plastic quote:** CMYK prints see-through unless there is a white underprint (double-hit on larger areas, choked ~0.1 mm). The QR always sits on a solid white box. Foil is direct hot stamping, flat, no 3D. Shaded or 3D logos are redrawn flat for foil (keep the idea, lose the bevel). Hairlines on plastic: 0.25 mm or more.
4. **Render from production flats, never from the customer's AI image.** Build the layer masks first (white, CMYK, each foil), composite them, then run the NB Pro "re-photograph, keep every word" pass on the composite. QA every word and decode the QR at full size before sending. Worked example and code: `claude/quotes/qr-2026-1581-shower-door-00-status.md`.
5. **Smoky / tinted look:** promise only a printed grey (K) gradient over frosted or clear. A real smoke-tinted sheet is offered only after a vendor confirms it with photos.
6. **Multi-name plastic:** tier qty = total cards, `sets` = names (2026-10-07 rule); shared foil tooling is amortized, so the 5-name tier carries the group price. Stay at or above 2.5x landed.
7. **Price realistically:** price from CMYK + white + every foil colour + air DDP + fixed, not from a single-process rate. When the cost book has no match, pad, send the RFQ the same hour, and reprice down only if the landed cost comes in 10% or more under.
