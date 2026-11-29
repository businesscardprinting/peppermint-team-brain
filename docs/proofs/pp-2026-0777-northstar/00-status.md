# PP-2026-0777 · Noa @ NDC Studios (client Northstar NV) · 35 stainless NFC cards with QR pocket (status)

**Order:** 35 cards = Design A NORTHSTAR 25 + Design B HORIZON 10. CR80 85.5 × 54 mm R3, stainless matte sandblasted, tonal laser-etched logo front, 30 × 30 mm milled pocket on the back with a flush printed QR tile + NFC (blank). €880 net reverse charge (invoice Northstar NV). From QR-2026-1182. Ships DHL Express from Berlin to NDC Studios, Antwerp. No hard date.
**Owner:** Orders Autopilot (handoff from Quote Autopilot / Cowork 2026-10-07 07:45).

## Shipped
- 2026-10-07 07:44 UTC: converted (offline payment €800 received in Sparkasse, confirmed by Austin); **€80 balance pending** (collect before ship, same ref QR-2026-1182).
- 2026-10-07 ~08:20 UTC: proof + files v01 sent (run 98). Run 98 fired twice, so there are proofs v1 and v2; CURRENT = v2 ebd4dc7b (QR v3-M 24 mm, pocket R1), plates = the 08:17 set.
- **2026-10-07 16:08 UTC: Noa APPROVED proof v2 by button.** Run 107 missed it; run 108 acknowledged (cmd 50715383, ~18:01 UTC).
- 2026-10-07 16:16: Noa asked for 2 steel NFC cards for NDC Studios itself → handed to quote-autopilot (inbox 3a03ccac, due Thu 8 Oct 16:00 UTC).

## Pending
- **Metal vendor = Austin's Ask a64f2eba** (new vendor for this family; updated run 108 to say the proof is approved). Recommendation: Cardmaker option B (frosted silver + laser, ~€208 landed). Default if silent by Fri 9 Oct 16:00 UTC: nothing assigned; chase Foison/Vigor/Union for sandblasted quotes vs plates v01 and bring a side-by-side.
- Collect the €80 before ship; final invoice to Northstar NV once paid in full.
- Ship window to Noa once the vendor is set.

## Build notes
- `build.py` (this folder) = run-98 build. Inputs: A_mark/A_word/B_mark/B_word SVGs (Gmail 1a10be670f1f01fb attachments). Fonts Montserrat (fontsource woff); logo `claude/brand/peppermint-logo-dark.svg`.
