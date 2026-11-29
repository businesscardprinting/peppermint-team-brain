# Override 2026-10-07 ~02:50 Berlin (Austin, Cowork, on Catherine @ Clyra Medical, QR-2026-1314): **check the customer's history and real vendor cost before quoting a returning customer; single sets carry a premium**

"We need to make sure we check the historical orders and quotes for clients before we send quotes on new ones... to see if we're quoting too high or if we quoted too low. After you check the actual production costs correlated from Hank or whatever vendor that particular order was produced with, we do increase cost over the years for inflation and a general price increase... Make sure it has ground shipping factored into the print price."

Follow-up, same chat ~03:00 Berlin: "Let's go with a 2.5 markup. We always give a higher price when cards are ordered in single sets instead of in twos or threes or more."

Applies to the Quote Autopilot, the Estimating Department, the Reply Responder and any Cowork chat that prices a quote. Ranks with standing-overrides.md (newest wins).

1. **Returning customer = history first.** Same email, company or email domain → before pricing, pull every past order and quote (`orders.user_id`, `quote_requests.email`, the domain), what they paid per unit / per name (incl. amendments), and what they were quoted and didn't buy.
2. **Find the real vendor and the real cost.** Check `order_item_vendor_assignments` / `vendor_assignments` and the cost book. If they're empty (common before Oct 2026), search info@ Gmail for the PP number: 4over order confirmations carry it in "Project/P.O. #" and list cost per set, ground shipping and tax; Hank costs are in his invoices / the cost book. Write the vendor and landed cost in POSTURE.
3. **Price against history plus a modest increase** for time passed (inflation + general increase). Any reason given for a price change must be true for that vendor. 4over prices every name/set separately: there is no "shared foil setup" saving there.
4. **Single-set premium.** One name / one design is priced higher per name than the same build ordered as 2, 3 or more names together. A one-name reorder starts from **2.5× landed (incl. ground shipping)**, not from the per-name price paid on a group order. Tell the customer once, plainly, that adding names to the same order lowers the per-name price.
5. **Ground shipping to one US address is built into the print price.** Extra destinations are their own line.
6. **Route to the vendor that made it last time.** Don't send a Hank RFQ for a 4over product. Same SKU as last time goes in the Orders note.
7. Below the $300 GP gate is still an Ask to Austin (Needs you) unless he already set the price in chat.
8. **Get it right before the first send.** Repricing after the customer has the quote means extra messages (this one took three in 20 minutes). The history check happens before the first quote, every time.

Worked example (QR-2026-1314, Josh Kinzer card, 500): PP-2026-0549 (Aug 2026) was **4over** order #016934907, SKU 16PT-RCBCSLKFO-2X3.5-55-R4C-RCD2-FOILCOPPER: $150.59/set + $13.25 ground + ~$8 tax ≈ **$172/name**, shipped direct. She paid $969 for 3 names = **$323/name**. The autopilot sent $495 citing a shared foil setup (false) and RFQ'd Hank (00:35 UTC). Repriced to $375 (00:51, msg d1143201), then Austin set **2.5× = $430 @ 500** with the single-set premium (~01:00, msg 4f2bef24; $258 GP, his override). Single tier as the invoice. VQR-2026-0045 cancelled, Hank told to ignore it.

Encoded: `curation_knowledge` sources `austin-cowork-2026-10-07-1314` and `-1314b` (layer budget, austin_stated, active); `feedback_events` 4b969ec7 (rule_candidate).
