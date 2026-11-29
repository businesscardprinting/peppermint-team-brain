# QR-2026-1847 · Kendal @ JNS Commercial Cleaning · Dan Angel cards · 00-status

Updated 7 Nov 2026 ~13:50 UTC (Cowork fork "jns-dan-proof", Austin asked in chat: "new quote for their regular spec, proof with prepress, send the client the proof on the quote").

## State
- **Quote already existed:** QR-2026-1847 (`d369306e-edd1-408c-8d61-a56cb7ca3f60`), opened by Kendal 6 Nov ("re-order with new employee info… lets get 200"). Quote Autopilot sent prices 6 Nov 23:00 UTC: 100 $105 · **250 $140 (pick, covers 200)** · 500 $180 (essential-raised-spot-uv ladder, reorder). No new quote created (would have been a duplicate).
- Link: https://www.printpeppermint.com/quote/QR-2026-1847?t=776623c8-1e84-4a05-8966-1e0f785179c2
- **Proof v1 SENT** 7 Nov ~13:45 UTC to kendal@jnscleaning.com from info@ Gmail (msg `1a1b63c849aa8897`), signed Peppermint Prepress. `thread.post` was blocked twice (own thread hold, then weekend hours guard), so it went by Gmail per `override-2026-11-03-live-sends-go-through-quote-thread.md` and is mirrored on the quote thread (`automation='gmail_sync'`). Blocked cmds `d0cc2957`, `f8da0a2a` set rejected.
- Handoff → quote-closer (internal note + agent_inbox_notes).

## Build (spec of record = PP-2026-0388 v003, approved 6 Jul 2026)
- 3.5 x 2, 20pt soft touch, 4/4 CMYK, raised clear UV on the front logo. Page 270 x 162 pt (1/8 in bleed, June as-built, kept for an exact reorder).
- Front CMYK + UV mask: byte-identical to June files.
- Back: June vector with only the name, cell and email glyphs replaced. Name = Montserrat Bold 9.47 pt (fitted to June's outlines, 0.06 pt RMS). Cell digits reuse June's own digit outlines; the "1" set in Montserrat 200 at fitted metrics. Email reuses June's "Dan" + "@jnscleaning.com" outlines. All outlined, DeviceCMYK only (C88 M54, K75, band C8 M6 Y6 as June).
- Text check: Dan Angel / Account Manager / c: [phone removed] / o: [phone removed] / Dan@jnscleaning.com.
- Plates on the quote (internal storage, quote-attachments): `messages/d369306e-…/agent-1794058881026-QR-2026-1847_FRONT_1-CMYK_v01.pdf`, `…-1794058886321-QR-2026-1847_FRONT_5-RAISEDUV_v01.pdf`, `…-1794058890951-QR-2026-1847_BACK_1-CMYK_v01.pdf`. Rename to the PP number at checkout.
- Proof (customer rasters): `…-1794058613334-JNS-Dan-Angel-proof-v1.jpg`, `…-1794058615891-JNS-Dan-Angel-proof-v1.pdf` (page 2 = Production Key).

## Open
1. **Office line:** kept [phone removed] (Danny's card / company line). Asked Kendal to confirm. Not in Austin's text.
2. Quantity: she asked 200; we steer to 250 @ $140.
3. On approval + checkout: Orders Autopilot uses the plates above (no rebuild). Designer grade on the Review Desk was not filed (no order/proof row yet; quote-stage proof).

## Next step
Quote Closer answers Kendal's reply. If she changes the office line, rebuild the back (`/home/claude/jns/work/build_back.py` method: drop units, reuse June glyphs) as v02.
