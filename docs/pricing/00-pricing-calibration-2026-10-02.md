# Pricing calibration, 2026-10-02

Austin asked why autopilot quotes keep coming out "pretty damn high". Three read-only audits ran on 2026-10-02:

| Audit | Question | File |
|---|---|---|
| Cost truth | What does Hank actually charge? | `cost-truth-2026-10-02.md`, `actual-costs-by-family.csv` |
| Quote audit | How did recent autopilot quotes compare to the market, and what won? | `quote-price-audit-2026-10-02.md` |
| Complex-build market | What do luxury competitors charge for multi-foil, foil on black, edges, letterpress and note cards? | `market-complex-builds-2026-10-02.csv`, `market-complex-builds-notes.md` |

These sit alongside the Oct-01 competitor archive (`claude/competitors/price-matrix-2026-10.csv`, `gap-map.md`).

## What went wrong

1. **The cost inputs were inflated.** The quote-builder benchmarks run 50–90% above Hank's real costs on foil work:
   - Foil on black, two sides: +66% to +89%.
   - "Hot foil 2 sides": +62% to +82%.
   - Emboss + foil: +48% to +68%.
   - The worst error is stacking: the skill adds $50–80 for each extra foil pass, and Hank charges about $0–40. A 3-foil, two-sided 32pt black card was quoted by Hank at $65 / $105 / $175 production for 250 / 500 / 1,000 (VQR-2026-0008).
   - Shipping benchmarks are a little high too: Hank charges $15 / $25 / $50.
   - Some benchmarks run low instead: painted edge (−20% to −31%) and flat spot UV.
2. **The full markup was applied on top of that inflated stack.** At 2.4–3.3×, custom quotes landed at 1.6–4.7× the nearest market price, and up to 2× our own website price for the same build:
   - QR-1231 lost as "too expensive".
   - QR-1217 got a budget objection at 1.9× our own site price.
   - QR-1242 was 2.1× our site price until Austin cut it by 49%.
3. **No checks against the market or our own site before sending.** The won-quote bands didn't catch QR-1231.
4. **Other formats were scaled from business-card pricing.** Note cards, postcards and folders had no market comps, and they win 12% against 28% for business cards.
5. **The two-layer upgrade was added by default** to nine builds that didn't ask for it.

What works: orders priced from Hank's real numbers land at a median of **2.55×** sell ÷ (production + shipping + $30), across 206 orders.

## What the market and our win data say

**Premium pricing converts on:**
- runs of 500 or more (49% win), and 1,000 (79%)
- reorders and team or multi-name sets
- foil quotes over $800 (61%)
- our public Quick Ship prices, even at 3× the market median (QR-1239 paid)

**Premium pricing kills:**
- 100-card premium quotes at $250–500 (12–17% win)
- letterpress at $350–500 for 250 cards (0 of 11)
- quotes showing many price points: one price wins 60%, ten or more wins 11%

**Complex-build market bands (A/B grades, median):**

| Build | 250 | 500 | 1,000 | Notes |
|---|---|---|---|---|
| Multi-foil or foil + CMYK, thick stock | $469 | $480 | $605 | |
| Foil on dyed-through black | | | | Mama's Sauce: about $750 at 250, about $847 at 500 |
| Painted or foil edge + foil | $476 | $525 | $863 | |
| Letterpress on cotton, 1 colour | about $300 | about $400 | about $613 | |
| Foil note cards with envelopes | $480 at 100 | $850 at 250 | | |

**Design fees elsewhere:**
- Dolce: $100 layout.
- Sesame: $75–150.
[line removed: company financials]
- Boutiques that include design price at about $550 for 300 cards.

## QR-2026-1027 (Polemarchoi), as a worked example

| | Value |
|---|---|
| Real landed cost | About $435 for both sets (range $375–490): Set 1 about $183, Set 2 about $220 |
| Price | $1,800 (Austin, 2026-10-02) |
| Multiple | About 4.1× |
| Market | Boutique 2-foil on black is about $700–850 per 500, so about $900 per set here is at the top of that band |
| Justification | The price includes a full vector rebuild: urn mark, bull, logos, foil layers |

Kept at $1,800: the customer already accepted this price level and is ready to buy. Confirm Hank's real cost before production. The white underbase on dyed black is the least-evidenced cost line.

## Proposed pricing method (v3, for Austin's approval)

1. **Cost.** Use Hank's actual cost table (`actual-costs-by-family.csv`), not stacked benchmarks.
   - Each extra foil pass is +$0–40.
   - Shipping is $15 / $25 / $50.
   - For a new build, ask Hank first when the quote is over $1,000.
2. **Two anchors, priced inside them.**
   - **Floor:** 2.5× landed, the existing rule.
   - **Anchors:** (a) our own site price for the same or nearest build; (b) the A/B market median for that build.
   - **Target:** 1.0–1.3× the market median for custom multi-process work, never above 1.5×. Never above our own site price for the identical build.
   - Inside that window, go higher on runs of 500+, multi-name sets, reorders and brand accounts, and lower on 100-card premium runs.
3. **100-card premium runs.** Show 100 only when the customer asks for it. Lead with 250, and price it within 1.2× the market median.
4. **No default upgrades.** Two-layer cards, emboss and edges go in as "+$X" lines, not baked into the recommended build.
5. **Design work.** For rebuild-heavy jobs (low-res art, illustrations, logo redraws), name it in the quote as included design work worth about $150–300. That justifies the premium and makes the value visible.
6. **Market check before sending.** Each autopilot quote logs: landed cost, multiple, nearest site price, nearest market median, and the ratio to each. Anything over 1.5× market or over our site price goes back for repricing before it is sent.
7. **Self-improving loop.** A weekly calibration run:
   - re-pulls Hank's costs (and invoices, once uploaded);
   - recomputes win rate by build family × price ratio to market;
   - nudges each family's target ratio up or down: up where we win above 50%, down where we win under 20% at the current ratio;
   - logs changes in `claude/pricing/calibration-log.md`.

## Open questions for Austin

- Does the $2,800/month fixed payment to Hank (Jul–Dec 2025) still apply? If so, it adds about $65–70 per order to real cost.
- Approve v3 so it replaces playbook section 4 and the quote-builder benchmark tables?
