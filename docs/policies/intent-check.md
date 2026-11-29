# Intent check: what they asked for vs what they bought

Canonical policy. Austin, 13 Oct 2026, on PP-2026-0813 (Lola @ Studio Twenty Three). Applies to every quote and order agent (Estimating / Quote Autopilot, Orders Autopilot / Prepress Desk, Reply Responder, live chat, Studio) and to humans.

> "We need to be paying attention to orders like this where a customer is trying to get something fancy for a cheaper price, or they believe something is included in their order that's not."

## The rule
1. **Read intent before spec.** On every new quote and every paid order (cart and Buy Now above all, they never had a consultation), compare what the customer *describes* with what is *quoted or paid*. Sources: their message, form notes, the Studio/Visualizer concept they made, their files (an emboss mask is a tell), and "I envision / I'd love / tone-on-tone / no show-through" language.
2. **Mismatch = first thing they hear.** If they describe a finish, stock, colour or effect the build doesn't include (emboss/deboss, foil, letterpress, cotton or cream stock, edge paint, raised UV, a flat back), write `⚠ SPEC MISMATCH:` in the internal note and say plainly in the first reply what their build does **not** include. Then offer the build that delivers their intent, with its price and with what they've paid counted toward it.
3. **Never proof or produce against their intent.** Hold proof v1 until they pick a build (a proof on the wrong stock is wasted). Never quietly add a finish they didn't pay for, and never let a fixed-price product imply a finish it doesn't carry.
4. **Warn on substrate/finish clashes, even when technically possible.** Emboss/deboss on silk matte or soft-touch laminate: possible, but the laminate is hard and dense, not malleable, so the impression is shallow and poorly defined. Always recommend uncoated, **cotton first** (32pt duplex, front sheet embossed before mounting, when the back must stay flat). Other clashes are in `production-rules` (memory) and `claude/rulebook/production-rulebook-v2.md`.
5. **Tone:** warm, clear, no blame. They usually didn't know. "Here's what you have, here's what gets you the look you described, here's the difference."
6. **One voice.** The thread owner says it once. Others (including Cowork chats) check the thread first; if it's already been said, don't repeat it.

## Worked example: PP-2026-0813
- 02:2x UTC: Lola made a Studio V1 concept "Quiet Authority" (blind deboss on pastel stock, QR-2026-1400), then checked out the plain **Custom Thick Business Cards, 32pt silk laminate, 250, $185**. The cart carried no concept (`visualizerSessionId` null) and no finish. Root cause: concept → cart drops the finish, and nothing warned her.
- 02:40: her order note asked for cream thick stock, blind emboss, tone-on-tone, no show-through.
- 03:01: Orders Autopilot (run 220) flagged SPEC MISMATCH, told her laminate is bright white and too hard for the emboss, recommended cream cotton duplex, held the proof. Handoff to Quote Autopilot.
- 03:40: QR-2026-1401 sent with 2 renders from her files: 100 $425 / **250 $465** / 500 $595 / 1,000 $875, $185 credited. VQR-2026-0098 to the vendor.
- 06:36: Austin sent two manual notes saying the same thing.
- Lesson: the agents caught it; the gaps were **before payment** (checkout let it through) and **visibility** (Austin didn't see the catch, so the customer heard it three times).

## Where it's encoded
- `curation_knowledge` 394957bb (intent check), dca9ca36 (laminate + emboss), `austin_stated`, active.
- `feedback_events` 6f54c578 (rule_candidate).
- Build: INTENT-CHECK-1 (queued, see Status).

## Status (13 Oct 2026)
- Shipped: this policy, the two curation rows, the feedback row, board inbox note.
- Pending: **INTENT-CHECK-1** Lovable build (checkout guard, concept-carries-finish, order-intake mismatch flag + admin banner). Queued, not sent: Austin's 12 Oct freeze (health p95 measured 0.35–3.9 s at ~06:40 UTC, gate not met). Prompt text in `claude/command-center/inbox/2026-10-13-intent-check-pp0813.md`.
- Next: first chat that sees p95 < 300 ms and Lovable idle sends INTENT-CHECK-1 and logs it. Lola's reply on PP-2026-0813 stays with Orders Autopilot (switch + credit Ask).
