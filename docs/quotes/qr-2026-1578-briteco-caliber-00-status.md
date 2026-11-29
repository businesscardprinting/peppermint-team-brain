# QR-2026-1578 · Kyle Thacker @ BriteCo · "Caliber" watch-protection NFC card + presentation folder · 00-status

Updated 23 Oct 2026 ~15:25 UTC (Cowork, Austin chat). Thread owner now: Quote Autopilot (follow-ups only; inbox note written). Vendor round: PP-BRC-2026-10.

## Customer
- Kyle Thacker, kyle.thacker@brite.co, America/Chicago. Google Ads lead → booked consult (row `13f42754`, now `completed`, linked to the quote). Gemini notes: info@ Gmail `1a16943d3195914a`.
- BriteCo: jewelry + watch insurtech, Evanston IL, ~43 staff, ~$17M raised, Hannover Re backed (Firecrawl read 23 Oct) → established company band, 3.0×.
- Program "Caliber": protection plan for luxury watches. Jeweler sells the policy, hands the customer a shrink-wrapped folder with an NFC card; tap → account page (unique URL per card, app.brite.co/<slug>, CSV from BriteCo, pre-encoded at the factory; no US-side encoding).
- Rollout: 1 beta jeweler in 2–4 weeks, 3 more early Q1; pilot ~1,000 cards across 5 jewelers.
- Design (from the call): solid black both sides, reversed-out text in gold or white/silver. Artwork NOT received yet (only calendar accepts in the inbox at quote time).

## Sent 23 Oct ~15:15 UTC (quote.send `a9add97f`, msg `66a311e5`, emailed `01a16954…`)
Bundle quote, USD, ground to one US address included, digital proofs, about 4 weeks from proof approval. Unique-URL programming + lock + tap test baked into the card price (not line-itemed, Austin's call).

| Line | 100 | 250 | 500 | 1,000 | Landed est. (LOW-MED) |
|---|---|---|---|---|---|
| Metal + PVC hybrid, mirror gold (pick) / mirror silver choice, same price | $2,195 | $3,995 | $6,895 | $11,895 | $720 / $1,337 / $2,305 / $3,955 |
| Solid dark walnut NFC, gold foil | $895 | $1,545 | $2,395 | $4,095 | $295 / $513 / $795 / $1,365 |
| Folder 10x7 → 5x7, 16pt black, 2-side gold foil, corner slits, card inserted + shrink-wrapped | $1,095 | $1,495 | $2,195 | $3,495 | $355 / $488 / $715 / $1,160 |

- 1,000 kits (hybrid + folder) = **$15,390** (quoted_amount set by SQL). All ~3.0× on landed.
- Cost basis: CARDMAKER 21 Oct price list (hybrid brushed $4.50/3.50/3.30 @100/250/500; wood UV $1.05/0.95/0.75; DDP 65/132/200) + estimates for mirror PVD + black coat + laser reveal (+~$0.90), encoding (+$0.10), foil setups, folder + kitting (~$0.35/kit). POSTURE + ART READ in the quote's internal notes.
- Guard: smart-card margin check flagged hybrid 500/1,000 "low_confidence" (no rows for this build), not blocked. Gotcha: `cost_basis_cents` on set_options/send must be the main option's basis, not the sum of all lines, or the floor check reads 2.3× and parks it.
- Attachments: 2 NB Pro renders (folder + gold hybrid hero; wood vs metal) + 3 concept flats (hybrid A/B, wood, folder outside/inside). Macro rejected in QA (logo mark drifted). ElevenLabs flow `wAZ8KsZ8hIMm1Tup0GqF` (6 gens ≈ $2.90).
- Asked Kyle: mockups, gold vs silver, one ship-to or the jeweler list, beta in-hands date.

## Vendor round PP-BRC-2026-10 (sent 23 Oct ~15:17 UTC from info@, ZH first + EN, reply by Mon 26 Oct 18:00 Beijing = 10:00 UTC)
Scope asked of card makers: A1 hybrid mirror gold, A2 mirror silver, B walnut, C folder, D insert + shrink-wrap, unique URL encoding + lock + 100% read test, air DDP MI 48036, 100/250/500/1,000/2,500, 13 numbered questions (method for mirror gold, hybrid build + read range, wood gold method, paper/foil brands + sample books, first-card photo + tap video, MOQ/terms, in-house vs outsourced). 4 rasters attached (client logo visible, no client name in text).

| Vendor | Thread | Why |
|---|---|---|
| CARDMAKER (Will) | `1a169565c622c477` | approved PVC NFC default; metal, wood, hybrid; fastest; NNN being stamped |
| Vigor (Barry) | `1a169566867b606c` | long-time PVC factory, cheapest hybrid at 200+ ($2.50 + DDP), metal via partner |
| RFIDup (Jason) | `1a16956755ca735e` | CRM primary for hybrid metal+PVC (in-house, 8-stage QC) |
| Union Smart (Bella, cc Kary) | `1a16956812060989` | ISO factory, PVC/NFC/wood |
| Vistarts (Bella) | `1a169568db843a3d` | metal specialist |
| Foison (Nicole) | `1a1695699dacb03a` | metal specialist |
| Strong Man Golden Card | `1a16956a8aadd108` | metal maker (likely behind Vigor's metal); new `vendor_directory` row `strongman` |
| Mind IoT | `1a16956b57aaba18` | #1 wood NFC on Alibaba scan |
| ZF / Zhanfeng (Lucy) | `1a16956c1ae7db55` | verified PVC/NFC factory |
| RZX (Leon) | `1a16956cb515c799` | wood NFC |
| Hank | `1a169571252eadd9` | folder C + kitting only (171M / 104 gold), DHL to Handy |

Logged: `vendor_rfq_rounds` PP-BRC-2026-10 + 11 `vendor_rfq_recipients` (status `no-reply`). Not sent: Nexqo, Xinye (tags/labels, not this build), CLF (never again), JLC (no contact on file).

## Vendor recommendation (pre-replies; metrics = quality · turnaround · profit)
- **Pick: CARDMAKER as the prime for cards + kitting.** Real factory with documents, shortest production of the shortlist (plastic 7–8 wd, hybrid ~2 weeks), already quotes hybrid, wood and metal from one line, firm price list in hand, NNN being stamped. One maker for card + insert + shrink-wrap removes a US handling step.
- **Runner-up: Vigor**, best on profit at 500+ (hybrid $2.50 @200 vs CARDMAKER $3.50 @250) and the longest quality track record, but slower (13–14 wd) and the metal is outsourced. If Vigor's mirror-gold hybrid lands ≥15% under CARDMAKER at 1,000, it wins on profit.
- **Folder:** Hank unless a card maker shows a black-board + foil sample at his level (paper/foil craft is his strength; card makers rarely run fine foil on 16pt black board).
- **Quality gates before any order:** first-card photo + tap video, mirror-gold scratch test, read range through the PVC, encoding log (CSV row ↔ chip UID, 100% read test) so no jeweler hands out a dead or wrong link.
- Scoring when offers land: quality 40 / turnaround 25 / profit 35 (RFQ-DESK kickoff default). Awarding a hybrid/wood maker that isn't CARDMAKER/Vigor = new vendor = Austin's gate.
- Profit at 1,000 kits on today's estimate: sell $15,390, landed ~$5,115 → ~$10,275 gross (3.0×).

## Next
1. Mon 26 Oct 10:00 UTC onward: Quote Autopilot logs offers into `vendor_rfq_recipients`, posts the comparison + pick to Needs you (Austin's award).
2. Kyle replies (mockups / gold-silver / ship-to / beta date) → Art Read, rebuild flats from his art, requote if spec moves; reprice down only if firm landed is ≥10% under the estimate, never under 2.5×.
3. If the beta jeweler needs cards in under 4 weeks: split a first 100 ahead (air both legs), quote the rush separately.
4. On award: production plan + vendor packet (plan sheet, approved proof, render, CSV) and a read-back before production.
