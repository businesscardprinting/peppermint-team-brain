# Hank's business-card calculator: test (2026-10-14)

Internal only. Vendor costs and margins never go customer-facing.

Austin's question: are we over-quoting paper business cards, and should Hank's calculator (`HANK - Quotation Calculator.html`) become our cost source? Round 1 tested 10 open quotes by hand. Round 2 (same day, Austin asked for a bigger dataset) tested **100 recent quotes** and **181 real Hank invoices**.

**Status:** Austin is leaning toward NOT implementing the calculator and keeping cost-book estimates. The round-2 data supports that. Decision pending his word; nothing built, nothing re-quoted.

## Round 2: 100 quotes + 181 invoices

Method: Hank's calculator ported exactly into SQL, plus a keyword parser that reads each spec (paper, thickness, duplex, foil sides/colours, emboss/deboss, letterpress colours, edges, corners, die-cut, UV, special foil, number of names) and feeds the calculator. Run server-side on the live DB. The parser is approximate on complex builds (it tends to miss add-ons, which makes the calculator look *cheaper*, not dearer), so read medians, not single rows. Excluded: non-card products, sizes above 3.6 × 2.25 in, raised/digital foil, and Quick Ship ladder builds (26 of the 100 quotes; not made by Hank).

### A. Calculator vs what Hank actually invoiced (181 card orders, Mar–Oct 2026)

| Build | Single-design orders | Median calc vs invoice | Multi-name orders | Median |
|---|---|---|---|---|
| Foil only | 37 | **−2%** | 12 | +30% |
| Foil + emboss/deboss | 25 | +27% | 3 | +68% |
| Letterpress | 24 | **+43%** | 6 | +77% |
| 48pt (no LP) | 11 | +18% | 6 | +71% |
| Edge paint/foil | 19 | +11% | 9 | +50% |
| Blind emboss/deboss only | 5 | +7% | 1 | −12% |
| Spot/raised UV | 5 | 0% | – | – |
| Plain / die-cut | 13 | −4% | 5 | −5% |
| **All** | **139** | **+8%** (sum +4%) | **42** | **+52%** |

All 181: median +15%; calculator total $49.0k vs invoices $40.2k (+22%). Only 35–40% of orders land within ±15%.

- Foil-only, plain and UV builds: the calculator matches Hank's bills.
- Letterpress, foil + emboss and 48pt: it runs 20–45% high.
- Multi-name orders: +52%. The calculator charges every name full setup; Hank's real bills share tooling across names.
- For comparison, our cost-book method (Hank's own history) misses by a median 18% with no lean (calibration log, 12 Oct).

### B. 100 most recent card quotes (15 Aug – 14 Oct): 74 Hank-route, 26 Quick Ship ladder excluded

| Segment | Quotes | Markup on Hank-calc landed (all tiers) | at ~250 | Markup on our own estimate | Our est. vs calc | Below 2.5× on calc | Above 3.0× on calc |
|---|---|---|---|---|---|---|---|
| All Hank-route | 74 | **2.67×** | 2.74× | **3.00×** (n=45) | **−4%** | 43% | 38% |
| Not paid | 56 | 2.65× | 2.79× | 3.00× | −3% | 39% | 39% |
| Paid | 18 | 2.67× | 2.44× | 3.02× | −20% | 56% | 33% |
| Foil only | 16 | 2.91× | 3.09× | 2.95× | +9% | 19% | 50% |
| Edge | 9 | 3.06× | 3.42× | 3.14× | +20% | 22% | 78% |
| Foil + emboss/deboss | 11 | 2.67× | 2.27× | 3.32× | −20% | 55% | 36% |
| Letterpress | 22 | 2.27× | 2.46× | 2.84× | −10% | 55% | 18% |
| 48pt | 6 | 2.35× | 2.29× | 2.91× | −17% | 67% | 17% |

Paid quotes with a Hank invoice on file (realized markup = quoted price ÷ actual invoice + $30):

| Quote | Order | Qty | Price | Invoice landed | Calc landed | Realized markup |
|---|---|---|---|---|---|---|
| QR-2026-1297 | PP-2026-0771 | 250 | $445 | $105 | $150 | 4.2× |
| QR-2026-1286 | PP-2026-0756 | 750 | $1,180 | $485 | $430 | 2.4× |
| QR-2026-1261 | PP-2026-0765 | 250 | $445 | $150 | $205 | 3.0× |
| QR-2026-1242 | PP-2026-0770 | 1,000 | $1,695 | $460 | $510 | 3.7× |
| QR-2026-1227 | PP-2026-0742 | 500 | $565 | $225 | $265 | 2.5× |
| QR-2026-1202 | PP-2026-0728 | 250 | $350 | $125 | $165 | 2.8× |
| QR-2026-1168 | PP-2026-0708 | 250 | $310 | $135 | $100 | 2.3× |
| QR-2026-1167 | PP-2026-0707 | 500 | $415 | $150 | $240 | 2.8× |

Median realized ~2.8× on real invoices; the calculator overstated 6 of these 8 jobs (median +25%).

### Round 2 conclusions

1. **No systematic over-quote.** Across 74 quotes our estimate tracks Hank's calculator within −4% (median), our quoted markup is ~3.0× on our own estimate, ~2.7× on his calculator and ~2.8× realized on real invoices. All inside the 2.5–3.3× band.
2. **The calculator is a worse cost source than the cost book.** It is accurate for foil-only, plain and UV builds, but biased high on letterpress, foil + emboss, 48pt and every multi-name job: exactly the premium builds that are our core. Wiring it in as the cost source would push those prices **up**, not down.
3. **Where the close-rate lever is:** the spread, not the average. 38% of quotes sit above 3.0× even on the calculator (edges 78%, foil-only 50%). Paid quotes sat lower at 250 (2.44× vs 2.79× unpaid), in line with the calibration backtest (won 2.83× vs lost 3.40×). Trimming the high tail is the targeted move; a bulk re-quote of everything is not supported.

### Recommendation

- **Don't embed the calculator as the cost source.** Keep cost-book estimates (rule 14).
- Keep the port as a **cross-check only**: flag a quote when our estimate and the calculator disagree by more than 30% on a foil-only/plain build (where it's reliable), and as a reference in Hank conversations ("your sheet says X, you billed Y").
- Ask Hank once whether the sheet is a new price list. If it is, letterpress, 48pt and multi-name costs are going up and the cost book needs to follow.
- Optional, Austin's call (pricing rule): a targeted re-quote of open quotes above ~3.3× on both measures, starting with edge and foil-only builds, plus the public foil-on-black ladder at 500/1,000.

## Round 1: the 10 hand-mapped quotes

Exact Python port (`hank_calc.py`), every input mapped by hand. Landed = Hank production + extras + freight + our $30 fixed. Markup on print price (design/rebuild fee taken out).

| Quote | Customer | Build | Qty | Quoted | Our est. landed | Markup we thought | Hank-calc landed | Markup on Hank calc |
|---|---|---|---|---|---|---|---|---|
| QR-2026-1310 | Daniel @ Swithenbank Diamond | 48pt cotton, antique gold foil 2 sides, gold edges ($195 rebuild in price) | 500 | $1,170 | $300 | 3.2× | $410 | 2.4× |
| QR-2026-1366 | Scott Keating | 32pt black duplex, foil + deboss 1 side, foil edges | 250 | $495 | $175 | 2.8× | $165 | 3.0× |
| QR-2026-1384 | Heather @ Mon Petit Chou | 32pt cotton duplex, champagne foil + deboss 2 sides (public ladder) | 250 | $390 | $168 | 2.3× | $195 | 2.0× |
| QR-2026-1391 | Nikki @ EVERCORE Health | 16pt black, gold foil front (public ladder) | 250 | $290 | $100 | 2.9× | $75 | 3.9× |
| QR-2026-1397 | Surefoot Systems | 32pt smooth duplex, CMYK, copper foil 2 sides, 2 embosses (~$195 rebuild in price) | 250 | $795 | $200 | 3.0× | $260 | 2.3× |
| QR-2026-1401 | Lola @ Studio Twenty Three | 32pt cream cotton duplex, blind emboss, 2-colour back | 250 | $465 | $160 | 2.9× | $170 | 2.7× |
| QR-2026-1404 | Jesse @ Crafthammer Design | 32pt cotton duplex, 2-colour letterpress | 250 | $495 | $180 | 2.8× | $225 | 2.2× |
| QR-2026-1413 | Daniel Ashley MD | ivory cotton + navy duplex, navy LP front, matte ivory foil back | 250 | $525 | $190 | 2.8× | $240 | 2.2× |
| QR-2026-1354 | Manuela @ Princeton Longevity | 32pt cotton duplex, taupe LP 2 sides, emboss, painted edges | 250 | $695 | $220 | 3.2× | $285 | 2.4× |
| QR-2026-1362 | Isabela @ Zact Inc | 32pt cotton duplex, deboss + navy LP front, CMYK back | 250 | $750 | $230 | 3.3× | $210 | 3.6× |

Round 1 read: our estimates ran a median 20% under the calculator; the only clear over-price was the public foil-on-black ladder (QR-1391, 4.6–5.0× at 500/1,000). Round 2 shows the 10 skewed toward letterpress and emboss builds, where the calculator runs high; across 74 quotes the gap is −4%.

Hand-mapped validation (11 orders): foil-only within ±6% (0749, 0723, 0709, 0773); letterpress +40–60% (0768, 0666, 0627, 0771); 48pt foil + edges 2 names +49% (0638); Sirio emboss + edge +96% (0707).

## Gaps and bugs in Hank's tool

- Duplex has 5 prices, not 6: at 5,000 the total goes NaN.
- Silk 16pt: 100 costs $25, 250 costs $20 (likely a typo).
- Qty fallback (note 3) makes 150 cost more than 250 (QR-1413: $250 vs $210).
- 48pt forces the $45 duplex on top of a base that's already 16+32 mounted.
- Multi-name: full setup per name; real bills share tooling.
- Letterpress ($35 @250 per colour) and edge ($35 @250) run above our invoices.
- No soft-touch, suede, linen, mixed-colour duplex, Sirio/Colorplan by name; raised UV only on silk.
- No rule for foil + registered deboss in one hit vs two. One freight rate.

Files: SQL port + parser `claude/pricing/hank_calc_core.sql`; Python port `hank_calc.py` (14 Oct chat workspace).
