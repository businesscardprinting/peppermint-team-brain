# QUOTE-TRUST-1 · "The render is a starting point. A designer builds what prints." Public quote page + quote emails

BUILD only, no publish. Front end + edge-function copy only. No migration, no AI calls, no cron. $0 run cost.

## Why (Austin, 22 Oct)
Nearly every quote now goes out with photoreal AI renders. Customers must not think the render is the final proof that gets sent to the press the moment they pay $600. They need to understand, before they pay:
1. The render is **one take** on how the piece could look and feel with these specs: a starting point, not a proof.
2. After payment a **human designer on our team rebuilds it layer by layer as clean, scalable vector**, because that's what foil dies, letterpress plates, embossing and spot colours are made from. An AI image (a raster photo) can't go to the press.
3. That design work and the back-and-forth proofing are **included in the print price**. They can ask for changes as many times as they like (bigger logo, move it left, another font, another colour) until they're happy.
4. If email isn't getting there, they **book a call** with our team and we go through the latest proof together on screen.
5. **Nothing prints until they approve.** After approval we schedule it on our press calendar and give an estimated ship date.

Tone: premium, calm, confident, short. This is reassurance at the moment of risk, not a sales banner. No badges, no "100% guaranteed" stamps, no exclamation marks, no fear wording ("worried it won't look right?"). Never name vendors, factories, countries or costs.

## Current code (checked at b9a03ff)
- `src/components/quote/QuoteHeroRender.tsx`: pill "AI-generated preview" with a popover that says the tools are "trained on our own materials and production methods". That claim is not true yet and must go.
- `src/lib/quoteScope.ts` → `ScopeLedger` ("Included in this price"): rows "Artwork rebuilt for press" and "Proofing until you approve … as many rounds as it takes".
[line removed: company financials]
- `src/components/quote/FounderGuarantee.tsx`: "A person builds your files, not a render." Keep the headline; extend the body.
- `supabase/functions/notify-quote-ready/index.ts` + `_shared/notification-copy.ts` `quoteReadyCopy` (includes line "free digital proof").
- `supabase/functions/_shared/quoteMessageEmail.ts` `renderQuoteMessageEmail` (every quote-thread message email; renders attachments via `renderAttachmentsForEmail`).

## Build

### 1. Render caption on the quote page (QuoteHeroRender)
- Rename the pill to **"AI concept render"** (same size and placement).
- Rewrite the popover (no "trained on our materials" claim):
  > This is one take on how your piece could look and feel with these specs: a starting point, not your proof. After you order, a designer on our team rebuilds your artwork by hand, layer by layer, as clean vector files. That's what foil dies, letterpress plates and spot colours are made from. You'll see a digital proof, ask for any changes you like, and nothing prints until you approve it. Questions? Text Austin at (214) 702-8404 or book a call.
  (Keep the existing sms: link and `/book` link.)
- Add **one always-visible caption line under the hero frame** (not on the image), muted, `text-sm`, max ~2 lines at 360 px:
  > **Concept render, not your proof.** After you order, a designer rebuilds it for press and you approve every detail. [How it works ↓]
  "How it works ↓" scrolls smoothly to the new `#after-you-order` block (§2). It must not open the lightbox.
- The lightbox keeps the pill + popover.

### 2. New block "After you order" on the quote page
New component `src/components/quote/AfterYouOrder.tsx`, rendered on `PublicQuote.tsx` **after the options / price area and before `FounderGuarantee`**, with `id="after-you-order"`. Show it for every non-bundle and bundle quote that has options and is still payable (`new`, `quoted`, `negotiating`, `reviewing`, `approved`, `proofing`). Not on the paid / closed / expired / not-found states.
- Eyebrow: `AFTER YOU ORDER` (same style as the ledger's "Included in this price").
- Heading (serif italic, like FounderGuarantee): **"The render starts the conversation. Your designer finishes it."**
- Four numbered steps. Desktop: 4 columns; tablet 2 × 2; phone: a vertical list with a thin connecting line. Numbers in mono, small. Each step = short title + one sentence:
  1. **A designer takes your project.** They rebuild your artwork by hand, layer by layer, as clean vector: the files foil dies, plates and spot colours are made from. The AI render is their reference, not the print file.
  2. **You review a digital proof.** See every detail with the exact paper, colours and finishes. Bigger logo, move it left, try another font or colour: just say so. Change it as many times as you like. It's all included.
  3. **Rather talk it through?** Book a call and we'll open your latest proof together on a screen share, live, until it's right.
  4. **You approve, then we print.** Nothing is tooled or printed before your sign-off. Then it goes on our press calendar and you get an estimated ship date.
- Under the steps, one muted line: "Design rebuild and every proof round are included in the price above." + a quiet text link "How proofing works →" to `/how-it-works/proofing`.
- Step 3 links "Book a call" to `/book-consultation` (same as the existing secondary button).
- Visual bar: calm, generous spacing, no icons except optional 16 px lucide line icons if they genuinely help; same card border/radius language as `FounderGuarantee`. Must pass light and dark themes, no horizontal scroll at 360 px, readable at 200% zoom.

### 3. Microcopy at the pay moment
- Under each in-page pay CTA (next to where `QualityPromiseLine` renders, ~L483, and under the bundle "Pay … & Place Order" button ~L1393), one line, `text-xs`, muted, with a 12 px lucide `PenLine` or `Check` icon:
  > Proof first. Nothing prints until you approve it.
  Once per option card, not repeated elsewhere on the card.
- The mobile sticky bar stays as it is (no extra text there; it's already tight).

### 4. "Included in this price" ledger (`quoteScope.ts`)
- Artwork row → title **"A designer rebuilds your artwork for press"**, body: "Redrawn by hand as layered vector files, the kind dies, plates and spot colours are made from. The render is the reference, not the print file." meta `included`.
- Proofing row → title **"Proof rounds until you're happy"**, body: "Change size, position, type or colour as often as you like, by message or on a call. Nothing is tooled or printed before your sign-off." meta `included`.
- Update the matching tests/snapshots.

[line removed: company financials]
- Replace `QUOTE_FINE_PRINT` with: `"Design rebuild and proof rounds are included. Nothing prints until you approve."` On the public quote page, don't print it at all when the `AfterYouOrder` block is shown (it would repeat); keep the add-on lines above it as they are. The admin `QuoteAddonsEditor` shows the new text.
[line removed: company financials]

### 6. FounderGuarantee body
Keep the headline "A person builds your files, not a render." New body:
> Our designers rebuild your artwork from scratch as layered, print-ready files, and I look at the ones that need an art director. Ask for changes as often as you need. If email isn't getting us there, book a call with me or Bailey and we'll go through your proof together on screen. Nothing is tooled or printed before you sign off.

### 7. Quote-ready email (`notify-quote-ready` + `quoteReadyCopy`)
- After the attachments (renders) and before the admin message, add a compact block, only when the email has at least one image attachment:
  - Small caps label "ABOUT THESE IMAGES" (12 px, #888).
  - Body (14 px, #444): "These are AI concept renders: one take on how it could look with these specs, not your proof. After you order, a designer on our team rebuilds your artwork as print-ready vector, sends you a digital proof, and makes changes until you're happy. Nothing prints until you approve."
- Replace the includes line: with free shipping → "Every option includes the design rebuild, proof rounds until you approve, free shipping, and about 3 weeks from proof approval." Without → same minus shipping.
- `opener`: "Your quote for **{title}** is ready. Pick the option that fits and check out from the quote page. A designer then starts on your proof."
- Plain-text part (if present) gets the same sentences.

### 8. Quote-thread message emails (`renderQuoteMessageEmail`)
- When the message being sent has one or more **image** attachments AND the quote has no paid order yet (status not `converted`/`paid`/`ordered`; use whatever status set the file already uses), add **one** caption line directly under the attachments, 13 px, #6b7280:
  > Concept render, not your proof. After you order, a designer rebuilds it for press and nothing prints until you approve.
- Once per email. Not on messages without images, not on order-thread emails, not after payment.

### 9. i18n
All new customer strings go through the existing i18n path (site catalogs + `i18nMailMessage` for emails) so es/fr/de/it/pt/nl pick them up like the rest of the page. Don't hardcode English where the surrounding copy is already translated.

## Guardrails
- Don't change pricing, checkout, Stripe, quote state, access tokens, or the public/no-login pay flow.
- Keep `noindex` on quote pages. No new network calls on the quote page.
- No vendor names, production locations or costs anywhere.

## Tests
- `quoteScope` unit tests updated for the new row copy.
- A test that `QUOTE_FINE_PRINT` no longer contains "$75" or "2 proof rounds", and a repo guard test that fails if "Further rounds are billed" appears in `src/` or `supabase/functions/`.
- `AfterYouOrder` renders on a `quoted` quote and not on a paid/expired one; the caption's "How it works" link targets `#after-you-order`.
- `renderQuoteMessageEmail`: caption present once with 2 images pre-payment; absent with no images; absent when the quote is converted.
- `notify-quote-ready` dry_run HTML contains "ABOUT THESE IMAGES" only when attachments include an image.

[line removed: company financials]
