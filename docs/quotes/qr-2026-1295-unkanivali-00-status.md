# QR-2026-1295 Jeremy Taylor @ UNKANIVALI: holographic trading cards, status

Quote id `96dbcf97-12af-493d-adc9-b2a5c83f82ad` · artist@unkanivali.com · in-hand **Nov 15 hard** (Miami Art Week Dec 2). Case study draft: `claude/case-studies-2026-10-07/00-status.md` (CS-UNK-1).
**Thread owner:** Cowork (Austin) since 7 Oct; on 10 Oct Cowork relayed Austin's Telegram to the Quote Autopilot, which sent the rainbow-only requote (top section). Next reply: whoever Cowork assigns; default Quote Autopilot.
New rule from this job: `claude/agent-ops/override-2026-10-07-quote-now-vendors-48h.md` (quote now, vendors 24–48 h, special-order foil priced in, don't drop regions).

## 10 Oct 06:40 UTC: rainbow-only requote SENT (Quote Autopilot, on Austin's Telegram via Cowork relay 5a4f50ab): $1,295 / $1,150
- **Jeremy 03:08 UTC:** about $1,000 shipped was his limit; keep the rainbow frame on the rare, drop the clear holo over the art; 5 commons × 20; updated print files almost done (not received yet).
- **Austin (Telegram 05:34 UTC, relayed):** "Offer him a cheaper price... I think $12.95 or something like this. I think it's enough." Read as ~$1,295 total.
- **Sent** (`quote.set_options` `961e058c` → `quote.resend` `3c68ed08`, msg `20376c9a`): **$1,295** 40 rainbow-frame rares + 5 commons × 20 (recommended) · **$1,150** with one common design × 100 · original two-foil $1,895 kept unrecommended. No render (art flat now; his new files pending; customer-art upload to the render service was blocked this run). Duplicates: none.
- **Margin read:** Hank cost book ≈ $500 landed → 2.59× / ~3.0×. On the network numbers (Card Orders commons ~$230 + XieChen rare ~¥2,100 + $120 DHL) ≈ $690 → ~1.9× / ~1.7×. Austin's number; if Hank lands above ~$520, it's thin but already his call.
- **Hank VQR-2026-0049** due today 12:00 UTC (clear-only / rainbow-only Card B). Reprice down only if ≥10% under; never up.

## 9 Oct 16:00 UTC: C2 requote SENT on Austin's word (Cowork): $1,895 / $1,725
- **Austin (chat, ~15:50 UTC):** "Go ahead and send this guy an offer ... keep it a little bit of a premium since it's kind of a special order." Wins over the Mon timer.
- **Repriced on the real network numbers, not the cost book** (the $1,435 cost-book price would be ~1.9× on what vendors actually quoted):
  - Commons 5×20 ganged ≈ $230 (Card Orders $139 for 110 single design + est. extra designs, + ground)
  - Rares 40 ≈ $483 (XieChen ¥2,100 incl. both holos + L8-012 roll ¥760 ≈ $403, + DHL rares-only ~$80)
  - Handling $30 → **landed ≈ $745** (≈ $685 with one common design)
  - **$1,895** (40 rares + 5 commons × 20, recommended) = 2.54× · **$1,725** (40 rares + 100 of one common) = 2.53×. On the Hank cost book ($545) it's ~3.5×: that's the premium.
- Ops Bus: `quote.set_options` `27152cd3` (2 options, qty 140 each) → `quote.resend` `38307f9e` (msg `77c6f170`, policy allow, lint clean). Attached: CS-UNK-1 hero (clear holo + rainbow frame/wordmark) and The Awakening raised gloss. Told him honestly it came in above the first number (second foil, special-order roll, five designs) and asked one question: holders 35pt and 55pt?
- Cleanup: Mon reminder `trig_01G295niUBoP82aTj4cvBxeu` **deleted**; Ask `89513f08` closed with Austin's note; hold released (notes `0c2c8606`, `81c967a2`).
- **Vendor-pick Ask `4d880a31`:** Austin answered ~16:10 UTC: **Hank for both cards.** Ask closed, quote note `3bfde558`. Nothing ordered until Jeremy pays.
- If he pushes back: 10% then 15% off still clears ~2.2× on the split route. Don't go lower without Hank's number. *(10 Oct: superseded by Austin's ~$1,295 for the rainbow-only build, top.)*
- 9–10 Oct: Jeremy pushed back 16:28 + 16:53 UTC; autopilot answered 02:53 UTC 10 Oct (msg `606624e2`: yes it's the holo, asked his max budget, offered clear-only / rainbow-only rare).

## 9 Oct 13:10 UTC: spec changed again → route C2 (send moved up to 16:00 UTC, see above)
- **Jeremy's changes:** 8 Oct 16:40 (3 holo reference screenshots): likes L8-012 clear holo over the light art AND wants the **frame + wordmark in classic rainbow holo** (= L2-004 second stamp, now part of the build); he's enlarging type and wordmark. 9 Oct 01:42: **40 rares** (edition of 33 + signing spares) and **commons = 5 different designs × 20** (sold as 1 of 100, reprint batches on demand).
- Acks sent: autopilot 00:38 UTC (default of Ask 99b469a2, no price); Cowork 13:10 UTC (thread.post `6ba9c48d`, msg `fb289c17`): got 40 + 5×20, pricing five designs and one design both ways, quote Monday. Jeremy 13:11: thanks only.
- **Hank:** still silent on VQR-2026-0049 at 16:00 UTC Fri (5 asks since 5 Oct). Qty update sent 12:31 UTC by Ask 61ccedc7 default (Gmail `1a120a5ba6836468`).
- **The $995 draft is retired** (built for 110 + 43 with one foil). Fri 13:00 default send did NOT go out.
- **Route C2 (cost book, confidence LOW), superseded by the 16:00 pricing:** landed ≈ **$545** = commons 5×20 ganged $270 ($150 base + 4 × ~$30 per extra design on one digital sheet) + rares $165 ($115 base + ~$50 rainbow front/back passes) + roll $45 + DHL $35 + handling $30.
  - **Price $1,435** (commons $785 + rares $650 incl. roll billed $95 + ~$25 padding) or **$1,125** with one common design × 100 ($475). ≈2.6×, GP ≈ $890 / $660.
  - New vendors put the rare alone at ~$366–523 landed (vs our $210 incl. roll) → Hank's number may move the rare up.
- **Ask `89513f08` updated** (brief/recommendation/choices): default send Mon 12 Oct 13:00 UTC at $1,435 / $1,125 on the cost book, repriced on Hank if he answers first. Internal note thread.post `24d185bc`. (Closed 16:00 UTC.)
- Session reminder `trig_01G295niUBoP82aTj4cvBxeu` (Mon 12 Oct 12:30 UTC) — deleted 16:00 UTC.

## 8 Oct 16:05 UTC: route C send moved to Fri 9 Oct 13:00 UTC (Cowork)
- The Thu 16:00 default send did NOT go out. Reason: new-vendor prices landed at $638–891 landed vs our $375 cost-book estimate, and Hank (the basis of the cost book) hadn't priced VQR-2026-0049. At $638, $995 = 1.56×, under the 2.5× floor.
- Hank nudged in-thread 16:10 UTC (msg `1a11c40c65785a76`). Ask `89513f08` raised (since updated, see top). Internal note thread.post `1ea748ec`.
- Back rainbow real cost: Jinlicai +~$113; XieChen $0 extra (included in Card B CNY 2,100, 9 Oct 02:44); Hank unknown.

## 7 Oct 2026 (Cowork, Austin's ask after the 14:59 UTC Meet consult)
- **Consultation → quote:** consultation `0a563171` now has `quote_id` = QR-2026-1295 (no new quote; a new one would be a duplicate). QR-2026-1319 (stray Gemini-notes quote) stays closed. Notes + full transcript: Drive doc `1W9HHDrfw0rEGp0zt8CJ7-FDNOduR3i6T4cGpKVpR6EY` (`customer_conversations` `45d467a6`).
- **What the call actually says (transcript):** print 4-colour on white, lay a clear holographic foil "over top of it" so the whole image moves (Jeremy: "the whole image has the holo effect, with the frame"). The case-study chat's later note said "over the light parts". **Both priced the same at this quantity**; coverage is a free choice at proof. Also: UV printing on holo base to be checked with production; Jeremy asked about die reuse; type ≥5–6 pt; 3 weeks from payment + proof.
- **Plan = route C:** Card B rare = CMYK 4/4 on white 48pt board (fits loosely in his 55pt holder; open), soft-touch both sides, clear holographic foil (ref Chenhui L8-012, special-order roll) over the art window + frame + wordmark; option L2-004 rainbow holo on the back. Card A common = 32pt soft-touch, CMYK rich black, raised gloss UV 2 sides. Option D asked of vendors: UV inkjet on holo base with white underlay.
- **RFQ pack:** `Peppermint_RFQ_PP-H-2026-10_holo-trading-cards.pdf` (3 pp EN + ZH) + 3 JPGs on the quote (`messages/96dbcf97…/agent-1791393570532-…pdf` etc.).
- **Hank:** **VQR-2026-0049** (portal row `dae5327d`) in the VQR-0026 Gmail thread `1a10dce12881129b` (msg `1a11761f7bcf1c56`); follow-up `1a1176da50b0c244` asks rough number by **Fri 9 Oct 12:00 UTC** + coverage (a)/(b) + roll cost; nudge `1a11c40c65785a76` (8 Oct 16:10); qty update `1a120a5ba6836468` (9 Oct 12:31). VQR-2026-0026 cancelled.
- **Vendor network, 38 vendors** (17:20 UTC first send; 17:45 UTC follow-up to the first 28: **48 h deadline Fri 9 Oct 17:00 UTC**, coverage (a) whole art window ~55×73 mm / (b) highlights, special-roll cost):
  - China: EZRA Card `1a1176299b76f49e`, WJPC `1a117629809ec4cf`, SESE `1a1176299d1e2e0e`, XieChen `1a117629672e8e47`, Jinlicai `1a11762a619efd1f`, Leader `1a11762ad98ecb71`, 星威彩色 (UV) `1a11762ac11213f1`, Liyang `1a11762b1ad65ef7`, Xinyi `1a11762b99e41144`, Nuoerp `1a11762c0e290441`, China Best Printing `1a11762c45a8fda2`, 冠杰 `1a11762c7ce9dda6`, 天通 `1a11762cd1cf1059`.
  - VN/IN: Yawanhong `1a11762d8e2bb862`, The Print Factory VN `1a11762da70c0b59`, Ace Card Co `1a11762dd7f368f3`.
  - EU: Fabryka Kart `1a11762e2bc93d85`, Hrací Karty 1884 `1a11762f12dcfdb1`, Tipografia REAL `1a11762f6c7ec019`, iPRINT.lt `1a11762fc6173d12`, Openprint `1a11762fce0be3d0`, Studio No.3 `1a117630ffbe07fa`, Letter Cotton `1a117631264ec726`.
  - US: BCAA `1a11763224abbab3`, Card Orders `1a1176318ca56a31`, House of Cards `1a11763319c62319`, BCE `1a117633737d4973`, Graphic Specialties `1a117633d6279f5e`.
  - **Added 17:50 UTC on Austin's note (48 h deadline in the first email):** Mexico (ES + EN): Impressa `1a1176dfd85a4a04`, Impresos César `1a1176e008894a08`, Diprenta `1a1176dfcc5870b1`, MaxiPlus `1a1176e002b55778`, Artegraf `1a1176e0f13116d6`, Floresmeyer `1a1176e0ef2dd2fc`. Turkey: Printer Ofset `1a1176e12a9bdfb1`, Mirza Matbaa `1a1176e158eee6da`, Resim Ofset `1a1176e1f314655f`, Matbaa Ankara `1a1176e253c06d2b`.
  - Still left out: envelope/sleeve/thermography-only shops; Egypt/Pakistan; shops that declined or bounced (YBJ, Sheppard, Advanced P&F, Exkluzivní, Pracownia, Vianense, Imprimatur, Tianhe).
  - Any vendor not already used for this product family is an Ask before an order (new-vendor gate).
  - **Note:** the network was quoted on 110 + 43 with one foil; the 40 + 5×20 + rainbow change has only gone to Hank so far.
- **Jeremy:** thread.post `f028f353` (msg `a10ef331`, emailed): foil video folder (Drive `1Pb-ccyoebQOnoi2FGpgzIMNRNlLnV7C5`, public), route C described, "waiting on our pressman to confirm build + final price, expect close to the preliminary quote", **updated quote promised by Mon 12 Oct**, asked for his holo references (received 8 Oct 16:40).

## Route C requote (built 7 Oct ~17:55 UTC from our own data, before any vendor answer) — SUPERSEDED by C2 (top)
Landed (cost book, no stacking; $30 handling once):
| Line | Landed | Basis |
|---|---|---|
| Card A, 110 pcs: 32pt soft-touch, 4/4 rich black, raised UV 2 sides, rounded | $150 | PP-2026-0317 $160 (32pt silk 4/4 spot UV rounded @250), PP-2026-0411 $90 (18pt soft-touch raised UV @250), PP-2026-0294 $180; setup-dominated |
| Card B, 43 pcs: 48pt soft-touch, 4/4, rounded, one clear-foil pass (art-window die) | $115 | PP-2026-0248 $70 (32pt soft-touch CMYK + holo foil 2 sides @250), PP-2026-0538 ~$185/set (48pt soft-touch 4/4 + foil rounded, 2×500), RPP-2026-0270 $70 (48pt foil + deboss @250); +48pt, +bigger die |
| Special-order clear holo roll (Chenhui) | $45 | Austin's estimate $40–50 |
| Freight, one carton DHL to Miami | $35 | small-order freight $15–35 in the book; direct to Miami |
| Handling | $30 | rule 14 fixed |
| **Total landed** | **$375** | confidence LOW-MEDIUM (no 48pt + clear-holo flood precedent at <50 pcs) |

Price (solo-artist band 2.5–2.8×):
| | Preliminary A (holo board, recommended) | Preliminary B (rainbow foil on small elements) | **C (white board + clear holo over the art)** |
|---|---|---|---|
| 110 + 43 | $1,090 | $895 | $995 (A $475 + B $520) |
| 120 + 50 | $1,140 | $940 | $1,040 |
| Option: rainbow holo stamp on the back | — | — | +$85 |
- Card B = $147.50 share × 2.7 = ~$400 + roll at $95 (Austin's $75–100) + ~$25 padding for the low-confidence build = $520. Card A held at the preliminary level. Realized ≈ 2.65× on $375, GP ≈ $620.
- vs A: −$95 (no holo board, no white-ink underlay plate, no spot soft-touch pass; partly offset by the $95 roll). vs B: +$100 (foil over the whole art window, special-order roll, padding).
- Shown to Austin for grading 7 Oct; no answer as of 9 Oct 13:00 UTC.

## Replies (RFQ listener, scheduled; Hank excluded, Quote Autopilot owns him)
Fields: vendor · date · price (a) whole art window / (b) highlights · roll cost · ship to Miami · lead time · Miami by 10 Nov? · plan opinion · Option D · foil/paper brands · sample books · landed vs $375.

| Vendor | Date (UTC) | Answer | Landed vs $375 |
|---|---|---|---|
| **Card Orders** (Kenny Line, Kenny's Southwest Graphics & Thermography, Haltom City TX; kenny@cardorders.com) thread `1a1176318ca56a31`, msgs `1a117d911c06187b` + `1a1184709c6913a3` | 7 Oct 19:31 + 21:31 | **Card A firm: $131 (110 or 120) incl. 32pt, rich black + soft-touch both sides, raised spot UV, setup; +$8 rounded corners (1/8" bit ≈ R3) = $139.** Ship to Miami est. **$18** (ground). Turn **7 working days after approval** → Miami by 10 Nov: yes, easily. Board: **Tango**; soft-touch film: **Leading Edge**. **Card B: no bid on sourcing** (no clear holo foil; his holo is opaque) **but "should be able to stamp" a supplied clear holo roll** on 48–55pt (unpriced). | Partial. **Card A delivered $157** vs our Card A $150 + share of $35 freight → on estimate. Card B open. Possible split route: Card A here + Card B stamped here with a roll we source. |
| House of Cards (deedee, info@houseofcards.net) thread `1a11763319c62319` | 7 Oct 18:11 | "Sent to the wrong email" — not a printer. **Dead contact**; drop from the round and the nudge list. | n/a |
| BCE (Dave, dave@bceonline.com) thread `1a117633737d4973`, msg `1a1181c060d9f884` | 7 Oct 20:44 | **Declined**: "not a good fit for our workflow and equipment." Drop from the nudge list. | n/a |
| Graphic Specialties / Presto Page (Sadie Boxer, sboxer@prestopage.com) thread `1a117633d6279f5e`, msg `1a11cb943fee512d` | 8 Oct 18:14 | **Declined**: "not really geared for this type of order… would not be very economical for you." Drop from the nudge list. | n/a |
| China Best Printing (Victoria Gao auto-reply) thread `1a11762c45a8fda2`, msg `1a118dfdea5451bb` | 8 Oct 00:17 | Auto-ack: forwarded to **Miss Iris (iris@chinabestprinting.com)**. No price yet. If silent after Fri 9 Oct 17:00 UTC, nudge in-thread and cc Iris. | pending |
| **Shanghai XieChen** (Kevin, info@xiechen-printing.com) thread `1a117629672e8e47`, msg `1a1194489daf1ea2` | 8 Oct 02:07 | **Card A 110 = CNY 2,400 (~$338); Card B 43 = CNY 2,100 (~$296)**, incl. plates, die, foil block. Plan opinion: **rich black max C30 K100**. **Option D: no** (UV on holo base peels). Foil: **can buy Chenhui L8-012 / L2-004**. Board: domestic 足克 A-grade white board. **Sample books + foil swatch card free** (address = Austin's call). | Partial at the time; see updates below. |
| **EZRA Card** (Shenny, shenny@ezracard.com) thread `1a1176299b76f49e`, msg `1a1197e7b7d5b7fc` | 8 Oct 03:11 | No price yet. At these qtys they'd use **digital**; warns colour density / rich black may not match offset; **14 Oct proof → Miami 10 Nov "very tight"**. | pending |
| **Jinlicai** (葉華冠 Mr Ye, jlcprint2006@126.com) thread `1a11762a619efd1f`, msgs `1a11a42ee216532a` + `1a11a471da818f0e` | 8 Oct 06:45 + 06:50 | **Card A 110 = CNY 2,300 (~$324); Card B 43 = CNY 3,400 (~$479)** incl. L8-012. **UPS to Miami CNY 600 (~$85)**. **Miami by 10 Nov: "no problem".** Board: 350g white board duplex-mounted. **Option D: not suitable.** | Complete, well OVER (~$918). |
| **XieChen update** msg `1a11a80651e15237` | 8 Oct 07:52 | **120/50 = same total as 110/43.** L8-012 special roll **CNY 760 (~$107)/roll**. Air freight required. | — |
| **Jinlicai update** msg `1a11ac0abea557c0` | 8 Oct 09:03 | **CNY 3,400 = both foils. Clear holo only = CNY 2,600 (~$366)**, L8-012 included. **Back rainbow L2-004 = +CNY 800 (~$113).** 120/50 same price. **UPS 6–10 days.** Board: **Huaxia Sun (华夏太阳)**. | Route C (no back foil) ~$805 (+115%). |
| **XieChen update 2** msg `1a11ae52f37b0494` | 8 Oct 09:43 | **Freight USD 120.** **L8-012 roll extra** (CNY 760). **L2-004: no material charge.** **Foil coverage unlimited** (same price (a)/(b)). | All-XieChen ~$891 (+138%). |
| **XieChen update 3** msg `1a11e8c512e7d8a8` | 9 Oct 02:44 | **USD 120 = DHL, 3–4 days to Miami.** **Back rainbow included in Card B CNY 2,100.** All XieChen questions answered. | ~$891 incl. back rainbow. Split Card A Card Orders + Card B XieChen ≈ $710 incl. back foil. |

- Replies sent to vendors (specs only, no client, no prices of ours): Card Orders 7 Oct ~20:30 (`1a1180b0411bf2b8`); XieChen + EZRA 8 Oct ~04:33 (`1a119c2cb9a71379`, `1a119c2cab8de82a`); XieChen + Jinlicai 8 Oct ~08:33 (`1a11a9edd9a89244`, `1a11a9edc07db94c`) and ~12:33 (`1a11b7b2c796a44b`, `1a11b7b2c9b519a9`).
- Bounce re-checks 8 Oct (00:25, 04:25, 08:25, 12:26, 20:25) and 9 Oct 04:25 UTC: no new bounces.
- **Read (9 Oct 04:25 UTC):** Card A lands on estimate ($157 delivered via Card Orders). **Card B is the problem:** cheapest complete Card B Jinlicai $366 incl. L8-012 (+$85 UPS); XieChen $403 incl. roll and back rainbow (+$120 DHL). Best split front-only ≈ $638 landed; with back rainbow ≈ $710 (Card Orders + XieChen). Cheapest Card B lever still open: Card Orders stamping a supplied L8-012 roll.
- **Listener run log:** pushes + `agent_inbox_notes` rows `339dd912…` (8 Oct 04:25), `a4e0b5fa…` (08:25), `d1a4c130…` (12:26); 8 Oct 20:25 one decline; 9 Oct 04:25 XieChen update 3, no push. Nudge window opens after Fri 9 Oct 17:00 UTC.

## Next
1. **Jeremy's reply** to the $1,295 / $1,150 requote: pick → checkout; his updated print files → proof (rainbow frame/wordmark/back on the rare, art flat). Holder thickness question (35pt / 55pt) still unanswered. Further push below $1,150: work backwards from his $1,000 only after Hank's number; below the floor is an Ask.
2. **VENDOR = HANK for both cards (Austin, 9 Oct ~16:10 UTC).** Ask `4d880a31` closed; no split, no new vendors. When Jeremy pays, release to Hank on VQR-2026-0049 with the final option (5 commons or 1) and qtys; get his price before release (rainbow-only Card B now, no clear roll needed).
3. Network RFQ is stood down: listener `trig_01KikgzJ9xosXvR2wnnJsVCp` rewritten (9 Oct 16:17 UTC) to log late replies and send one thank-you only, no nudges; it stops itself 12 Oct 23:59 UTC.
4. (Retired) the post-deadline nudge round to non-responders is cancelled.
5. Open: die reuse answer, case-study consent, reprint pricing for single common designs later.
