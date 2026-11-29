# RFQ PP-WSH-2026-10 (seeding card): status

Started 26 Oct 2026 ~04:40 UTC (Cowork, Austin's chat). DB round `PP-WSH-2026-10-SEED` (the plain code PP-WSH-2026-10 is the earlier Artifact-card round; the emails use "RFQ PP-WSH-2026-10" in the subject or first line). Internal only: never customer-facing.

## Why (Austin, 26 Oct)
"I don't have a problem sending prices and closing deals before vendor pricing comes in… I just send out the pricing in parallel to vendors. If there's a big issue… I will let the client know. If it's small… that was the cost of winning the deal with speed. Use 1562 as a test: set the price, try to win the deal, request costs in parallel, have a listening agent listening for it, then calculate our markup and profit margin, report it back to me, and let me know which vendor you think would be best and why. Include Hank with the other new vendors."

## The job (customer side: never in vendor mail)
QR-2026-1562, Andy @ WASHOUT Design (returning customer, Artifact card PP-2026-0863). **Sold price (sent 26 Oct): $850 for 100, $1,305 for 250** (his 10% code applied to $945 / $1,450). Customer pays → Orders Autopilot.

## Spec sent (same to everyone, no customer name, no artwork)
98 × 61 mm (3.85 × 2.40 in), square corners. Black uncoated colour-through board, 3 sheets bonded 16 + 32 + 16 pt (~1.6 mm). Front: logotype ~60 × 12 mm matte silver hot foil + registered deboss; one line of small text ~45 × 3 mm in the same foil, flat. Back: lightning-bolt pocket ~20 × 38 mm cut through the top two sheets (~1.2 mm deep), matte silver foil on the pocket floor; small logotype ~15 × 6 mm foil + registered deboss. Foil matte silver (Chenhui 123M or equal). Qty 100 / 250 / 500, one design. Asked: price per qty with setup separate, production days, DHL DDP to Clinton Township MI 48036 per qty with weight, build method, photo of similar work. Reply within 2 working days (by Wed 28 Oct).

## Recipients (all from info@, Composio gmail_havel-katik)
| Key | Vendor | Email | Lang | Thread | Status |
|---|---|---|---|---|---|
| V01 | Hank (Shenzhen DT Print), also VQR-2026-0227 | 45948664@qq.com | zh+en | 1a17683b584a4121 (subject ends "(QR-2026-1562)") | sent, silent |
| V02 | Luxury Cards RO (Bogdan) | office@luxurycards.ro | en | 1a11cd1102bc2949 (reply in the Artifact-card thread) | sent, silent |
| V03 | XieChen (Kevin) | info@xiechen-printing.com | zh+en | 1a11cd0fe5d0d1f2 (reply in the Artifact-card thread) | sent, silent |
| V04 | Jinlicai (Ye Huaguan) | jlcprint2006@126.com | zh+en | 1a17683b5a4f4ae0 | sent, silent |
| V05 | Elegante Press LT | hello@elegantepress.com | en | 1a17683bd9ebc6c2 | replied-price 26 Oct (freight in, 14:43 UTC; weight and DDP not stated) |
| V06 | Exkluzivní vizitky CZ (Pavel) | info@exkluzivnivizitky.cz | en | 1a17683bd547d8dc | sent, silent |
| K01 | L-BON Studio (Chungmuro) | lbon8871@naver.com | ko+en | 1a162ea0a1116fa9 (PP-KR thread) | replied-price 26 Oct (PDF quote; per-qty freight asked once) |
| K02 | Hyunsung G&P (foil) | hsg8272@naver.com | ko+en | 1a162ea5727a6ead (PP-KR thread) | declined 26 Oct (no staff for overseas); thanked in-thread |
| K03 | Factory B | sra.choi@factoryb.co.kr | ko+en | 1a162ea696d381af (PP-KR thread) | sent, silent |
| K04 | Jungmoon / Redprint | jungmoon21@naver.com | ko+en | 1a162ea7b413f6c4 (PP-KR thread) | sent, silent |
| K05 | Interpro | interpro93@naver.com | ko+en | 1a162ea8dfbef1ab (PP-KR thread) | sent, silent |
| K06 | Waltz Design (Paju letterpress) | waltzd@naver.com | ko+en | 1a162ea9e0a2dc8e (PP-KR thread) | sent, silent |

Earlier benchmarks for the bigger 4-ply Artifact card (3.75 × 6.15 in), same customer: Luxury Cards RO 100 $450 · 250 $720 + $50 DHL; XieChen CNY 4,500 flat up to 250 + $100; Elegante 100 €825 · 250 €1,275 + DHL. The seeding card is ~40% of the area with one fewer ply, so expect lower.

## Landed cost and markup (how the listener computes)
Landed per qty = vendor price (incl. setup, dies, plates) + freight to the Michigan hub (vendor's DDP if given) + duty if not DDP (China 20%, Korea 12.5% of goods; EU/CZ/RO/LT: flag "duty unknown, est. 0–15%") + $30 fixed + $15 US ground. Convert CNY/EUR/KRW/CZK at today's rate and say which rate.
- Multiple = sold price / landed (100 → $850, 250 → $1,305; 500 not sold, show landed only).
- Gross profit = sold − landed; margin % = profit / sold.
- Austin's floors: 2.5× normal, 2.2× closing. Below 2.2× → flag it in the report as "big issue" (Austin decides whether to tell the customer).

## Price log (listener appends one row per priced reply)
| When (UTC) | Vendor | 100 landed | 250 landed | 500 landed | Lead time | Multiple @100 / @250 | Profit @100 / @250 | Notes |
|---|---|---|---|---|---|---|---|---|
| 2026-10-26 ~06:54 (first reply) / ~07:55 (logged) | Elegante Press (LT), Gmail 1a176fdc92153a29 | $727 excl. freight and duty | $1,255 excl. freight and duty | $1,943 excl. freight and duty | 15 business days after order and payment | 1.17× / 1.04× | $123 (14.5%) / $50 (3.8%) | Quoted EUR 620 / 1,100 / 1,725. Setup in price. FX 1.10 USD/EUR assumed. Superseded by row below. |
| 2026-10-26 14:43 (freight reply) | Elegante Press (LT), Gmail 1a178aaaf3510e1c | $799 excl. EU duty | $1,338 excl. EU duty | $2,053 excl. EU duty | 15 business days after order and payment | 1.06× / 0.98× | $52 (6.1%) / −$33 (−2.5%) | Freight now in: DHL Express EUR 65 / 75 / 100, 3–4 business days. Weight and DDP not stated. EU duty 0–15% not in landed (adds up to ~$102 @100, ~$182 @250). FX 1.10. Big issue at 250, and at 100 it is below 2.2×. |
| 2026-10-26 08:06 (L-BON PDF, Gmail 1a177400f06edeb7) | L-BON Studio (KR), thread 1a162ea0a1116fa9 | ~$433 est. (goods $288 + KR duty $36 + DHL floor $64 + $45) | ~$649 est. (goods $480 + duty $60 + DHL floor $64 + $45) | ~$1,000 est. (goods $792 + duty $99 + DHL floor $64 + $45) | ~7 business days | 1.96× / 2.01× | $417 (49%) / $656 (50%) | PDF quotation_PP-WSH-2026-10_261026.pdf: paper $32/48/96, cutting $8 each, foil + emboss $56/112/208, lamination $48/120/240, die-cut $48/96/144; totals $192 / 384 / 696 ex freight; one-off dies $40 + plate $56 (added once). DHL about $64 per 1 kg is an estimate, not per qty; freight asked in thread. Stock is black gold 450g / 380g, not our 16/32/16pt spec. Big issue both tiers (under 2.2×). Floor numbers: real 250 and 500 freight will be higher. |

## Listener: created 26 Oct 05:31 UTC, `trig_01UZiqkdYNgvwR1RnbRiBmHB` (Haiku, 07:47 + 16:47 UTC, push on; Austin approved)
Cost: ~$0.15/day, under $2 total; it disables itself after the final report or on 2 Nov.
Prompt is stored on the scheduled task (steps 1–6 as created). Live task also says: Hank mail only counts in thread 1a17683b584a4121 or naming VQR-0227 / QR-1562; self-disable via list_triggers by name.

## Log
- 2026-10-26 ~04:40 UTC: 12 RFQs sent (Cowork). Price set on QR-1562 the same morning ($850 / $1,305); customer message sent ~04:50 UTC.
- 2026-10-26 ~07:50 UTC (listener, run 1): Elegante Press (hello@elegantepress.com) priced 100/250/500 in EUR, Gmail 1a176fdc92153a29, thread 1a17683bd9ebc6c2. Freight missing → one reply sent in thread (Gmail 1a17731a95c23303) asking only for DHL DDP to Clinton Township per qty with weight. Internal note queued on quote 574d7937 (agent_commands, key rfq-pp-wsh-1a176fdc92153a29).
- 2026-10-26 ~07:50 UTC (listener): other new mail in the RFQ filter was Hank's threads on other jobs (PP-BRC-2026-10, PP-2026-0551, PP-2026-0675, read-back of 10 jobs). Not this card, not logged.
- 2026-10-26 ~08:06 UTC (listener, run 2 at 16:4x UTC): L-BON Studio (lbon8871@naver.com) PDF quotation (Gmail 1a177400f06edeb7, thread 1a162ea0a1116fa9) read and logged. Per-qty DHL DDP freight asked once in thread (Gmail 1a1791e1b717fb85), Korean first, English below.
- 2026-10-26 ~14:43 UTC (listener, run 2): Elegante Press freight reply (Gmail 1a178aaaf3510e1c, thread 1a17683bd9ebc6c2) logged: freight EUR 65 / 75 / 100. Landed and multiple updated. Still missing weight and DDP confirmation, not chased again (freight was the missing item).
- 2026-10-26 ~14:43 UTC (listener, run 2): Hyunsung G&P (hsg8272@naver.com) declined (Gmail 1a17769f57b04693, staff shortage). Thanked in-thread (Gmail 1a1791e198602260). Status declined.
- Internal notes queued on quote 574d7937 (agent_commands, thread.post, lane customer, status queued): key rfq-pp-wsh-1a178aaaf3510e1c (Elegante freight, landed $799 / $1,338, 1.06× / 0.98×) and key rfq-pp-wsh-1a177400f06edeb7 (L-BON, est. $433 / $649, 1.96× / 2.01×).
- Vendors still silent: V01 Hank, V02 Luxury Cards RO, V03 XieChen, V04 Jinlicai, V06 Exkluzivní, K03 Factory B, K04 Jungmoon, K05 Interpro, K06 Waltz.
- Priced so far: 2 of 12 (Elegante Press, L-BON). Declined: 1 (Hyunsung G&P).
- Report trigger: 3+ priced, or Fri 30 Oct, whichever first. Currently 2 priced. Wed 28 Oct 16:47 UTC nudge to silent vendors still pending.
- Next step: next listener run picks up any new reply, one-line thanks for decliners, and the L-BON freight reply (if it comes) updates the landed row. Only at 3+ priced or Fri 30 Oct does the report go to Austin.
