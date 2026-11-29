# Production Plan initiative: status

Owner: Cowork (Austin chat). Canon: `claude/policies/production-plan.md`. Started 15 Oct 2026 from the Francis / Hank WhatsApp thread.

## Shipped (15 Oct 2026)
- Policy `claude/policies/production-plan.md` (plan per job, no open questions, route by process, simplify with confidence, proof restates the plan, vendor packet = plan + proof + render + plates, vendor read-back before any window, negotiate for the customer, humans use the same plan).
- `curation_knowledge` (austin_stated, active): `8272135a` (plan required + complete), `5ae227f5` (vendor packet + read-back), `2780a69f` (simplify; vendor advice vs rule). `feedback_events` `56f91356` (0766 routing, rule_candidate).
- `agent_inbox_notes`: orders-autopilot `f589256c` (0766 re-route pick), `3b452df6` (0654 vendor-language spec), `7d6ea35e` (new canon + re-send full packets to every unacknowledged specialty assignment); quote-autopilot `dc3d55d4`; taskmaster `6b26f0e6` (Francis guidance).
- Lovable: PLAN-1 `umsg_01m4ztbb8cf6s81sc3pt8z42wx`, PLAN-2 `umsg_01m4ztbqcbfesvvyx7z3jj9dng` (BUILD only, queued; full prompt text is in those Lovable messages, project space was full). Logged in the 15 Oct send log.
- Inbox note for the board run: `claude/command-center/inbox/2026-10-15-production-plan.md` (standing-overrides block, side ideas, board post).

## Live orders
- **PP-2026-0766 Andy @ WaveCore** (500 cards, $195): approved build (CMYK over silver cold foil + spot UV, 16pt) has no producer. **Austin is handling it with Francis directly (15 Oct ~13:30 UTC).** Agents' 18:00 default cancelled (inbox `c0f79642`; `f589256c` marked superseded). Orders Autopilot writes the plan once the route is posted on the order.
- **PP-2026-0654 Aretha** (250 foil seals): vendor-language spec handed to Orders Autopilot (gold metallic label stock, permanent adhesive, kiss-cut sheets, blind emboss, no ink). Hank re-sent by Francis 15 Oct. Ship date due Fri 16 Oct 16:00 UTC.
- **PP-2026-0676 Don** (Lit Band): Orders Autopilot run 254 answered Aurora's package questions; Back HOLO v02 fixed; Hank confirmation pending. Not touched here.

## 15 Oct ~13:30 UTC (Austin: "push all the rest through to Lovable ASAP")
- Lovable declined PLAN-1 at 12:59 UTC (outside its 06:00–12:00 UTC database-change window). Sent Austin's exception `umsg_01m4zv275bfjss9jcscf2vdv6e`: PLAN-1 then PLAN-2 now, additive migrations, backfill in batches of 25 with an 8 s timeout, stop if health p95 > 1 s.
- Sent PLAN-3 `umsg_01m4zv2wfcf44sw000eaye7179` (outcome tracking + Plan quality report + draft rules from repeated patterns, catalogue freshness check, seals product rename + typo fix, vendor ack from email, plan quality in agent context). No AI calls.
- Fired manually: Peppermint Brain sync (`trig_01SgT11KaGcSN6g1NBnexH4u`, session `cse_01VKgwGG4XSY64RraxTATy5S`, with today's rewritten docs listed) and the housekeeper (`trig_01Eth82DmnETBWUZwa6JzkaL`, session `cse_01RVDAEuSGQqyiPX25NyboxG`, red-band archive because project writes are being refused).

## Pending
- PLAN-1 / PLAN-2 results (read the report, then Austin publishes). Then: backfill report → Orders Autopilot completes plans on every paid unshipped order.
- WhatsApp export from Austin (Export chat → Include media) to review the whole Hank/Francis history, not just today's screen.
- Board run folds the standing-overrides block.

## Next step
Read PLAN-1's report when it lands; check the backfill counts and send the blocked list to Orders Autopilot.
