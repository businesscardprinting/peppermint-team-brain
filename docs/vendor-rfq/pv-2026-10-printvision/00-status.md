# PV-2026-10: PrintVision (Lahore) partner pitch + 5 test specs: status

Updated 2026-10-08 ~12:15 UTC. Owner: this Cowork chat (Austin asked; no listener yet).

## Who
- PrintVision, Lahore, Pakistan (printvision.com.pk). Pharma / folding-carton printer since 1989, ~45 staff; offset, digital, flexo, gravure, UV, screen. Site states a **50,000-unit offset minimum**.
- Contact: **Jawad Naik**, jawadf329@gmail.com, info@printvision.com.pk, phone **[phone removed] (a US / Massachusetts number)**. Possibly a US-based rep or agent, not the plant: asked in the email whether all work is done in their own Lahore factory + photos/video of the presses.
- How it started: we included them in the Kismet RFQ round (PP-K-2026-10, 6 Oct, thread 1a11145ee0d19d97, no reply). On 8 Oct Jawad booked a phone call via the website ("Topic: Other").

## Austin's direction (8 Oct)
- No call for now (100 vendors pitching). Reply by email; if Jawad impresses on email and WhatsApp, Austin will talk.
- Pitch: we want long-term partners. Paper is the core (business cards, stationery, papers, finishes, foils), plus plastic, metal, wood, NFC.
- Model: small orders daily → vendor produces and packs per job → bundled every 2 weeks → one shipment to our Detroit warehouse → we rebox and ship.
- Next step is for them to quote 3-5 spec projects and tell us their limits. Then **one spec as a paid test order**, judged equally on quality, pricing, turnaround, communication.

## Sent
- 2026-10-08 12:11 UTC from info@, new thread **Gmail 1a11b6d11a80adc5**, To: jawadf329@gmail.com + info@printvision.com.pk. Subject "Peppermint x PrintVision: long-term partnership + 5 test specs (PV-2026-10)". Plain text, signed Austin Terrill / Founder, Peppermint. Reply asked by **Mon 12 Oct**.
- Attachments (rasters only, per the every-RFQ-carries-a-visual override): overview sheet + T1-T5 sheets as JPG (1800 px) + one 6-page PDF. No customer data, no vendor names, no prices.
  - T1 Soft-touch 20pt, 4/4 CMYK + raised spot UV front
  - T2 600 gsm cotton, gold hot foil front, 1-colour black + blind deboss back
  - T3 48pt duplex cotton (2 × 600 gsm), letterpress PMS 1787 U / Black U, painted edges 1787 U (also asked for 32pt price)
  - T4 Black triplex (3 × black-through board), gold foil front, matte silver foil back, gold foil edges
  - T5 US Letter letterhead + #10 envelopes, 120 gsm smooth uncoated, offset 2 Pantones
  - Each asks USD at 250 / 500 / 1,000, setup separate, production days, paper + foil brands they can buy, substitutes, sample books.
- Also asked: consolidated shipping cost/transit Lahore → Detroit MI 48036 (10-25 kg every 2 weeks, DHL Express or their pick), minimum per job / batch, yes/no on plastic, NFC, metal, wood, rigid boxes, folding cartons, stickers, envelopes, own-factory proof, payment terms, day-to-day contact, WhatsApp.

## Files
- Generator: `partner_test_sheets.py` + `partner_test_overview.py` in this folder (PIL + cairosvg, Instrument Sans + Fraunces from npm @fontsource 5.3.0, logo from printpeppermint.com/favicon.svg). Reusable for any inbound vendor pitch: change `CODE` and the "Partner test specs for <vendor>" line.
- Workbench path when sent: Composio `/home/user/pv/out/`.

## Next
1. Watch for Jawad's reply (both addresses + WhatsApp). Nudge Tue 13 Oct if nothing.
2. On reply: score the quotes against existing benchmarks (vendor board `quotes` / cost book), check the own-factory question, update the `vendors` doc `printvision` on the Vendor Quote Board.
3. Picking the paid test spec and paying for it = Austin (money + new-vendor gate). Default pick if he's silent: the spec they price best among T1/T2 (our highest-volume lanes).
