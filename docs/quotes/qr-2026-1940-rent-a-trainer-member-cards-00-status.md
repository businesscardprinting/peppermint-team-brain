# QR-2026-1940 → PP-2026-1062 · Basti (Sebastian Winkler) @ Rent-a-Trainer Berlin · plastic member cards · 00-status

Updated 10 Nov 2026 by Cowork (Austin chat). Austin owns the thread (friend, cash at the gym, WhatsApp first). The thread hold is still on.

## State: ORDER PP-2026-1062 · cash to collect · layouts v2 with Austin
- **10 Nov, layouts v2:** on Austin's note, the photo on A and B was moved right so it no longer hugs the MEMBER CARD heading and sits balanced between the heading and the card edge. C is unchanged. The sheet is re-sent with the same filenames, labelled v2.
  - Crops in `cards.py`: A `(480,330,2080,2350)`, B `(450,200,2252,1950)`.
- **Basti confirmed 1,000 pcs (9 Nov).** The quote was trimmed to the 1,000 tier and converted with `mark_quote_paid_offline` as Austin. The order is `bb0b6916-b411-4824-823c-569b87ea794b`, status proofing.
  - Fixed by SQL (ORDER-CCY-1 still pending): currency EUR, subtotal 87500, vat 19% = 16625, total 104125, fx 0.917595, total_amount_usd 113476.
  - Payment row: cash, `awaiting_clearance`, expected 16 Nov, amount_usd 113476.
  - The quote is archived with a note.
- **Rechnung PP-2026-1062** (German/English, new site wordmark, light + dark): €875.00 net + €166.25 MwSt = **€1,041.25**.
  - Cash on handover or transfer to Berliner Sparkasse (IBAN [bank account removed], mod-97 OK), ref PP-2026-1062, payable within 14 days.
  - Files: `Rechnung_PP-2026-1062_Rent-a-Trainer(.pdf|_dark.pdf)`, sent to Austin in chat. He sends them on WhatsApp.
  - Builder: `/home/claude/rat/inv/build_invoice.py` (Cowork session).
  - **Gotcha:** `supabase/functions/_shared/bankAccounts.ts` shows Sparkasse "Account #: 1060 9082 04", but the IBAN encodes 1061908204. Check which one is right.
- **Layouts:** `Rent-a-Trainer_Member-Card_3-Layouts_PP-2026-1062.pdf/.jpg`.
  - **A Refresh:** the old card, cleaned up.
  - **B Hero:** a bigger photo; the back has a red spine and a WhatsApp QR code.
  - **C Light:** a white card with a photo panel.
  - All three: Tel + WhatsApp numbers, 24/7, no Gültigkeit box.
  - Builder: `/home/claude/rat/cards.py` + `preview.py` + `sheet.py`. Fonts: Bebas Neue / Oswald / Barlow Condensed (OFL).
  - Logos are traced vectors: the RAT roundel from the Drive EPS, and the Wintergarten wordmark from wintergarten-berlin.de.

## Assets
- Photo used: `GK_3575_sw.jpg` (Drive `1tSvh7OjXInYncIq6_Dv_K1DDMGdLbigT`, 2013 shoot, 2362×3543). The exact frame on the old card was not found in Drive, Gmail or Zendesk.
- Vector RAT logo: Drive `1rd3PJDr_EzaeGypZoi9SKiTWOj6xsZwF`.
- **Before print:** get the official Wintergarten vector (ask Basti or Wintergarten marketing).

## Pricing record (live EU API partner, 9 Nov)
`pvc-cards`, 760 µ white, 4/4 digital, matte lam both sides. Cost at 1,000 = €321.43 net (+~€7 ship). Landed ≈ €358 → sold €875 net = 2.44×. Production is ~5 business days after file upload.

## Next
1. Austin sends the invoice + layout sheet v2 to Basti. Basti picks A / B / C.
2. Pick → proof v1 through the site (proof record on PP-2026-1062) → approval → print file (CMYK, 2 mm bleed, rich black 60/40/40/100 per override) → order at the EU partner (Austin gate).
3. Cash collected → Austin confirms → clear the payment row.
4. Separate thread: Basti's custom pins (tough shiny red metal, no wood). Not started.
