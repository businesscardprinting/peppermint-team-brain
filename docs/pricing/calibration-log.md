# Pricing calibration log

Newest first. One entry per weekly run, written by the "Peppermint pricing calibration (weekly)" scheduled task (Mondays). Runbook: `claude/pricing/calibration-runbook.md`.

## 2026-10-19: weekly run (scheduled task)
**Cost book:** 26 rows added to `cost_observations` (now 277 costed Hank orders; Hank vendor-quote tiers 53 and CLF rows 10 in total).
- **14 Hank orders** costed since last run: hot_foil 7, spot_uv 2, noncard 2, raised_foil 1, letterpress 1, std_or_unknown 1.
- **12 vendor-quote tiers** (both Hank, both classed `noncard` so they don't move the card medians):
  - VQR-2026-0092: custom bee-shaped die-cut fold, 32pt dyed-black duplex with gold hot foil. Build A/B, 4 tiers at 50 / 100 / 250 / 500 ($130 / $135 / $160 / $245 landed).
  - VQR-2026-0110: 5×7 flat card, gold + silver hot foil both sides. 16pt soft-touch, 4 tiers at 50 / 100 / 150 / 200 ($240 / $260 / $260 / $275 landed). 32pt upgrade, 4 tiers ($255 / $270 / $290 / $310 landed).
  - The vendor gave **landed totals including the $30**, with no production/freight split and no `tiers` array. Stored as production = landed − $30 and freight = 0, so landed still computes correctly.
- **Skipped:**
  - VQR-2026-0003: still mangled (qty 150100, notes give no real quantity). It will keep showing up each week until someone fixes the qty on that VQR.
  - VQR-2026-0092 "build C" (4 tiers: $115 / $120 / $140 / $215): the specs describe only builds A and B, so I could not classify it.
- The table also grew by about 10 Hank VQR tiers and 8 `clf_pi` rows this week from outside this run (the RFQ-to-cost-book flow, presumably). I did not touch them.

**Drift (median landed per quantity bucket, vs last week's log):** nothing moved more than 15%.
- hot_foil @250: $132.50 → $130 (−2%, n 42 → 46).
- letterpress @1,000: $410 → $460 (+12%, n 4 → 5).
- spot_uv @500: about $205 → $235 (+15%, n 4 → 5). Borderline on 5 orders. Last week's log tracks only a few cells, so this one is my estimate from payment dates, not an exact before/after.

**Backtest** (quotes 19 Mar to 9 Oct, 864 quotes, 523 scored card quotes; 276 Hank orders, 202 usable single-set):

| Test | Last week | This week |
|---|---|---|
| A2: stacked benchmark vs real cost (multi-process) | off 49%, +45% high (n=91) | off 46%, +43% high (n=95) |
| A2: Hank-history median vs real cost | off 18%, no lean | off 17%, no lean |
| C: Hank cost × k, predicting paid price | ×2.59, miss 26% (n=167) | ×2.64, miss 28% (n=176) |
| C: market × k, predicting paid price | ×1.30, miss 53% | ×1.36, miss 55% |
| B: AUC, price ÷ Hank cost | 0.63 | 0.63 |
| B: AUC, price ÷ market | 0.58 | 0.57 |
| B: median multiple, won / lost | 2.83× / 3.40× | 2.80× / 3.46× |

- Stable. The cost book keeps beating the stacked benchmark by a wide margin. Test A (all builds): Hank history is off 17% vs 21% for the old benchmark.
- The market comps are still a poor predictor of what customers actually paid (miss 55%).
- The won-vs-lost gap holds at about 0.65×.
- Market bands came from the archived file `market-bands-2026-10.csv` (restored from Drive for this run, project doc is only a stub).

**E (segments, win rate and gross profit per quote sent, vs last week):**

| Segment | Markup | Win | GP / quote | n | Last week |
|---|---|---|---|---|---|
| Personal email | < 2.5× | 23% | $25 | 77 | 25%, $29 |
| Personal email | 2.5–3.0× | 20% | $81 | 30 | 26%, $87 |
| Personal email | 3.0–3.5× | 26% | $76 | 31 | 23%, $78 |
| Personal email | 3.5×+ | 11% | $88 | 89 | 11%, $80 |
| Company domain | < 2.5× | 49% | $39 | 81 | 50%, $36 |
| Company domain | 2.5–3.0× | 31% | $83 | 39 | 29%, $73 |
| Company domain | 3.0–3.5× | 34% | $131 | 35 | 30%, $118 |
| Company domain | 3.5×+ | 20% | $156* | 132 | 20%, $149* |

\* Same caveat as before: this bucket mixes in complex jobs whose cost the family median understates.

- Company 3.0–3.5× is still the best in-band earner and its win rate rose to 34%.
- Solo 2.5–3.0× dipped to 20% (n=30). That is a thin cell and is within noise of last week's 26%. No evidence yet that the lower solo band wins more.
- **Rule 14 effect (too early to read):** the 40 scored quotes sent on or after 10-05 won 15% at a median 3.81× estimated Hank landed, against 27% and 3.20× for earlier quotes. These quotes are only 10–14 days old, so most have not had time to convert. Treat it as a placeholder and look again next week and the week after.

**POSTURE compliance (quotes sent 10-12 06:35 to 10-19 04:09 UTC):** **75 of 96 (78%) carry some POSTURE line.** That is under the 80% bar. QR-2026-1420 (invoice) is excluded.
- **A real line (not a stub): 70 of 96 (73%).** Five lines are placeholders: QR-2026-1461 ("POSTURE + ART READ posted.") and QR-2026-1488, 1489, 1490, 1491 (each reads only "POSTURE note); 2 renders; VQR/RFQ hand-emailed.").
- **Exact `POSTURE:` prefix** (what the runbook query counts): 50 of 96 (52%), up from 28 of 93 (30%) last week. Autopilot lines still use `POSTURE 2026-10-xx …` or `POSTURE (quote-autopilot …)`.
- **Last 3 days:** 32 of 43 (74%).
- **Missing (21):** QR-2026-1390, 1403, 1405, 1439, 1440, 1442, 1444, 1445, 1446, 1447, 1449, 1453, 1455, 1457, 1458, 1463, 1468, 1485, 1486, 1492, 1493.
  - 15 of the 21 were stamped within seconds of each other in batches (10-15 17:45, 10-15 22:44, 10-16 15:27, 10-18 03:47, 10-19 04:09). That looks like a bulk send or requote path that never writes the line.
  - The two newest, **QR-2026-1492 and 1493, went out this morning without one.**
- **Hard fails:**
  - Basis "benchmark" with 3 or more cost-book matches: 0.
  - Off-band markups: I only spot-checked the markup column. QR-2026-1466 at 3.55× states a reason (+0.3× design rebuild). QR-2026-1411 (2.5× on an "established" read) and QR-2026-1475 (2.5× on a small-business read) look under their band, and I could not see a reason in the first 250 characters of the line. Worth a look.

**Proposals for Austin (nothing applied; pricing is Austin-only):** two cells trip the band triggers. The family and customer-segment totals do not (personal email 19%, n=227; company domain 31%, n=287).
[line removed: company financials]
[line removed: company financials]
3. **Ladder flag (pricing-only, from the market-band file).** The public raised-foil and raised-spot-UV ladders double from 500 to 1,000 ($190 → $380 and $180 → $360), so there is no volume discount at 1,000. At 1,000 that is 2.2× the market median for raised foil on soft touch and 1.5× for raised spot UV on soft touch (3.0× on the custom spot UV build). This echoes the 10-09 inbox note. Austin's call; I have changed nothing.
4. **Watch (no action):**
   - raised spot UV, company domain: n=17, 41% win, **−$15 per quote**, median 0.67× estimated Hank landed. These sit below the estimated cost. They are mostly public-ladder or fast-line quotes, so it is probably the cost basis again.
   - raised spot UV, personal email: n=17, 18% win, $6 per quote (no longer under the 15% trigger).
   - thick 32pt, company domain: n=14, 43% win, $251 per quote (one quote short of a trigger).
   - std 16pt, company domain: n=16, 44% win, −$6 per quote.
5. **POSTURE (wording and path fixes, not rule changes):**
   - find the bulk send and requote path that skips the line, then make every autopilot and Cowork chat write the exact `POSTURE:` prefix.
   - the 5 stub lines ("POSTURE note);…") should hold the real read, landed cost and markup.
6. **Runbook upkeep (I did not edit it):**
   - the step 3 query uses `{0,400}`, which Postgres rejects (the regex limit is 255). Use `{0,250}`.
   - step 1b assumes a `tiers` array. VQR-2026-0092 and 0110 came back as `landed_incl_30_*` maps instead.
   - the POSTURE check should count `POSTURE` case-insensitively, as this run did, or fix the writers first.

**Watch next run:** whether QR-2026-1492 / 1493-type bulk sends get a POSTURE line; the rule-14 cohort (quotes sent on or after 10-05) as it ages past 14 days; Quick Ship trade-cost sample for raised foil; spot-UV and emboss cost-book depth; VQR-2026-0003 qty fix; VQR-2026-0092 build C.

## 2026-10-12: weekly run (scheduled task)
**Cost book:** 44 rows added to `cost_observations` (now 262 costed Hank orders + 33 vendor-quote tiers).
- **28 Hank orders** (PP-2026-0626 to PP-2026-0773, costed since last run): hot_foil 12, letterpress 7, thick_32pt 3, noncard 2, other_material 2, raised_foil 1, std_or_unknown 1.
- **16 vendor-quote tiers:**
  - VQR-2026-0022 (Hank): 32pt dyed-black duplex and 48pt triplex, foil + deep deboss. 6 tiers at 1k / 2.5k / 5k, hot_foil.
  - VQR-2026-0057 (Hank): build C, 2×3 in, soft-touch duplex + raised UV. 4 tiers, spot_uv. Build D, 32pt uncoated. 4 tiers, thick_32pt. Production and freight were split from the vendor's factory and ship lines.
  - VQR-2026-0011 (CLF): 4×6 frosted plastic, 0.38 mm and 0.76 mm. 2 rows, other_material, with the 0.76 mm upcharge and freight read from the notes.
- **Skipped:** VQR-2026-0003. Its tier quantity is mangled (150100), and the notes give no real quantity, so it will show up again every week until someone fixes the qty on that VQR.

**Drift (median landed, per quantity bucket):** no card family moved more than 15% in any cell with n ≥ 5.
- hot_foil @250: $150 → $132.50 (−12%, n 35 → 42). The new 250-card orders came in cheap, at $95–145 landed.
- letterpress @1,000: $360 → $410 (+14%, n 3 → 4).
- noncard @500 swung −53% on n 3 → 5. That is small-sample noise.

**Backtest** (quotes 12 Mar to 2 Oct, 782 quotes; 262 Hank orders, 189 usable single-set):

| Test | Last week | This week |
|---|---|---|
| A2: stacked benchmark vs real cost (multi-process) | off 45%, +43% high | off 49%, +45% high (n=91) |
| A2: Hank-history median vs real cost | off 21%, no lean | off 18%, no lean |
| C: Hank cost × k, predicting paid price | ×2.47, miss 28% | ×2.59, miss 26% (n=167) |
| C: market × k, predicting paid price | ×1.32, miss 56% | ×1.30, miss 53% |
| B: AUC, price ÷ Hank cost | 0.63 | 0.63 |
| B: AUC, price ÷ market | 0.59 | 0.58 |
| B: median multiple, won / lost | 2.54× / 3.10× | 2.83× / 3.40× |

- **About B:** both multiples rose because the cheaper new hot-foil orders lowered the cost denominators and the window rolled forward. The won-vs-lost gap holds at about 0.6×.

**E (segments, win rate and gross profit per quote sent, vs last week):**

| Segment | Markup | Win | GP / quote | Last week |
|---|---|---|---|---|
| Personal email | < 2.5× | 25% | $29 | n/a |
| Personal email | 2.5–3.0× | 26% | $87 | 30%, $95 |
| Personal email | 3.0–3.5× | 23% | $78 | 15%, $54 |
| Personal email | 3.5×+ | 11% | $80 | 11%, $80 |
| Company domain | < 2.5× | 50% | $36 | 47%, $39 |
| Company domain | 2.5–3.0× | 29% | $73 | 24%, $64 |
| Company domain | 3.0–3.5× | 30% | $118 | 28%, $111 |
| Company domain | 3.5×+ | 20% | $149* | 17%, $143* |

\* Same caveat as last week: this bucket mixes in complex jobs whose cost the family median understates.

- The bands still hold. Company 3.0–3.5× is the best in-band earner. Solo customers earn about the same per quote at 2.5–3.0× and 3.0–3.5×, but win more often at the lower band.
- None of the 10-05 to 10-12 quotes are in this backtest yet (the 10-day buffer keeps them out), so the rule-14 effect shows up from next week.

**POSTURE compliance (quotes sent 10-05 to 10-12):** **79 of 93 (85%)** carry a POSTURE line. Invoices QR-2026-1153 and 1302, and test quote QR-2026-1293, are excluded.
- **Missing:**
  - **9 legacy quotes:** QR-2026-1145, 1160, 1161, 1171, 1172, 1181, 1234, 1253, 1292. These were priced before rule 14 and re-stamped `quoted_at` on 10-05 at 06:04–06:05. QR-2026-1161 also got an autopilot requote at 20:50 with no line.
  - **5 fresh quotes:** QR-2026-1328 (reprint opened from an order, 10-07), QR-2026-1351 (Cowork / Austin chat, Vivaire, 10-09), and QR-2026-1362, 1363 and 1364 (autopilot batch, 10-10 03:09). That batch states "~3.0×" but has no read and no landed cost.
  - Without the legacy batch, compliance is 79 of 84 (94%).
- **Format drift:** only 28 of 93 (30%) use the exact `POSTURE:` prefix the runbook query checks, and only 5 of 56 since 10-07. The autopilot now writes `POSTURE 2026-10-07 · read: …` or `POSTURE (Autopilot …):`. Only 19 of 93 lines name a `basis`. The runbook regex undercounts, and automated QA that parses rule 14d will miss these lines.
- **Hard fails:**
  - Basis "benchmark" where the cost book has 3 or more matches: 0.
  - Off-band markups: every one I spot-checked gave a stated reason. Examples: QR-2026-1297 at 3.9× (held by the $300 GP floor), QR-2026-1307 at 2.1× (public ladder), QR-2026-1313 at 2.9× (site ceiling).

**Proposals for Austin (nothing applied):**
1. **No band change this week.**
   - No family or customer segment as a whole crosses the trigger. Family win rates run 17–41%; personal email wins 19% (n=206) and company domain 30% (n=256).
   - One family × segment cell trips the "under 15%" rule: **raised spot UV, personal email, n=16, 12% win, GP $11 per quote.** Those quotes already sit at a median 1.29× estimated Hank landed, which is below every band, so a lower band would not help. Price isn't the lever here; the spot-UV cost basis is suspect (paid spot-UV orders show only 1.49× Hank cost). Proposal: Ask vendor on every spot-UV build until that cost book has 15 or more rows, then re-test.
2. **Watch: raised foil, company domain, n=14, 57% win.** One more quote and it trips the "raise" trigger. Most of these went through the Quick Ship line rather than Hank, so a Hank-cost multiple misstates the margin. Measure it against Quick Ship trade cost before proposing any raise.
3. **POSTURE format:** have the quote autopilot (and Cowork chats) write the exact rule-14d prefix `POSTURE: read=… · landed=$X @qty (basis: …) · markup=… · comp=… · rec=…`. This is a wording fix for the agents, not a rule change.

**Watch next run:** the first rule-14 quotes enter the backtest window (quotes sent on or after 10-05); spot-UV and raised-foil cells; whether the autopilot's POSTURE prefix is fixed.

## 2026-10-05: baseline (Cowork, Austin chat)
**Cost book:** `cost_observations` loaded with 234 costed Hank orders (Mar–Sep 2026) and 17 VQR tiers.

**Backtest (Mar–Sep 2026 quotes and orders):**
- **A2 (multi-process builds, cost):** the stacked benchmark was off by a median 45%, running +43% high. The Hank-history median was off by 21%, with no lean either way.
- **C (predicting the paid price):** Hank cost × 2.47 missed by a median 28%; web market × 1.32 missed by 56%.
- **B (won vs lost, AUC):** price ÷ Hank cost 0.63; price ÷ market 0.59. Won quotes had a median 2.54× landed; lost quotes 3.10×.
- **E (segments):**

| Segment | Markup | Win rate | Gross profit per quote sent |
|---|---|---|---|
| Personal email | 2.5–3.0× | 30% | $95 |
| Personal email | 3.0–3.5× | 15% | $54 |
| Personal email | 3.5×+ | 11% | $80 |
| Company domain | < 2.5× | 47% | $39 |
| Company domain | 2.5–3.0× | 24% | $64 |
| Company domain | 3.0–3.5× | 28% | $111 |
| Company domain | 3.5×+ | 17% | $143* |

\* The 3.5×+ company bucket mixes in complex jobs whose real cost the family median understates. Treat it as noise until the cost book has better per-build matches.

**POSTURE compliance (quotes sent 10-02 to 10-04):** 1 of 16 (6%). From today, rule 14 makes the POSTURE line a hard fail.

**Bands set (casebook rule 14):**

| Customer | Markup | Max closing discount |
|---|---|---|
| Solo | 2.5–2.8× | 15% |
| Small business | 2.8–3.2× | 10% |
| Established company | 3.0–3.5× | 5% |
| Luxury brand | 3.3×+ | 5% |
| Agency | 2.5× | none |

**Watch next run:**
- POSTURE compliance on the first week of quotes;
- whether solo-band quotes win more;
- whether the cost-book confidence is too thin for `emboss`, `painted_edge` and `spot_uv` (n under 15 each).
