# QR-2026-1596 · Don Becker @ Calla Notte · third dual-layer laser card (status)

Updated 24 Oct 2026 ~04:45 UTC (Cowork, Austin's chat). Quote `a265f7e0-0074-4b0e-99ef-8d7a641f5752`. Sister orders: PP-2026-0675 Velvet Copa ($895 @1,000, paid 16 Sep) and PP-2026-0676 Lit Band ($997 incl. $75 foil roll + $27 NDA). Neither is printed yet; the islands/bridges question on those is with Austin (Orders Autopilot threads). Velvet Copa is ASAP, Lit Band not before January.

## SENT (current state)
- **03:45 UTC Quote Autopilot sent first quote** (msg `0b1e827b`): $650/$795/$995, QR in foil, white foil text, renders with phone shown as [phone removed] and the moon moved.
- **~04:40 UTC Cowork resent on Austin's "send it as built"** (cmd `024555f7`, msg `c319b761`), with design proof v1 PDF + hero + macro renders. Told Don what changed and why: QR panel in PMS 3115 C ink, white type = paper knockout, navy PMS 2965 C on both sheets, edge choice, 48pt option, real details in the photos.
- **Prices held at what he'd already seen** (a price doesn't go up after sending; repeat customer whose two orders are late):

| | 250 | 500 | 1,000 |
|---|---|---|---|
| 32pt (our pick) | $650 | $795 | $995 |
| 48pt | $750 | $940 | $1,245 |
| Landed est. 32pt / 48pt | $270 / $315 | $340 / $405 | $440 / $540 |

~2.3× at 1,000 on Cowork's estimate (2.76× on the autopilot's $360). Edges: aqua foil (his ask) / bronze foil / navy paint PMS 2965 C, same price.
- Thread hold `bcb5bad7` released. Ask `b0306435` closed. Handed to quote-closer (gentle follow-ups, no ship dates).

## Build
- Navy = PMS 2965 C printed solid on white board, both sheets, under soft-touch film.
- Top sheet laser cut (script + moon windows). Counters drop out with the windows; the under-sheet leaves counters unfoiled → navy shows, no bridges.
- Under-sheet front: aqua metallic foil (letters, +0.5 mm spread; the 4 tt loops are ~1.2 mm, hold them open) + matte dusty bronze under the moon (target PMS 466 C).
- Back: script aqua metallic foil; QR panel PMS 3115 C ink (decodes to callanotte.com); white type = knockout.
- Measured: logo 79 × 19 mm, no top-sheet slivers under 1 mm, 13 counters (smallest 1.2 mm), moon 3.9 × 4.8 mm.
- Open with Hank (VQR-2026-0255, replaces 0254): navy colour-through top sheet so cut walls stay navy; PMS vs CMYK cost; paint vs foil edges; 32 vs 48pt.

## Files
- On the quote: design proof v1 PDF/JPG, `CallaNotte_render_hero.jpg`, `CallaNotte_render_macro.jpg`.
- Build script: `claude/quotes/qr-2026-1596-calla-notte-build.py`.

## Next
1. Quote Closer: gentle follow-up if he goes quiet; answer questions. No repricing without Austin.
2. Hank VQR-0255: if cost lands above ~$400 @1,000 (32pt), tell Austin; don't reprice Don.
3. On payment: Orders Autopilot asks Don for the vector AI; Tom/Aurora draw cut (CUT spot, window, no bridges) + foil plates per `claude/laser-cut-file-standard-2026-09-28.md`; foil video swatches for aqua (custom roll if no stock match, cost absorbed).
