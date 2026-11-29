# QR-2026-1447 · Derek Clark @ Tech Squared · reorder of SP-15272 (Oct 2026 requote) · 00-status

Updated 2026-10-20 ~19:50 UTC by Cowork (Austin chat). Previous: 16 Oct 13:50 UTC.

## State: READY TO PAY. Waiting on management's company card. Follow-ups belong to the Quote Closer.
- **Deal:** 1,000 option = **$895**: 500 Tina Lowe → 701 Brandon Ave SW, Roanoke VA 24015 · 500 Aaron Peters → 5120 Virginia Way #B-21, Brentwood TN 37027. Shared new back ("The Danger of FINE"). Same 2023 build. Derek confirmed the split on 19 Oct.
- **20 Oct, Derek:** "The quote is showing the Sean Peters card… update to show Aaron instead of Sean" before forwarding to management to pay. The Sean card was the **16 Oct mockup built from the 2023 approved files**, still the option image and still attached to msg `f7cb3f9c`.
- **Fixed 20 Oct ~19:45 UTC (cowork:qr1447-sean-to-aaron):**
  - New image `agent-1792525269669-TechSquared_Tina_Aaron_cards.jpg` (local composite of his own PDFs: Tina front, Aaron front, shared back, trimmed 3.5×2; no third-party upload). Uploaded via `agent_upload_ticket`.
  - `quote.set_options` cmd `22c248f4`: same tiers (500 $645 / 1,000 $895 / 2,000 $1,495), option renamed "Tech Squared business cards · Tina Lowe + Aaron Peters", new image, specs/description name both cards + ship-tos. Link and access token unchanged.
  - `quoted_amount` reset to 89500 by SQL (set_options bug wrote 64500 again).
  - Sean mockup removed from msg `f7cb3f9c` `file_urls` (macro kept). Original list logged in the internal 🗂 note on the quote; the file stays in storage.
  - `quote_requests.quantity` "5000+" (his original form) → "1,000 (500 Tina + 500 Aaron)". The email summary showed "Quantity: 5000+".
  - Verified on the live public page: only the 19 Oct Tina render + the new Tina/Aaron image show. "Shared with you" now lists only Derek's own uploads (incl. his own Sean screenshot, left as is).
- **Reply sent** (thread.post cmd `cac674e8` → msg `3ce48270`, emailed): fixed, nothing else changed, same link, forward to management, pick the 1,000 line, proofs from his files after payment.
- First attempt `bc8ff3cd` was blocked by the unopened-file guard (his screenshot + signature logo). Both opened, `_trace_mark_opened` called, resent.
- Handoff note + `agent_inbox_notes` → quote-closer. Hold released.

## Earlier
- 16 Oct: sent 2 cards × 250/500/1,000 = $645/$895/$1,495 on Austin's go (cmds `543c4e68`, `75462aca` → msg `f7cb3f9c`). 1448 and 1494 merged in.
- 19 Oct: Derek sent new fronts (Tina, Aaron) + new back + addresses. Autopilot confirmed (msg `196f0297`); Closer confirmed the 1,000 = 500 + 500 split at $895 (msg `5e8cac48`).
- 20 Oct 18:47 UTC: Austin's own message (specs + quote link).

## Pricing (POSTURE)
- 2023 paid $394 for 500 (one name). 2026: $895 for 2 × 500 (+ second ship-to). Landed est. 2 × 500 ≈ $335 (2.7×). No vendor RFQ (repeat spec).

## Facts
- Customer: Tech Squared Inc, MSP, Roanoke VA + Brentwood TN. Repeat since 2022 (SP-190619, SP-195388, SP-15272). Billing line [phone removed].
- Print files: Derek's finished PDFs (3.75×2.25 incl. bleed) in `support-attachments/new-tickets/1792406977217-tsi_bcards_back-10152026.pdf`, `…1792406978660-tsi_bcards_front-Tina.pdf`, `…1792406979615-tsi_bcards_front-Aaron.pdf`. Lane 1. White 7–8pt type reversed out of rich black: keep registration tight.
- 2023 files (Sean Peters, old back): Drive `13908_Tech_Squared_171496`. **Don't use these for the proof.**

## Next
1. Quote Closer: one light check-in Thu 22 Oct if unpaid (he's waiting on a card; no pressure).
2. On payment: Orders lane builds proofs for both cards from his 2026 PDFs (not the 2023 files), split ship-to.
