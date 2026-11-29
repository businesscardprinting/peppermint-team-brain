# Override 2026-11-05 · CARDMAKER is out of the vendor network

Austin, 5 Nov 2026 (Cowork): "Cardmaker is gone as a vendor, so please remove him from our vendor list … I don't want to be emailing him quote requests anymore. He's no longer a vendor in our vendor network."

## Rule
- CARDMAKER (Will Huang, info@card-maker.com, slug `cardmaker`) is **dropped**. Never add him to an RFQ, never suggest him, never contact him, never pay his PI. No agent replies to anything he sends; if he writes, log it as an internal note on the relevant order and tell Austin.
- On record: abusive, racist reply to RFQ PP-MT-2026-1102 (Gmail 1a1a1d766f1dc11d, 3 Nov), after his 2 Nov accusation that we forwarded his email to a competitor.
- This beats every older doc naming CARDMAKER as primary/backup (vendor-crm 00-status, card-vendor-matrix, override-2026-10-17-smart-card-landed-and-cardmaker, VENDOR-ROSTER-1 tests, quote sweeps).

## Done 5 Nov (Lovable DB, project 29d6005c)
- `vendor_directory` cardmaker: status `dropped`, viability `no`, reason prefixed in notes. Pickers, Bob and `vendor.request_quote` exclude dropped / no.
- `vendor_capabilities`: all 8 CARDMAKER rows → rank `no` (old rank kept in the note).
- Internal notes on PP-2026-0889 and PP-2026-0956; `agent_inbox_notes` to `all`.

## His two open orders
- PP-2026-0889 (Leo @ Revolt, 25 black metal hybrid, engraved "r" + QR, NFC blank) and PP-2026-0956 (Ceally @ Ambrozi, 135, must land in Michigan by 25 Nov; customer told ship Nov 12–14).
- Replacement quote in hand: RFIDup / Jason (5 Nov 01:02 UTC): 0889 25 pcs $188; 0956 $3.50/pc EXW ($472.50); DDP USA $98 for both. Total $758.50 (CARDMAKER was $698.50).
- **Award + payment = Austin.**

## Gap
Metal, metal-nfc and wood-nfc have no `primary` maker now. Interim: RFIDup (hybrid primary, metal-nfc backup), Foison (metal-nfc backup), Strong Man (metal testing), Union (wood-nfc testing). Verified-manufacturer search for metal / PVC / NFC / wood started 5 Nov → `docs/vendor-sourcing/card-factory-shortlist-2026-11-05.md`.
