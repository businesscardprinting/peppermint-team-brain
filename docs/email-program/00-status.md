# Email programme: status (19 Oct 2026, ~06:00 UTC) — LIVE

Owner: this lane (Austin's email audit + growth chat, 9 Oct). Plan (living Doc): https://claude.ai/code/artifact/0e50499d-9607-49bd-a1f7-921e8865bb5f
Weekly run: scheduled task "Email Desk: weekly email report and next campaigns" (`trig_01WgE2oq6H1S3rXzmFyu8eup`, Mon 07:47 Berlin). Weekly notes: `claude/email-program/playbook-log.md`.

## 19 Oct Email Desk run (latest)
- Health OK: 28 d 214 flow sends, 1 hard bounce, 0 complaints, 0 unsubs. No campaign has sent yet; F3-1 goes Tue 20 Oct (473). No email-attributed revenue yet.
- Bug: 19 vip_quiet F6-a sends failed 12–14 Oct (Resend 422 newline in subject), never retried. Sent EMAIL-VIPQ-RETRY-1 (`umsg_01m59bh12efqw8bvpbga6hd0w8`, build only): source fix + CR/LF guard + one re-send to the 19 through all gates. Read the reply next run.
- Submitted (FYI cards posted): C-1 "Letterhead and envelopes that match your cards" Tue 17 Nov, recency 181_365 non-VIP, 139 eligible (id 6a425541…); C-2 "Starting January with new cards?" Tue 8 Dec, all eligible non-VIP, 1,476 (id 822acec9…). No offers. Templates C-1, C-2.
- Pending: set up the one flow test (welcome step 1 subject A/B, click winner, read ≥300/side) next run.

## Shipped
- Audit (code, send logs, DNS, customers, market) — Drive folder 06: audit-code `1ajcoVqqQL3uQvwnXc4dm3ToyrOtGggMq`, audit-data `1S8iMbWLUTAp0wlwVUiuxoUnBBhhn-FFj`, DNS `1MkqkG_60sU782RTiWiZs9399aReBVRnf`, segments `1b1oRBuEu-u5c8E5izohmIFg1lltLhrP_` (+ SQL `1m7_GPWYQWyPacX0mHpkMbvICm0FESO1V`), research/calendar `1prZyBO3BDdbfY0z7_wLIlyERyBpHlsOT`.
- EMAIL-SAFE-1 / 1b, ENGINE-1 / 1b, ENGINE-2 / 2b, GOLIVE-1, LOGO-1 / 1b, CAMPAIGN-PROOF-1 / 1b: all built (details in Drive prompts 02 and the 10–12 Oct send logs). Kill switch, one suppression truth, one-click unsubscribe, frequency cap, /e/ and /o/ routes, flow engine, 33 templates, /admin/email report, one discount per checkout, owner test inboxes protected.
- Copy wave 1: 28 emails + 12 industry hooks (Drive 06, index `1iB6dIgEi7s-X_ZW3NOkoeTfoR32pBeOu`); hero images manifest `1YbNz75iCI2li2EZEJXsQ41xNNpDlJvPU`.

## Live state
- Marketing sends ON since 10 Oct 17:08 UTC. Flows on: welcome, studio, kit, post_purchase, reorder, vip_quiet (8/day), vip_house. winback + repermission start Mon 9 Nov 14:00 UTC.
- Campaigns scheduled (10:00 recipient local): F3-1 20 Oct; F1-a 21 Oct; F1-d1 + F1-d2 22 Oct; F2-0L 23 Oct; F3-2 27 Oct; F1-b 28 Oct; F3-3 29 Oct (F3-1 engagers); F3-4 5 Nov; C-1 17 Nov; F3-5 24 Nov; C-2 8 Dec. F1-c = repermission step 1 from 9 Nov. Never 3 Nov / 11 Nov / 26 Nov.
- Segment tokens: `recency:{0_90,91_180,181_365,1_2y,2y_plus,never}`, `tier:vip`; include tokens AND together.

## Open (Austin, optional)
- WELCOME10 shared code (442 users) → personal single-use codes? (pick: yes; nothing changes until he says). Mainline Printing (Megan Martin) trade? Housekeeper 3 yes/no.
- Website-side extras (Hold button, test controls, Gmail test inbox) ride with the next publish.
- Handoffs: orders lane (proof auto-approve at 8 days; send-reminders failures); reviews lane (F4-1 de-dupe).

## Decisions 10 Oct (Austin)
- Campaigns don't wait for him: schedule and go; Needs-you card is FYI only.
- One discount per checkout, never combined; sample credit no minimum, once per person.
- Customers may text him at (214) 702-8404 (texts, not calls).
- Test copies may go to austinterrill@gmail.com as well as info@.
- Plain-text founder-style emails are welcome.

## Key facts
- ~10,000 contactable; 84% of customers quiet 2y+; 67 of top-100 quiet 1y+ (~$670k lifetime); 1,015 kit-only buyers; 455 recent card buyers never bought stationery. Spring is the big season; December the weakest.
[line removed: personal]
- Offers allowed: `sample_credit_10`, `winback_15`, `vip_15`.

## Next step
Mon 26 Oct Email Desk run: first real campaign numbers (F3-1, F1-a, F1-d1/d2, F2-0L); read the EMAIL-VIPQ-RETRY-1 reply and confirm the 19 VIPs got F6-a; set up the welcome subject test.
