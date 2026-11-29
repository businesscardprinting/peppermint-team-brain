# QR-2026-1581 · Chad Turner @ Shower Door Specialists (W. Pennsylvania) · CR80 plastic cards · 00-status

Updated 2026-10-24 ~04:10 UTC (Cowork, Austin chat). Thread: Closer follows up; pricing changes need Austin. Rule written from this job: `claude/agent-ops/override-2026-10-24-plastic-quotes-and-production-true-renders.md`.

## Customer
chadturner@theshowerdoorspecialists.com, [phone removed]. Heavy glass shower doors. Came in from /business-cards/plastic; also texted Austin's Google Voice asking for fully clear or frosted, 1–5 sets x 250 / 500. His art: `A_portrait_frameless_door_sdsglass_preview_v18.png` (750x1200 AI render: 3D bevelled SDS logo with a glass-door D, 3D shower head, bronze frame, hinges and handle). His QR decodes to `https://sds.glass/quote`, so the card's "www.sds.glass.com" line is almost certainly a typo (asked him).

## Shipped 24 Oct
- Requote: `quote.set_options` 9c9a25d0 (5 options, 1–5 names, tiers = total cards, `sets` set; choice group Frosted / Fully clear / Frosted + smoky tint) and `quote.resend` bdbc5c51, giving msg **2afd3b49**, emailed 01a16c0f. Paper option removed.
- Prices, 250 / 500 per name: 1 $1,095 / $1,295 · 2 $1,545 / $1,945 · 3 $1,945 / $2,495 · 4 $2,295 / $3,045 · **5 (group) $2,695 / $3,595**. Smoke tint +$75 per name.
- Images sent: `SDS_frosted_and_smoke_render.jpg` (NB Pro from flats; every word, phone and QR verified), `SDS_foil_detail.jpg`, `SDS_production_layers.jpg` (layer sheet).
- RFQ **PP-PL-2026-10** from info@ (Composio gmail_havel-katik), ZH + EN, with a stand-in layer sheet (no customer data). Replies due Tue 27 Oct. Asks: frosted / clear / smoke-tinted sheet, CMYK + double-hit white, copper + silver direct hot foil, K smoke gradient, 1–5 designs x 250 / 500, DDP Clinton Twp MI.
  | Vendor | To | Gmail id |
  |---|---|---|
  | CARDMAKER | info@card-maker.com | 1a16c128b03b9429 |
  | Zhanfeng | mary@zfcards.com | 1a16c1295e8275a9 |
  | ZF (Lucy) | lucy@zfcard.com | 1a16c129fe2a6a4e |
  | Vigor | enquiry@vigorsmartech.com | 1a16c12a8371b9a1 |
  | Union | sale3@uswiots.com | 1a16c12b3cc9680f |
  | Chongqing Colorful | coluf-ivy@cqklf.cn | 1a16c12bdea0c945 |
- Internal: POSTURE + ART READ v2 appended to internal_notes; system note; Closer inbox note 7b07f7c2. Thread hold 593b3750 placed, then released after the send.

## Cost basis (internal, LOW–MEDIUM, padded)
Shared tooling $100 (2nd foil die, white screen) + per name $150 @250 / $200 @500 + air DDP ($45 + $10/kg) + domestic ($15 + $2/kg) + $45 fixed. Landed: 1x250 $374, 1x500 $444, 5x250 $1,052, 5x500 $1,400, so 2.9x at one name down to 2.56x at five. The cost-book frosted rate (CARDMAKER `cm_pvc_frosted_foil`) is foil-only and under-prices this build. Market check: US retail for frosted 30 mil is about $1.00–1.80/card at 250–500 before foil and white. Our own /business-cards/plastic page shows $410 for 500 plus add-ons, which is far under this build (pricing-harmony item).

## Production plan (draft)
CR80 85.6 x 54 mm portrait, 0.76 mm frosted PVC (or clear), R3. Front: CMYK on double-hit white (choked 0.06–0.1 mm), QR on a 12.4 mm white box (v2 25-module code at 0.4 mm). Copper foil: frame inset 2.5 mm / 0.5 mm line, 2 hinge plates, handle, shower head, 412-SHOWERS. Silver foil: S + S, with D as a 1.15 mm outline. Copper hinge tabs and handle sit inside the D with a 0.35 mm gap (no foil overlap). White-ink water dashes. Back blank. Optional K gradient smoke (10%→42%), kept off the QR box. Foil goes on the face the vendor confirms (first-piece photo).

## Files
- Scripts (reusable): brain repo `tools/plastic-card-flats/` (`flats.py` layer masks, `flats_rfq.py` stand-in text, `preview.py` / `preview_rfq.py` / `preview_dark.py` previews + layer sheet, `scene.py` composite for NB Pro, README).
- Images: brain repo `archive/quotes/qr-2026-1581/` (render, foil detail, layer sheet, vendor stand-in sheet). Also on the quote's attachments.
- NB Pro: Higgsfield job 4b5a5520 (kept) from composite media 235896f7. Job 2103bfc1 was rejected (it invented a different card).

## Pending / next
1. Chad's reply: pick of names count, frosted vs clear vs smoke, website line, names / titles / phones per person. Closer owns follow-ups.
2. RFQ replies (Tue 27 Oct): log landed per tier, confirm smoke-tinted sheet availability and foil face/adhesion. Reprice DOWN only if ≥10% under; tell Chad about real smoke plastic only if confirmed with photos.
3. On payment: Orders Autopilot builds vector plates from these flats (foil masks K100 per colour, white plate, CMYK), proof v1 = the layer sheet + render, first-piece photo before ship.
