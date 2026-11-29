# PP-2026-1043 · Bill Young · dual-slide pull mailer (from QR-2026-1855) · 00-status

Updated 17 Nov 2026 ~07:35 UTC (Plate Room, ticket f560f065). Previous: 16 Nov ~14:20 UTC Orders Autopilot run 376 F1. Verdicts: `claude/agent-ops/override-2026-11-16-bill-young-1043-verdicts.md`.

## 17 Nov · Plate Room · V2 internal sheet (all seven schools)
- Tom's ticket (00:42 UTC) → sheet `PP-2026-1043_school_cards_V2_internal.jpg` (storage `messages/order-5c6a9a74-…/agent-1794900782082-…`). Clinic msg `b1a318b3`, internal order note queued (idempotency `plate-room:f560f065:v2-sheet`). Ticket status `ready`. NOT sent to Bill.
- Contents: Collegiate full card as approved v3 (unchanged) + Bodie column-D preview; backs of Trinity (approved map) + the 5 east-side v2 panels; v2 foil/ink map.
- **Bill's updated column D arrived 02:37 UTC** (msg 3e5c8ff8, `1794883060733-b4mq5a.xlsx`): 33 school cards, every message unique and ~60% longer. Recipients now Trinity 6, Dalton 5, Collegiate 5, A-S 4, Buckley 4, Browning 5, St. B 4.
- **Look change (needs Bill's re-approval):** body 9.4 → 8.8 pt on 12.4 lead for all 33 cards (9/33 overflow at 9.4). All fit; tightest 15 lines (Christina, Melanie, Josh), 30.8 pt spare.
- Asks for Bill on the Wed post: Brooke Fowler (Buckley) says "visit to Dalton"; Joy Hurd (St. B) "curiousity"; Duncan's own sign-off kept. Trinity still has the big home dot → default swap to school-big.
- Built as message-block overlay on the existing panels (raster, internal). **Before plates:** update `build-engine.py.txt` EXCEL dict to the 33 column-D messages (per recipient, not per school), BODY/LEAD 8.8/12.4, sign-off per card; Collegiate + Trinity panels need the west-side engine (not in the saved file). St. Bernard's vector redraw still owed.

## Order
- Paid 7 Nov, **$1,650**, 100 dual-slide pull mailers (6x4 sleeve, gold foil title, 2 slide-out panels, design + maps, up to 10 versions, envelopes, US shipping). Status `proofing`. Ship to NYC. Bill + Clarinda (CC).
- Versions: 7 schools / 33 named recipients (updated Excel 17 Nov) + Personal version ("Happy Holidays from The Young Family", green, gold lettering, no photo; Design Layout rows 14-22; names still compiling). Bill asks if Personal can ship later than School cards (School = priority) and whether the call is still on.
- **Austin 16 Nov:** severely underquoted; likely reprice to ~$2.5–3k; no $165 apology; cancel + full refund on the table if no vendor works.

## Proof status (no `proofs` rows; all sent as order messages)
- Collegiate v3 APPROVED 10 Nov (master). Trinity approved 14 Nov. Allen-Stevenson approved + EAST RIVER label.
- v2 of the 5 east-side cards BUILT 16 Nov ~14:15 UTC (run 376 F1), internal note `38b6f3c7` (overview, 5 school sheets, logo foil map). Pressman PASS; PAY-ATTENTION: St. Bernard's mark 68×80 px source, Browning ~283 ppi source, Buckley ~53% ink.
- **@Bailey grades v2 by Tue 17 Nov 20:00 UTC; default: Orders Autopilot posts to Bill Wed 18 Nov ~14:30 UTC** (now with the 17 Nov V2 sheet's column-D messages, 8.8 pt, and the asks above).
- Map engine: `claude/orders/pp-2026-1043-bill-young/build-engine.py.txt` (extract_geo + logos + build_engine; overwrite this path, no copies).

## Customer comms
- 16 Nov: order msg `db4d2d35` + Gmail (to wwyoung1@gmail.com cc clarinda.lim@gmail.com, msg `1a1e4947c760e136`): reminder for messages, v2 by Wed, NO animation, heads-up we may not take it on, possible call Tue/Wed. 19:25 UTC holding reply (run 377). Call slot = Ask 0f8f4a28.

## Vendor RFQ PP-SLD-2026-11 (Cowork owns)
Full brief (2D to scale, components, Nano Banana render, master layout, versions) sent 16 Nov ~13:40 UTC, replies asked by Wed 18 Nov:
| Vendor | Where | Status 16 Nov |
|---|---|---|
| Little Square s.r.o. (Jan Kotrč, licensed Burgopak) | Netvořice near Prague, CZ; packs made in their Prague factory | Can do; prototype €160; ~2 wk prod; DHL ≤ €250; stock SL-R1 list 100 = €650. Brief + call proposed **Tue 17 Nov 10:00 or 15:00 Prague** (Gmail `1a1e4921ed3bd2f9`). |
| CM Printing (Emily Gou) | Shenzhen | No stock die, custom OK. Brief in ZH+EN answering her layer question (`1a1e49290586db19`). |
| Chief Color (Cindy Huang) | Xiamen | Sent single-slide ribbon samples (photos in chat). Asked A dual + B single-slide fallback (`1a1e492ac21f18c4`). |
| XinWangDa (Maggie) | Fuzhou | Needed pictures; brief sent (`1a1e49317d47c37a`). |
| PM Packaging (Cesar) | Mexico/US | Needed visual; brief sent (`1a1e4933369685d9`). |
| Hank | China | VQR-2026-0442 silent since 7 Nov; full brief on same thread (`1a1e49353d7869f4`). Austin to WhatsApp too. |
| Bogdan / Luxury Cards | Bucharest | Austin sends the zip himself. |
| Huaisheng, CompanyBox | — | Declined. |
- Vendor pack zip (given to Austin): spec txt, RFQ PDF, 2D sheets, render, master layout, versions, flats, foil plates.
- `vendor_rfq_recipients` updated 16 Nov.

## Timing
- Files final target Thu 19 Nov → in USA by Thu 10 Dec (before NYC winter break ~18 Dec).

## Next
1. Tue 17 Nov: Little Square call (Austin); chase Hank; Bailey grades v2 + the V2 sheet by 20:00 UTC.
2. Wed 18 Nov: vendor price compare → Austin: reprice or cancel + refund.
3. Wed 18 Nov ~14:30 UTC: Orders Autopilot posts the school cards to Bill (column D, 8.8 pt, Brooke/Joy questions, Trinity dot). No price/apology/animation.
4. Only if the job goes ahead: engine update for 33 per-recipient cards → plates; vector redraw of St. Bernard's and Browning marks.
