# RFQ PP-MAG-2026-11 · Coastal Carolina University (Zoe Wolfe approves, Alli Crandell pays) · Tempo magazine mirror covers · status

Updated 4 Nov 2026 ~09:40 UTC (Cowork, Austin: "make her PSDs into a die-ready vector PDF").

## Won (3 Nov ~19:20 UTC) · billing switched to the university
- **Payer / main contact on QR-2026-1773 is now Alli Crandell** (acrandell@coastal.edu), Director, The Athenaeum Press and Digital Initiatives, Edwards College of Humanities and Fine Arts. Mobile [phone removed] (Austin, from GV), office [phone removed] (her signature; also the missed GV call 3 Nov 15:51 UTC). She pays by **purchasing card** and asked for an **invoice today** to submit for approval (Gmail 1a1a2dd05a24cc14, 19:22 UTC). No account number was in her email.
- **Zoe Wolfe (zwolfea@coastal.edu) is a CC person with approve rights** (`object_cc_contacts` 58f7a59d, access grant 70e7da51, expires 3 Mar 2027). She gets a copy of every quote email, the CC copies onto the order at checkout, and she can approve the proof. No welcome email sent (she already has the thread).
- **Billing:** Alli Crandell, Coastal Carolina University, P.O. Box 261954, EHFA 109, Conway, SC 29528. Her email read "PO Box 26194 … SC 25928"; 25928 is a West Virginia ZIP and CCU's published box is 261954 / 29528, so the corrected version is used. **Confirm with her.**
- **Shipping:** Coastal Carolina University, Attn: Alli Crandell, EHFA 109, 642 Century Circle, Conway, SC 29526.
- Internal note on the quote: 21ed674b.

## Sent 3 Nov 19:53 UTC (Austin: "send her the link to pay and the invoice, push it forward")
- Quote thread message to Alli (cmd cowork-qr1773-alli-invoice-20261103-b, msg 9999b0f7), emailed; Zoe gets the CC copy. Attached: **Invoice-QR-2026-1773-Coastal-Carolina-University.pdf** (Peppermint-branded, $2,395, due on receipt, pay by card via the quote link). Storage: `quote-attachments/messages/7ef62493…/agent-1793735570948-Invoice-QR-2026-1773-Coastal-Carolina-University.pdf`. Built by Cowork (the platform proforma needs a staff login and talks about wire transfer).
- Asked her to confirm the billing box: invoice shows P.O. Box 261954, Conway, SC 29528 (her note: 26194 / 25928).
- A first attempt was blocked by the word filter ("vendor setup"); that row (cowork-qr1773-alli-invoice-20261103) is now `superseded` (GMAIL-MIRROR-1, 4 Nov), no action needed.
- 4 Nov ~06:45 UTC: the 20:00 UTC urgent artwork email (Gmail 1a1a2feb0bc83375, to Alli, CC Zoe) is now mirrored on the QR-2026-1773 thread (msg c54b0136, not re-emailed) by GMAIL-MIRROR-1; the held portal copy (cowork-qr1773-artwork-urgent-20261103) is `superseded`.

## Emboss plates built 4 Nov ~09:40 UTC (from Zoe's tempo_FRONTcover.psd / tempo_BACKcover.psd)
- Her PSDs held live type layers with Photoshop bevel, shadow and satin effects, so they weren't die-ready. Rebuilt as solid 100% K vectors (black = raised), page = trim (8.5 x 11), plus an 11 x 17 open spread (back left, front right, fold at 8.5 in; score lines are not on the plate).
- Decisions:
  - **T:** kept (Snell Roundhand, traced from her render).
  - **E:** same frame without the 0.34 mm hatch lines (Acier BAT Text Outline).
  - **M:** kept (Chicago Neon).
  - **P:** 37 identical ovals on her grid, >= 1.0 mm apart (hers touched at 0.34 mm).
  - **O:** speckles filled solid (Fashion Stamp, outer edge + counter only).
  - **Sub-lines:** Acidic spray (0.2-0.5 mm particles) re-set in Acier BAT Text Solid on her three word groups; A counter opened to >= 1.05 mm; 0.7 mm "|" separators added per Austin's screenshots (they aren't in the PSD).
  - **Back cover:** logo block enlarged x1.109 about its bottom centre to match the front (her back size pinched the M channel to 0.86 mm).
- QA at 600 dpi: no stroke < 0.5 mm, no gap < 1.0 mm except acute letter joints (T stem into crossbar, inside A/W/N/2), which the die rounds.
- Files sent to Austin in chat: Tempo_emboss_plates_QR-2026-1773.zip (front/back/spread PDF + SVG, proof sheet, previews, README for the pressman). Build scripts live only in the Cowork scratch workspace (tempo/scripts: build.py, qa.py, scale_plate.py, preview.py), not in the project.
- Fonts: the Acier outlines came from a befonts TRIAL file; Chicago Neon and Fashion Stamp are personal-use downloads. Zoe's own licences cover her artwork, but to be safe, re-outline Acier from Adobe Fonts (Acier BAT) before release; the outlines are the same.

## Open (in order)
1. **Austin reviews the plates** → proof to Zoe (her approval also confirms the sub-line font swap, the | separators and the back-logo size) → forward the plate PDFs to Bogdan.
2. **Binding style** (one score or two) still needed from Zoe.
3. **Alli confirms the billing address** → then (only then) Cowork saves invoice settings + addresses. Austin, 3 Nov: double-check with her before changing address records.
4. **Austin (admin, 1 min): Change requester** → acrandell@coastal.edu (creates her account; agents don't create accounts). Needed for saved addresses and `customer_default_ccs` (Zoe on future orders). Not needed for her to pay.
5. **Payment:** she pays by P-card on the quote link; checkout creates the order and copies Zoe onto it. **Don't "Mark as paid / terms" before she pays:** this is an alternatives quote, so her card checkout after a manual conversion would create a second order. If she hasn't paid by Thu 5 Nov, convert with PO/terms and send an order payment link instead.
6. Austin paid (or is paying) the Luxury Cards RO invoice (3 Nov). Production after proof approval → DHL to the Handy hub → ground to Conway.

## Decision (Austin, 3 Nov)
- **Vendor: Luxury Cards RO (Bogdan Ursarescu, office@luxurycards.ro).** Austin is messaging Bogdan himself to start.
- **Build:** Fedrigoni Splendorlux Mirror Argento 250 g ("250 g is fine, perfect"); 2 emboss dies; 2 scores; 2 embosses.
- **Vendor price:** $130 dies + $340 for 250 = **$470**. DHL to the US is $100–150, exact once weighed. 4–5 working days.
- **Pricing:** 3.3× minimum. Landed = ($470 + $150 DHL + ~$45 Handy → Conway SC ground) × 1.0825 = **$720**; quote **$2,395** (GP ≈ $1,675).

## Customer quote: QR-2026-1773 (created 3 Nov from the 2 Nov consultation 80530c31)
- quote id 7ef62493-d29f-4189-a7bf-0e67709acf5c. Consultation linked, status completed.
- One option, 250 covers, $2,395. quote.send 13:35 UTC; Gmail follow-up 14:12 UTC (payment + vector PDF). Zoe 14:59 UTC: forwarded to her supervisors, gathering artwork + binding info. Closer HOLD to 6 Nov 14:00 UTC; thread is Austin's.
- Customer-facing copy names no vendor, country or route ("Italian chrome mirror silver board").
- Call sweep flagged: 100/500 tiers were promised on the call but only 250 is quoted; the quote text says "week of 16 Nov" while the call said no guarantee.

## Other vendors (backup only; sent 3 Nov ~08:50 UTC, chaser ~13:38 UTC)
| Vendor | First answer | Chaser |
|---|---|---|
| Luxury Cards RO | **YES**: $470 + DHL $100–150, 4–5 working days | n/a (chosen) |
| CY Printing | no, too tight | sent |
| INFFY | can make it, but the emboss die takes too long | sent |
| Dongguan Liyang (Eliza) | no, mirror board below their MOQ | sent (quote at MOQ) |
| Jinlicai / JLC | silent | sent |
| ChinaPrinting4u | silent | sent |
| Chief Color | silent | sent |
| Elegante Press | doesn't make this product | not chased |
| Hank | Austin getting a price separately | n/a |

## Watch-outs
- The unsent 2 Nov drafts to Hank and Luxury Cards (r-147406207160433825, r-3172753794654649956) carry the OLD MAG spec. Don't send them.
- Splendorlux Mirror 250 g is lighter than the 300–350 g first specced; Austin approved.
