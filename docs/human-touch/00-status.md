# Human Touch Ladder: status

Owner: Austin. Started 2026-10-07 (Cowork). Policy: `claude/policies/human-touch-ladder.md`. Override: `claude/agent-ops/override-2026-10-07-human-touch-ladder.md`.

## 15 Oct 2026: "First bite → human" + live-chat coverage (Cowork, Austin chat) · IN DISCUSSION, nothing sent
Austin's idea: after the preliminary quote + NB Pro render, the customer's first reply ("first bite") gets a human next touch, routed by deal size (Austin big/high-profile, Bailey mid, Francis small/simple). Then loop in Bailey + Francis for buy-in. Also: live chats going unanswered; everyone (incl. Tom/Aurora when logged in) should answer; check the chat bell.

Findings (DB, 15 Oct ~16:00 UTC):
- HTL-1 is live: `human_touch` table + cron 1379 `human-touch-sweep-30min` active. Open quotes: H3 Austin 8 (avg $2.6k), H2 Bailey 41 (avg $469), H2 Francis 6. **All 55 overdue; 33 due >7 days ago.** Queue includes dead May–Jul quotes (0333, 0351, 0532) = noise. Live H3s: 1184 Kismet, 0540 Kast, 1390 Mullens (F3 bot suspicion), 1272 Hanne.
- Quotes last 30 d: 262 quoted, 128 replied (~4 bites/day). After a bite, under $1k: human next touch → 42% paid (13/31), agent → 11% (8/72). $1k+: 50% either way (10 vs 10). Confounded (humans pick hot threads) → run as an A/B.
- Live chat last 14 d: 77 chats; 36 never got a human reply. Off-hours (outside 9–17 ET weekdays) 27/40 unanswered; business hours 9/37, only 13 answered within 5 min. AI cover (LC-6) sent **0** messages (36 chats sit in ai_state='ai'). Last 30 d staff chat messages: Austin 191, Francis 30 (last 7 Oct), Bailey 1.

Proposal given in chat (waiting on Austin's picks): bite = any customer reply after the first quote except pure thanks/paid; owner by band (Austin ≥ $1.5k or tier A / asks for him; Bailey $400–1,499 + design/wedding/confused; Francis < $400 + logistics); agent drafts, human sends in own name; 4 business-hour SLA then overflow; Closer stands down 48 h; queue shows only bites from last 14 d; 2-week A/B under $1k (even/odd quote no.), all $1k+ to humans; decide ~30 Oct. Live chat: rota by time zone, bell + push test, AI cover back on as a net after X min, Tom/Aurora as greeters who hand off.

Default if Austin silent by Fri 16 Oct 14:00 UTC: go with the picks above and draft the Bailey/Francis brief (not sent; Austin wants to loop them in together).

## Shipped (7 Oct)
- Policy + override written: Stakes / Risk / Temperature, H0 to H4, closer triggers, Alignment Check, 8 archetypes, budget, weekly calibration.
- `🧭 Human touch` internal notes on 11 live threads (1298, 1310, 1313, 1201, 1266, 1184, 1252, 1295, 1314, 1237, 1205).
- HTL-1 built and live (confirmed 15 Oct).

## Pending
- Austin's picks on the first-bite design (above) → then: tune HTL scoring (new bite trigger, value-band owners, 14-day staleness cut), Closer gate skips threads with an open human hold, Taskmaster puts "Yours" bites in each person's 6am list, publish BATSIGNAL-TEAM-1 so staff see their queue.
- Close or archive the dead May–Jul H3/H2 quotes so the queue is real.
- Live chat: why LC-6 cover mode isn't sending (owner: live chat lane).
- Calibration in the Monday pricing task (needs Austin's OK).

## Next step
Austin answers the 5 questions in the 15 Oct chat; then write the team brief + Lovable job.
