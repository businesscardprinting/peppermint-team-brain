# Voice Command Desk · 00-status

Owner: Cowork chat "Voice command desk" (Austin voice note, Fri 23 Oct 2026 ~20:40 UTC). Part of the Team Agent Desk / Bob lane (`claude/team-agent-desk/00-status.md`), not a parallel assistant. Bob stays the one interface; this adds voice input and a ledger.

## Austin's idea (his words, trimmed)
> "This voice-enabled management flow is incredibly powerful… we can also start logging and tracking the prompt, the voice-to-text instruction, command, or order… that initiated the agentic sequence… that then resulted in the customer finally choosing a quantity… and paying."
> "If something goes wrong: which part of the chain caused it. Was Austin's idea wrong? Was the information wrong? Was the quote number wrong?"
> "Train the team… to start speaking to their computer rather than typing… put guardrails in place, put daily budgets in place."

## The worked example (real data, 23 Oct, UTC)
QR-2026-1575 · Bryan Abbott @ Lipton Coins Fine Art & Antiques · 15 mm gold-foil embossed monogram labels.
| Time | What happened |
|---|---|
| 14:42 | Lands on /stickers/foil-stickers **from ChatGPT** (`utm_source=chatgpt.com`) |
| 14:52 | Quote request |
| 15:56 | Quote Autopilot sends the quote ($450–$895) |
| 16:24 | Bryan: "I want to be sure these are done with a matte finish, not glossy" |
| ~17:00 | Bryan calls Austin's Google Voice; Austin dictates the order to Cowork |
| 17:10 | Cowork: specs → matte gold 171M (`quote.set_options`) + personal note (`thread.post`) |
| 18:21 | Bryan pays **$495** (500), Amex → PP-2026-0903, in proofing |
Command → cash **71 min**. Landing → cash **3 h 39 min**.
Chain finding: Austin asked for "a personal note from me, Austin"; the message went out signed "Peppermint Estimators" (desk stamper, SIGN-AS-TEAM-1). The ledger exists to catch exactly this kind of gap. Open question for Austin below.

## Baseline (staff_ai_runs, all time to 23 Oct)
| Person | Requests | Avg length | Spend |
|---|---|---|---|
| Francis | 95 | 143 chars | $3.66 |
| Tom | 27 | 66 chars | $2.05 |
| Austin (Bob) | 14 | 102 chars | $0.71 |
| Bailey | 7 | 146 chars | $0.33 |
| Aurora | 1 | 214 chars | $0.05 |
Staff type one-liners (~20 words). Austin's spoken orders run 100–300 words. The gap in context is the gap in results; voice closes it.

## Design (4 phases)
1. **VOICE-LEDGER-1, the Command Log** (Lovable, $0 run cost). `command_ledger` table (verbatim order, who, channel, typed/spoken, record, goal, review), `command_id` links on `agent_commands`, `staff_ai_runs`, `staff_closing_moves`; every Bob request auto-logged + backfilled; `command_open` RPC for Cowork; outcome view (steps, failures, AI cost, customer reply, paid within 14 days, minutes to cash, closed-after vs assisted, later trouble); founder-only `/admin/commands` with a review box "where did it go wrong: instruction / data / agent / vendor / customer". Prompt: `lovable-prompt-VOICE-LEDGER-1.md`.
2. **Cowork logs Austin's orders** (rule, $0). Once VOICE-LEDGER-1 is live: every Cowork chat that acts on a customer record from Austin's instruction calls `command_open` with his message verbatim, then puts `command_id` in every Ops Bus payload. Draft rule: `override-draft-cowork-logs-commands.md` (goes into `claude/agent-ops/` when the table exists).
3. **VOICE-2, Bob listens** (Lovable, after BOB-1b on Mon 26 Oct). Mic button in Bob (browser speech, free; hidden where unsupported); hold-to-talk on the Desk phone app; dictation detected (a single large text insert = Wispr / iOS dictation) and stored as `input_mode`; Bob reads back what it resolved before acting ("1575 → QR-2026-1575, Bryan @ Lipton Coins, labels. Right one?") when the number and the name don't match; goal tagged inside the same model call (no extra call).
4. **VOICE-3, coaching** (needs Austin's cost OK). Monday line per person from SQL ($0): orders given, % spoken, closed-after $, median command → cash, failed steps. Optional AI coach: Sonnet reads each person's week of orders + outcomes and writes 3 private tips. About $0.06 per person per week (≈15k tokens in, 600 out), ~$1.20/month for 5 people. Tips that should become rules go to Austin first (his rule: staff feedback is approved before it becomes a rule).

## Guardrails (already in place, kept)
Bob's budgets ($300/mo team cap, Bailey $10/day, others $5/day, Austin unlimited); customer and vendor output stays drafts-only for staff; Go cards for money; firewall check on every composer insert; one-voice thread holds; Closing Moves authority ladder. New: the order text is stored verbatim, visible to Austin (all) and to each person (their own). Tell the team their Bob requests are logged, before VOICE-3.

## Wispr Flow for the team (money gate: Austin)
Wispr already types into any text box, so Bob works with it today: no integration needed. Prices (wisprflow.ai, 23 Oct): Free = 2,000 words/week on desktop; Pro = $15/user/month ($12 on annual) with shared dictionary, central billing and team usage stats. My pick: Bailey and Francis start on Free now; move anyone who hits the cap to Pro (that's the proof it stuck). Pro's shared dictionary (171M, Curated CMYK, Peppermint, customer names) is worth it once 2+ people use it daily: 4 seats ≈ $48–60/month.

## Status
- 23 Oct ~21:00 UTC: plan + VOICE-LEDGER-1 prompt written. Outside the code window, so it is queued for **Sat 24 Oct 06:05 UTC** (one wake of this chat), with a check at 08:45 UTC that reads the result, seeds the Bryan row (`is_reconstructed = true`) and fills this doc. Wake-ups: `trig_012eeJFZjHX9xUnRvYneuqr6` (send), `trig_01JJYKEZ72DB5Mk7xExWvN3u` (check); about $1–3 each, one-shot. To stop the send, add a line **HOLD: VOICE-LEDGER-1** here or tell this chat.
- Nothing published, no scheduled task beyond the two wakes, no customer messages.

## Waiting on Austin
1. **Personal notes:** when you say "send it as me", should the message be signed "-Austin" instead of the desk name? My pick: yes, only when you personally gave the order (logged in the ledger). Default if silent: desk name stays.
2. **Wispr Flow seats** for the team (above). Default: Free tier only.
3. **VOICE-3 AI coach** (~$1.20/month). Default: SQL stats only.
4. **Publish** VOICE-LEDGER-1 once built (rides with the rest of the queue).

## Next step
Sat 06:05 UTC send VOICE-LEDGER-1 → 08:45 read the result + seed QR-1575 → Mon after BOB-1b: VOICE-2 prompt → Cowork logging rule live once the table is published.
