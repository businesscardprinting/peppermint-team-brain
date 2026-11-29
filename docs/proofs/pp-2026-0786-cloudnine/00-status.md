# PP-2026-0786 · Grant Augustine @ CloudNine Expeditions · status

**Order:** PP-2026-0786 (71bac80b-9032-45c3-ab9b-7da31e58691b), paid $985.50 on 8 Oct 12:15 UTC from QR-2026-1320. Owner: Orders Autopilot.
**Spec:** 1,000 business cards = 500 Grant Augustine + 500 Avinash Gu, one shared back. 3.5 × 2 in, 32pt navy dyed-through duplex, NO ink. Front: Matte Gold foil 171M (mark + name) with a registered single-level emboss on the mark; Opaque White pigment foil (title, email, web, phone, tagline). Back: Matte Gold 171M (line-art mark + CloudNine Expeditions).
**In-hand:** Nov 2–9 (leaves the US Nov 10). `in_hand_date` = 2026-11-09, PRIORITY. No guarantee given.
**Art:** his Affinity PDF (3 pages). Art Read lane 1. Design read A.

## Shipped
- 8 Oct 13:14 UTC: proof v1 + plates v01 (cmd 5b61a15e, review 658aa79a). Pressman PASS WITH NOTES.
- 8 Oct 14:16 UTC: Grant approved v1 (button). Assigned to Hank (assignment 1003412c), package v1 published, production message 82f24333, email Gmail thread 1a11c07dfb528608 (portal link only; Hank never replied "Got it").
- 9 Oct ~12:15 UTC (run 149): Aurora sent v1 back (doubled hooks at the left/right points of the back mark's centre diamond). Fixed as a SILENT SWAP: back foil plate v02 (local clean-up in two small windows, IoU v01/v02 0.999; Pressman PASS WITH FLAG: joint slightly rounder than the source wedge). Package v2 published (4c9c8244, review 8ad3dd2d, due Sat 12:11 UTC); old review superseded. Hank emailed with ALL 7 plates attached (Gmail 1a1209658f0a30d7) + production message: make the back die from v02. No customer message (look unchanged).

## Pending
- Hank: "Got it", imposed-file screenshot (GO/FIX within 2 h), print + air ship date. Lesson from PP-0600: Hank cannot open Drive links; attach files to email.
- Grant's 2nd ship-to address (asked 8 Oct 16:03; split at the hub).
- Optional (not requested): small dots where leaf tips meet on the back mark sides.

## Rebuild
`build0786.py` in this folder rebuilds v01 from his PDF. v02 back = v01 plate geometry (parsed from the PDF content stream) + local opening r 0.3 pt / closing r 0.5 pt in windows x 114.7–116.0 and 144.5–145.8, y 67.6–73.4 (plate coords, y down).
