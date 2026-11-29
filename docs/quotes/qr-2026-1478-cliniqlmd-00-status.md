# QR-2026-1478 · Ariane @ theCliniQLMD (new Miami practice) · white PVC NFC cards, 100 · status

Updated 17 Oct 2026 ~21:00 UTC (Cowork, Austin's chat).

## State
- Revised quote went out 17 Oct ~20:20 UTC (msg d961ed21): **100 for $485**, logo redraw shown as a $0 line, blank chips. We told her the site price ($249) is out of date and is being corrected. The thread hold is released and the Quote Closer owns follow-ups. Floor: don't go under $485 without Austin.
- **Austin, ~20:45 UTC:** go with CARDMAKER for PVC NFC. Try **$375–395** for Ariane, but only if CARDMAKER's price clears 2.5x landed. Landed = print + vendor air DDP to Detroit + $30 fixed + $15 ground. Rule file: `claude/agent-ops/override-2026-10-17-smart-card-landed-and-cardmaker.md`.
- **Not confirmed yet.** CARDMAKER's only firm small-run PVC NFC price is $1.70/card at 100 + $35 DDP (16 Oct live-order quote: 25 variable names, both sides, encoded). That makes landed $250, so 2.5x is $625. **$395 needs a single-design, front-only, blank-chip price of about $0.78/card or less, setup included.**
- RFQ sent to Will Huang 17 Oct ~20:50 UTC (Gmail msg 1a14b8d5e8a17ffb, thread 1a0ee887e82b8e0b). It asks for single-design prices with setup and per-quantity air DDP to Detroit for: PVC NFC (front-only blank chip / both sides encoded), black PVC NFC, wood NFC, steel NFC with and without NFC, and hybrid. Answer asked by Mon 19 Oct.

## Next
1. When Will answers: if PVC NFC at 100 lands ≤ $158, resend Ariane at **$395** (quote.set_options + quote.resend, same itemized format: "we moved this card to a newer production line"). Otherwise keep $485 and tell Austin the real number.
2. Same answer feeds SMARTCARD-PRICE-2: the PVC NFC public ladder (`NFC_PVC_TIERS` + mirror + feed `BC-NFC-PVC`) and the plain plastic ladders. Provisional, if Will is silent: drop 25 · 50 $425 · 100 $495 · 250 $595 · 500 $875 · 1000 $1,395.
3. Add CARDMAKER rows to `smart_card_rates` (single-design PVC NFC, wood, steel) and make CARDMAKER the PVC NFC default in the guard, so agent quotes and the site use the same basis.
4. When Hank answers VQR-2026-0163, log it to the cost book.

## Front end (SMARTCARD-PRICE-1, sent 20:35 Lovable clock, build only, Austin publishes)
- Hybrid metal NFC: 25 $229→$625 · 100 $595→$1,195 · 250 $1,195→$2,195 · 500 $2,295→$3,895 · 1000 $4,450→$7,495. The old prices were at or below landed cost (CARDMAKER $6.00 @26 + $30; $3.70 @100 + $45; Vigor $2.50 @200 + $115).
- Wood NFC: 50 $299→$375 · 100 $508→$595 · 250 $1,017→$1,095 · 500 $1,734→$1,795 · 1000 $2,841→$2,895. Basis: CARDMAKER wood $1.30/1.00/0.70/0.60 @50/100/250/500; Ex09 walnut $0.88 @250 + $60; Ex10 bamboo $1.50 @100 + $40.
- Metal, no NFC (12 rows): A matte 0.5 mm becomes 5 $375 · 25 $395 · 50 $425 · 100 $550 · 250 $1,125 · 500 $2,025 · 1000 $3,795. That's 2.5x on CARDMAKER steel (Ex08 $80 @25 + $30; $1.20–1.30 @100 + $45; $1.15 @500 + ~$187 DDP). The other 11 rows were scaled by the same per-quantity factor, so the spread between tiers stays the same.

## Pricing basis, market
- US like-for-like PVC NFC at 100: median $244, range $156–259 (scan 17 Oct). At 2.5x landed, plain PVC NFC sits at about 1.6–2x market. Austin accepts that as premium.
- Vigor real invoice 211199: 250 white NFC PVC, foil + black both sides, $225 DDP.
