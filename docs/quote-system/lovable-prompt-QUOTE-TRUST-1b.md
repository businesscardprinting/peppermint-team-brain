# QUOTE-TRUST-1b · After payment: designer, unlimited proof rounds, call option, then the press calendar (success page, emails, portal, proofing guide, FAQ)

BUILD only, no publish. Front end + email copy only. No migration, no AI, no cron. $0 run cost. Runs after QUOTE-TRUST-1 (same story, the post-payment half). Reuse its wording so the customer hears one consistent promise from quote to proof.

## The promise (Austin, 22 Oct), in the customer's order of experience
1. You paid → a **designer on our team** takes your project and **rebuilds your artwork by hand, layer by layer, as clean vector** (what foil dies, letterpress plates, embossing and spot colours are made from). The AI concept render from the quote is their reference, not the print file.
2. You get a **digital proof**. Ask for any change (bigger logo, move it left, another font, another colour) as often as you like, by replying or with "Request changes" on your order page. It's **included**.
3. If it feels like you're not being heard or email is getting slow, **book a call**. Someone from our team (Bailey, Austin or whoever is on calls) opens your latest proof with you on a screen share and fixes it live.
4. **You approve → we schedule it on our press calendar** and send your **estimated ship date**. Nothing prints before approval.
This personal, hands-on service is part of what the customer pays for. Say it calmly and with confidence. No badges, no exclamation marks, no vendor/location/cost mentions.

## Build

### 1. Payment success page (`src/pages/PaymentSuccess.tsx`)
Both success variants (quote checkout ~L254–275 and order payment ~L310–345):
- Keep "Payment Successful" heading and the HandNote.
- Replace "We'll send you a proof to review before anything prints." / "Our team will reach out when your proof is ready for review." with a compact **"What happens now"** list (4 short numbered steps, the promise above, ≤ 1 line each on desktop, wraps cleanly at 360 px):
  1. A designer takes your project and rebuilds your artwork for press.
  2. Your first proof lands in your account and inbox. Ask for any changes, as many rounds as you need.
  3. Prefer to talk? Book a call and we'll go through the proof together on screen. (link `/book-consultation`)
  4. You approve, we schedule it on the press and send your estimated ship date.
- Keep the existing buttons.

### 2. Order confirmation email (`supabase/functions/_shared/orderConfirmationEmail.ts`, `nextSteps`)
Replace the 3 bullets with:
1. A designer on our team takes your project and rebuilds your artwork by hand as print-ready vector files. The concept render from your quote is their starting point.
2. You get a digital proof. Reply or use "Request changes" on your order page for anything: size, position, fonts, colours. As many rounds as you need, all included.
3. If email isn't getting us there, book a call and we'll go through your latest proof together on screen: https://www.printpeppermint.com/book-consultation
4. Once you approve, we schedule your job on our press calendar and send you an estimated ship date. Nothing prints before you approve.
Don't touch the `balance` variant or payment/summary blocks. Plain-text version gets the same.

### 3. Proof emails (`_shared/notification-copy.ts` `orderStatusCopy`)
- `proofing`: message → "Your proof for {p} is ready. Check names, numbers and spelling. Want anything bigger, moved, or in another font or colour? Reply with your changes; there's no limit on rounds. Happy with it? Approve it and nothing prints until you do."
- `revision_requested`: keep, add: "Easier to explain on a call? Book one and we'll go through it together on screen." with the booking URL.
- Leave `production` as is but make sure it says the estimated ship date follows (only if the template has a ship-window value; don't invent one).

### 4. Customer portal proof view (`src/components/dashboard/CustomerQuoteProofViewer.tsx`, `src/components/portal/ChangeRequestDialog.tsx`, order page in `src/pages/dashboard/ProjectDetail.tsx`)
- Next to the Approve / Request changes actions, one muted helper line: "Ask for anything (size, position, fonts, colours) as many times as you like. Nothing prints until you approve." + a quiet link "Rather talk it through? Book a call" → `/book-consultation`.
- In `ChangeRequestDialog`, placeholder text: "e.g. Make the logo about 20% bigger and move it left. Try the name in a serif. Gold foil instead of silver." and a helper: "Be as specific as you can; screenshots or a quick sketch help. Your designer replies with a new proof."
- No layout changes beyond these lines.

### 5. `/how-it-works/proofing` (`src/pages/ProofingApproval.tsx`) + FAQ
- New section near the top, after the lead: **"From concept render to press-ready files"**. 3 short paragraphs + a 2-column "Concept render / Press-ready files" comparison (a simple two-column list, no new images needed):
  - Concept render: AI, photographic, a raster image; shows the look and feel; made in minutes; a starting point for the conversation.
  - Press-ready files: built by a designer, layer by layer, in vector; one layer per process (foil, letterpress, emboss, spot colour); what dies and plates are made from; checked against your approved proof.
  - Paragraph: "Foil stamping, letterpress and embossing don't print from a picture. Each foil colour needs its own die, each letterpress colour its own plate, and every element is built and checked by hand. That's why a designer rebuilds your art after you order, and why it's included in the price."
- Make sure the existing "Unlimited revisions" card agrees with "included, as many rounds as you need" and mentions the call option. Flag (don't change) any copy that contradicts "nothing prints until you approve", e.g. the "Auto-approval policy" card, in your report.
- Add 3 entries to `src/components/proofing/proofingFaq.ts` (they flow into the page's FAQPage JSON-LD and the `/faq` hub the same way existing entries do):
  - "Is the render on my quote the final design?" → "No. It's an AI concept render: one take on how it could look with your specs. After you order, a designer rebuilds your artwork as print-ready vector files and sends you a digital proof. You change anything you like, and nothing prints until you approve."
  - "How many rounds of changes do I get?" → "As many as you need. Design rebuild and proof rounds are included in the price. If email isn't getting us there, book a call and we'll go through your proof together on screen."
  - "When do I get a ship date?" → "After you approve your proof. That's when your job goes on our press calendar, and we send you an estimated ship date. Custom work usually takes about 3 weeks from approval, plus shipping."
- If `/faq` has its own list rather than pulling `PROOFING_FAQ`, add the same 3 there under the proofing/ordering group.

### 6. Copy sweep
[line removed: company financials]

### 7. i18n
New strings through the existing i18n catalogs and `i18nMailMessage` (es/fr/de/it/pt/nl), like the rest of these surfaces.

## Guardrails
No changes to payments, order status logic, auto-approval timers, Stripe, auth or RLS. No new network calls. No vendor names, locations or costs.

## Tests
- `orderConfirmationEmail` snapshot/unit: 4 steps present, booking URL present, balance variant unchanged.
- `orderStatusCopy('proofing')` contains "no limit on rounds"; `revision_requested` contains the booking URL.
- `PROOFING_FAQ` has the 3 new questions and the FAQPage JSON-LD includes them.
- PaymentSuccess renders the 4-step list in both variants.

Run the full build and fix until it passes. Report files changed, every contradiction you flagged, and test results.
