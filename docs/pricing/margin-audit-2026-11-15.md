# Margin audit · paid orders 16 Oct – 15 Nov 2026 (Cowork, Austin chat, 15 Nov)

Scope: 286 paid orders (not test, not cancelled), $135,272 revenue; 149 from quotes, 137 self-serve. Real vendor costs exist (`order_cost_ledger_v`) for 119 orders only. `order_margin_v` returns nothing and `margin_findings` has never had a row: the existing margin tooling is not wired up (fix = MARGIN-GUARD-2).

Multiple = paid ÷ (ledger cost + $30 fixed). Ledger costs mostly exclude vendor sales tax, so real multiples are a little lower.

## Under 2x on real costs (excluding $8 sample kits, which are marketing)
| Order | What | Source | Paid | Cost | Multiple | Status |
|---|---|---|---:|---:|---:|---|
| PP-2026-1096 | 500 pocket folders 9x12 | QR-1995 | $745 | $748 (4over cart incl. tax) | 0.96x | production, not keyed, amendment drafted |
| PP-2026-1049 | 500 painted-edge cards | self-serve page | $250 | $160 | 1.32x | production |
| PP-2026-0865 | 250 letterpress cards | self-serve page | $410 | $220 | 1.64x | production |
| PP-2026-0853 | 500 soft touch + silver foil both sides | QR-1415 | $615 | $320 | 1.76x | production |
| PP-2026-0950 | 250 clear seal stickers, gold foil | QR-1446 | $279 | $125 | 1.80x | production |
| PP-2026-0908 | 500 black pocket folders (reorder) | QR-1598 | $1,463 | $780 (freight $230) | 1.81x | production |
| PP-2026-0967 | 250 paper bags | QR-1696 | $1,325 | $680 (freight $190) | 1.87x | production |
| PP-2026-0857 | hotel notecards + key sleeves | QR-1487 | $3,010 | $1,485 (freight $355) | 1.99x | production |

Only 1096 is under 1.5x on a quote → amendment rule. 1049 is a self-serve page price (the customer paid the published price; fix the ladder, don't amend). The rest are 1.5–2x → honour, reprice on reorder.

## Patterns
1. **Heavy items lose to freight** (folders, bags, hotel stationery): freight is 25–30% of cost and was under-estimated.
2. **Two self-serve ladders sit under the rule:** painted edge 500 @ $250, letterpress 250 @ $410 (and $340 seen on another order). Austin to reprice (pricing is Austin-only).
3. **Estimates nobody checked:** 13 paid quote orders were priced on estimated / LOW-confidence costs with no real cost on file yet. Biggest: PP-2026-1117 CEO cards $3,285 (LOW), 0924 save-the-dates $2,449, 1043 pull-slide mailer $1,650, 1057 holiday cards $1,620, 1113 thank-you cards $1,095, 0882 notecards $950, 1100 metal member cards $724, 1089 $671, 1017 Christmas cards $625, 0995 NFC $545. Their own estimates say 2–3.7x; the risk is the estimate itself. MARGIN-GUARD-2's backfill re-prices them against real costs as they land.
4. **167 of 286 orders have no recorded vendor cost at all**, so most of the month can't be checked yet. Vendor invoices + the 4over bridge (QUOTE-BRIDGE) fill this.

## Not checkable yet
Non-card quote orders with no posture/estimate on file and no cost: ISO product insert ($2,350), art book ($1,148), Canopia catalogue ($1,077), service menu booklet ($595), door hangers ($595), notebook set ($445). Once PRICE-BOOK-ALL-1 lands, the 4over-able ones get a real cost.
