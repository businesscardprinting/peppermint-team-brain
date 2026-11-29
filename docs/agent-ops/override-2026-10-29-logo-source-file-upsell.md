# Override 2026-10-29 (Austin, Cowork, on QR-2026-1583 Ceally @ Ambrozi): sell the rebuilt logo source file after payment

Fold into `standing-overrides.md` (top block) at the next board run. Supersedes rule 3 of `claude/policies/source-files-policy.md` ("only Austin offers it") and the 15/16 Oct $150/$250 notes. Applies to Orders Autopilot, Quote Closer, Estimators, Prepress Desk, Bob, designers and every Cowork chat.

> "If they didn't provide a high-resolution logo or vector logo … we can offer them 100% usage rights to the source file. Since we had to vectorize their logo anyway … I usually charge anywhere from 150 to 250. … Once they pay, we can try to upsell them on that if they're interested. It's not a big pressure. … Otherwise, we just keep it stored on the server, and they can use it with us to print any other future projects … We won't charge them the design fee again or at all. We just recoup on the printing. The moment they want to request the file from us to go print something else (like T-shirts, embroidered hats, billboard signage, or whatever, or even just to use it for their website and video production …), then they need to pay for it."

## Rule
1. **When:** any custom-quote-form project where the customer sent no vector or high-res logo (raster, screenshot, AI image) and we rebuilt it in vector for print.
2. **Rebuild stays free.** It's included in the print price, as today. Never charge it on the card quote.
3. **Offer once, after payment, low pressure.** Never in the quote or before checkout. One short line in a post-payment message (proof v1 message or a separate one-time note), e.g.: "Since we redrew your logo in clean vector for the cards, it's yours to use anywhere if you'd like it: the source files (AI, EPS, SVG, PDF + PNG) with full usage rights for $X. No need, though; we keep it on file for anything you print with us." No follow-up nudges on it.
4. **Price:** $150–250, agent's judgement, whole numbers:
   - $150: simple mark from a decent raster, light cleanup.
   - $195: mark + wordmark, or a small/low-res raster that needed real redrawing.
   - $250: full redraw from an AI image or screenshot, complex or multi-part logos.
   - Austin's logo packages (Polish/Reinterpret/Signature, override 2026-10-20) already include source + rights; this is only for the rebuilt existing logo.
5. **If they don't buy:** file stays on our server (admin storage), reused free for every future Peppermint print job (cards, stationery, packaging, anything). No design fee again.
6. **The moment they ask for the file** for anything outside printing with us (other printers, T-shirts, embroidered hats, signage, billboards, website, video), it's the paid source-file purchase above. Be kind, quote the price, send nothing until paid.
7. **Release:** only after the payment is recorded (source-file release is still a hard gate: a recorded paid purchase, then send). Charge via a small quote/invoice line; once paid, send the package on the order thread.
8. **Why it sells:** some customers have a vector but didn't bother to send it; many only have a ChatGPT/Gemini image. Cleaned vector is a real deliverable.

## Applied 29 Oct
- QR-2026-1583 Ceally @ Ambrozi: sent a 447 px PNG. After payment, the Orders Autopilot offers the rebuilt Ambrozi logo (mark + wordmark) source + full rights for **$195**. Internal note on the quote; status in `claude/quotes/qr-2026-1583-ambrozi-00-status.md`.
- Memory updated (project pricing topic).

## Platform idea (not sent)
A `logo_rebuilt` flag on orders + a one-click "Offer logo source file" draft in the order card, priced from the tier above, so the Orders Autopilot does this server-side with no extra tokens.
