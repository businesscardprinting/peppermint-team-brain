# QR-2026-1266 / PP-2026-0781 · Andre @ Curtiss Construction · status (updated 2026-10-17 ~21:30 UTC, Cowork Austin chat)

## 🆕 17 Oct ~21:25 UTC: explorations PDF SENT to Andre (Austin's go, after his call today)
- Order msg `aab08682` (platform email `01a14bc2`) via Ops Bus cmd `758dbb00`; first try `599e05c9` blocked by the firewall gate ("Hank"), resent with "our master pressman" (actor cowork:curtiss-explorations), 11-page PDF `Curtiss_CC_gold-leaf_explorations_PP-2026-0781.pdf` (storage messages/order-b176913a…/agent-1792272382472-…pdf). Pages: mockup analysis, his cracks traced (pick: one 179M + his leaf texture pressed in + cracks as ~0.10 mm hairlines that may close on purpose), fail sim, sculpted leaf, two golds (lighter + darker, 2nd pass), other explorations, B/W plates, next steps.
- Promised: Austin goes over it with Hank (told to Andre as "our master pressman"; the platform gate blocks the name) on Monday, then touches base. Nothing prints until approval. No price discussed (two-gold = 2nd pass, cost TBD Monday).
- Andre's 16 Oct text: prefers texture PRESSED in, worried cut pieces fall out. The PDF says the cracks are gaps in the gold, not cuts in the paper.
- Handoff note + inbox note to orders-autopilot: hold texture/v7 nudges until Austin's Monday touch base.

## 17 Oct pm: round 2b, his own veins (Austin's idea)
- His mockup CC -> Recraft crisp upscale (4096) -> cracks extracted -> Recraft vectorize (A main cracks, B + skin) -> fitted per letter onto our CC (IoU 0.89) -> inverted plate (lines cut out of 179M).
- As traced, lines are median ~0.07 mm. Built >= 0.10 mm (Austin OK to go to 0.10 and let foil fail/bridge; below 0.15 house floor on purpose). Pick: A >= 0.10 + his mockup texture as the sculpted die. Files: brain repo round2b/. Review page section #his-veins.

## 17 Oct: round 2 CC fills (Austin chat, after his long call with Andre). Nothing sent to Andre.
- Why: Andre still wants his mockup's leaf, not "black cracks on flat gold" (P1–P5). Analysis: his CC is a crinkled relief skin + bronze/bright patches; its veins are darker gold, almost no black.
- Built 7 options on the CC trace (40 px/mm, house rules enforced): **1 Sculpted leaf (H2b, pick)** = AI leaf skin as a sculpted foil-die height map + connected crease knockouts, 11.7% black, 179M, one strike; 1b more cut (H2, 16.8%); **2 Two-gold leaf (N8, upgrade)** = smooth bright-gold squares (27% of gold) trapped 0.3 mm over 179M, drift-safe; 3 AI leaf flat (N5); 4 Crinkled leaf (N3, ink-friendly); 5 Distressed gilding (N7, ink); 6 Strand board (N4).
- Independent QA agent (v1 + v2): 1, 1b, 2 PASS after fixes (0.5 mm crease-free band at the cut, connected creases, N8 hairline necks widened, pinholes filled, 0 mm² new black at 0.25 mm foil drift). 3–6 carry look/edge flags.
- Review page: https://claude.ai/artifact/VgchC9DshPkpH6ked7Lgm6 · Files + scripts: brain repo docs/proofs/qr-2026-1266-curtiss/round2/.
- Photo sims: only NB Pro macros pass the likeness check (2 of 9); full-card 3/4 views get the pattern redrawn every time.
- Pending (Austin): pick 1–2 + foil/ink to show Andre; OK to ask production (sculpted + knockout in one die? relief survives lamination? gold-on-gold 0.3 mm trap? which bright gold). **Die strike-off before promising option 1.** Then v8 proof on the chosen plate, vector on MIDDLE_3 set B, Tom file check, Austin release gate.
- Open rule conflict: production-rules say both "two foils cannot overlap or stack" and "hot foils can overlap, ~0.3 mm trap". Needs Hank's answer → standing-overrides.

## 16 Oct: knockout patterns SENT to Andre (Austin's go)
- Order msg `0bb9ca8a` (platform email `01a143a9`) at 07:43 UTC + GV heads-up text (Gmail `1a143aaa7e0526a5`, thread `1a138ef8edf3127d`). Thread hold placed and released; handoff note + inbox note `9182baf9` to orders-autopilot.
- Sent: the 2D sheet (P1–P5, true scale) + 10 NB Pro photo sims from Higgsfield 15 Oct 14:16–14:26 UTC. **Austin excluded** `83ad7ec1` (CC broken into blobs) and `30e04dc0` as AI-error renders; empty plinth plates and other-job renders not sent.
- Two builds offered: **179M antique gold foil** knockout, or **metallic gold ink** with the same cut pattern (muted, distressed, barely metallic; reminded him of the black-paper gold-ink photo Austin texted).
- **Austin verdict 16 Oct:** metallic gold ink on the black uncoated ply IS a valid option when the customer wants a very muted, distressed look (supersedes the 15 Oct "metallic ink ruled out" note; the dullness is the point). If ink: open cracks toward 0.25 mm so ink doesn't fill them.
- Pick given as Austin: **#2 Loose leaf in 179M foil** (his last text asked for bigger irregular patches with smooth gold between); #1 Craquelure if he wants more crackle. Promised: price unchanged either way, name smooth + debossed, v7 otherwise unchanged, real-gold photos before anything prints.
- Review page (renders, 2D, plates): https://claude.ai/artifact/YRXUefdXYoFTsj8bk2fw79

## 15 Oct: knocked-out foil exploration (Austin's idea)
- Cut the crackle OUT of the gold foil on the middle ply so black paper shows as the cracks. 5 plates on MIDDLE_3 v05B set B (pairs with FRONT_6-CUT v04B): P1 Craquelure, P2 Loose leaf, P3 Gilder's seams, P4 Worn press, P5 Timber. Knockouts >= 0.16 mm (median ~0.20), foil >= 0.15 mm, islands < 0.08 mm2 removed.
- Renders = our exact face warped onto an NB Pro scene + NB Pro material-only pass (raw NB Pro redrew the CC and invented cracks: don't use that path for this customer).

## 🔒 SPEC LOCK (read first)
- **The paid build is an engraved texture die pressed into the gold** (quote 3 Oct 18:31 + 4 Oct 02:38 UTC). **Never tell Andre the foil is smooth.** Texture in the **CC only**; **Curtiss Construction is smooth** (12 Oct GV text). The knockout build (16 Oct offer) replaces this lock only once Andre picks it.
- Customer-confirmed 11 Oct: "leaf engraved die. Just like my mockup." = QR-2026-1266 image0. 12 Oct: "the exact texture and color of my mockup". 14 Oct: muted antique gold, larger irregular patches, smooth areas between; wants real foil photos/video before the full run.

## Now
- 14 Oct 06:34 UTC: proof v7 posted (proof a6300e9d, review 7c122621, msg 1f8546e6). Andre texted 13:52 UTC wanting a call; booking link sent 16:1x UTC (info@). Ask e124076f (foil photos + video) still on Austin.
- **PAID $3,221.25** (7 Oct). 5,000 × 48pt black uncoated triplex. Status `awaiting_approval`.
- **Locked by Andre:** strip **B / ORIGINAL**; back **ivory P92**; Curtiss Construction smooth.

## Gates
- **Austin gate (8 Oct):** no vendor assignment, production message or package publish until "🙋 Austin OK to release". Tom's file check first.
- Release names strip set B, back ivory P92, the final gold, FRONT_3 v05 smooth and the chosen MIDDLE plate. **Never mix sets.**
- Gold: confirm the final gold is a stock roll; else absorb the custom roll (price doesn't change for Andre).

## Rules / lessons from this job
- Read `customer_conversations` and the GV SMS ticket (ST-261005-167) before any proof; GV texts don't land in `order_messages`.
- Before saying what a finish can or can't do, read the paid quote and plate names.
- "Exact pattern" means register his art, not a lookalike. NB Pro free renders redraw geometry: composite our exact face first, and drop any render where the CC drifts.
- NB Pro keeps our exact marks only in macro framing (CC ~1200 px wide); full-card 3/4 views were redrawn 4 of 4 times (17 Oct).
- Order messages to Andre now email him from the platform (16 Oct: email id returned), so don't also send a duplicate Gmail; a short GV text pointing to it is enough.
- Full history: thread + earlier versions of this doc in the brain archive.
