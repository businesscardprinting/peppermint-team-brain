# User Feedback Team: status

Owner: Feedback Lead (Claude). Charter: `charter.md`. Chips: `chip-library.md`.

## 2026-10-07 ~17:10 UTC: follow-ups ask why + max budget → BUDGET-ASK-1 sent
- **Austin (Cowork):** nudges should stop being reminders and let the customer say why they haven't moved (too high, specs/materials/print method, confusing, not what they intended, timing, budget) and give a **max budget**, so agents back-engineer specs to it, for any product.
- **Why the old way failed:** `feedback_events` still has **0 customer taps** (75 prepress, 12 render grading, a few staff rows). Customers read the email and never return to the quote page, so the ask has to live in the follow-up email.
- **Shipped (rules, live now):** `claude/agent-ops/override-2026-10-07-nudges-ask-why-and-max-budget.md`; `claude/quote-autopilot/followup-ladder-v3.md` v3.1 (ask in words until the build is live; "Built for your $X" back-engineering; wider objection codes + `budget=`); `curation_knowledge` e0979c2f; `feedback_events` b2ae9285; inbox note to quote-autopilot.
- **Sent:** BUDGET-ASK-1 `umsg_01m4bmvqx1fpfs5a7f5p1mqd2y` (queued behind ORDER-LOAD-1, build only). Prompt `lovable-prompt-BUDGET-ASK-1.md`; send log `claude/command-center/lovable-send-log-2026-10-07-budget-ask.md`. Adds `customer_max_budget_cents` (+ intake backfill), 9 `fu_*` chips, `submit_quote_take`, a one-tap "What's in the way?" row in follow-up emails (`thread.post` `feedback_ask:true`; native engine #2–#4), the signed `/q/take` page (scanner-safe: Send saves), a budget field on the quote page's "Over my budget" chip, and an admin budget pill.
- **Next:** read the Part 0 report + tests a–h; Austin publishes; then the Quote Autopilot sets `feedback_ask: true` on #2–#4 and close acks. QUOTE-COACH-1 (still unbuilt) should reuse the budget field if it's ever sent.

## 2026-10-05 ~17:35 UTC: Review Desk unusable on real items → PRR-2 sent
- **Austin (Cowork, screenshot of PP-2026-0756 Mac / Bear Six and PP-2026-0744 Alyssa):** desk said "No source file attached", "No master SVG", no text, no Pressman report, customer shown as "Mac". He also found it confusing: it reads like a gate, but the proof is already with the customer. Wants a timeline and the vendor fix window (Hank ~10-day queue, press is ~1 day at the end) built in. Anyone on the team may grade (Tom, Aurora, Bailey, Francis, Austin).
- **Root cause (SQL):** Orders Autopilot's `proof.upload` passes only proof + preview. Source art sits in `order_source_files`; master SVGs and finish plates were only posted as order-thread attachments; `pressman_report` `{}`, `text_check` null, `quote_id` null. `production_files` empty.
- **Fixed now (data):** backfilled the two waiting rows (0756 v2: 8 source + 3 masters; 0744 v3: 1 source PDF + 4 masters) + `quote_id`. The live desk now shows art and a master, one file per pane.
- **PRR-2 sent** (`umsg_01m46hqydmfe79dpk6we3tj8wn`, prompt `lovable-prompt-PRR-2-review-desk-context.md`): server-side hydration, status strip, timeline, fix window, side pickers, Open/Download, readable spec, Bailey access. Log: `claude/command-center/lovable-send-log-2026-10-05-review-desk.md`.
- **Rule written:** `claude/policies/review-desk-after-the-fact-qc.md` (Orders Autopilot must pass source, masters, plates, Pressman checks and text_check on every review).
- The older "PRR-2 ideas" in IDEAS-INBOX (grade the graders, earned autonomy) are renamed **PRR-3**.

## 2026-10-03 (Sat), evening Berlin: kickoff
- Austin's brief (Cowork): thumbs + reason chips at every customer touchpoint (quotes, Studio, proofs, emails, portal, orders) so customers steer the agents in the moment and train them over time; "put together a team and swarm of agents called the quality control team". **Renamed the same evening (Austin): User Feedback Team.** "Quality Control" is kept for a separate vendor/production accountability team (`claude/kickoff/quality-control-team-kickoff.md`).
- **Decided (Claude):** one system for customer feedback and staff grades. This team absorbs `claude/kickoff/agent-feedback-scorecard-kickoff.md` sections 1 and 3 (capture, authority, Monday loop); its Dispatcher section stays separate.
- **Written:** charter, chip library v1 (9 touchpoint groups), UF-1 Lovable prompt.
- **UF-1:** see the send log `claude/command-center/lovable-send-log-2026-10-03-user-feedback.md`.

## 18:20 UTC update
- UF-1 done but unfinished (typecheck errors in admin Quote/Order detail). DB layer verified by SQL. Details in the send log.
- UF-1c (finish + fixes) and UF-2 (more moments + elegance rules) are **queued** in Lovable (positions 5 and 6, behind A11Y-1 and other chats' jobs). Review both when done.

## 20:24 UTC update
- UF-1c done: build clean, follow-ups excluded, one quote bar, order threads wired, RPC aligned. Live staff/customer checks still open (no staff session in Lovable's test); do after publish.
- UF-2 running since 19:25 UTC.

## 21:25 UTC update
- UF-2 done, build clean. Chips now on: quote page, quote renders, our portal replies (quote + order), proof change requests + after approval, delivery check-in (+ review page), cart drawer, product pages, admin agent work. Studio still held (UF-1b).
- Open: end-to-end checks with a staff session after Austin publishes.

## 2026-10-04 21:45 UTC update
- **Live:** publish #5 (~21:20 UTC) includes the feedback layer; the production bundle carries "Something holding you back" (CartDrawer) and the `feedback_reasons` catalog. **0 taps so far** (no `feedback_events` rows). Staff grading still not tried end to end.
- **New direction (Austin):** the prepress designers' main job = grading the AI's proofs and print-ready SVG vectors. **PRR-1 Prepress Review Desk** sent 21:47 UTC (`umsg_01m44e3mjcfre803226879gc8c`), prompt `lovable-prompt-PRR-1-prepress-review-desk.md`. Defaults: blocking review for any finish, orders > $500, tier-A first orders and every vendor package; flat CMYK goes out after the Pressman pass and is graded within 24 h; 4 h SLA → Needs-you card, never auto-release.
- After PRR-1 ships: update `claude/orders-autopilot/prepress-desk-charter.md` + standing overrides so the Orders Autopilot uploads with `review` on and reads send-backs from its inbox; replace the email-SVG review loop (designer listener) with the desk; tell Aurora and Tom (Austin's call on wording).
- PRR-3 ideas (grade the graders, earned autonomy per finish) in IDEAS-INBOX.

## 2026-10-04 21:57 UTC update
- **Austin changed the gate:** send straight away, designer grades within 24 h, reminder if missed. PRR-1b queued behind PRR-1.
- **Notifications:** NOTIF-1 queued (one attention system + fixes a leak of admin notifications to ex-staff/vendor accounts). Data: ~12k notifications in 30 d, ~2% read, no notification email ever sent.

## 2026-10-04 23:05 UTC update
- PRR-1 + PRR-1b built on preview (send straight away, grade within 24 h, reminders at 20/24/48 h). Verified by SQL. Not live until Austin publishes; the reminder cron already runs on the backend (harmless until review rows exist).
- Drafts ready, not applied: standing override + Prepress Desk charter section + designer note (`draft-review-desk-rollout.md`).
- NOTIF-1 running/queued next.

## 2026-10-05 00:25 UTC update
- NOTIF-1 built (preview): leak closed (verified by SQL), bell = "Needs me", batched overdue emails, 07:30 local morning email, one 15-min sweep. After publish Francis and Bailey get a first overdue summary (~69 / ~55 items): real backlog, mostly waiting customers.
- All three (PRR-1, PRR-1b, NOTIF-1) wait for Austin's publish. Then: apply the Review Desk rollout drafts, set designers' time zones, watch the first morning emails.

## Next
1. **BUDGET-ASK-1:** check the report when it runs; Austin publishes; autopilot turns on `feedback_ask`.
2. **PRR-2:** when it reports, check the diff and open 0756 / 0744 on the preview as staff; then Austin publishes. Until then, any new waiting review row needs the same SQL backfill (source from `order_source_files`, masters from the order thread).
3. Orders Autopilot: confirm its next `proof.upload` passes source, masters, plates, Pressman checks and text_check (policy `review-desk-after-the-fact-qc.md` rule 5).
4. UF-1b Studio chips: send once the Studio lane is quiet (check the board and the taste loop first).
5. After first real taps: create the two scheduled runs (daily Feedback Lead digest, Monday Rule Smith + Mystery Shopper).
6. Privacy policy line about stored feedback (charter section 8): Austin / advisor.
7. UF-3 (checkout, inspiration, estimator, pages).

## Open questions for Austin (none blocking)
- Should staff see customer comments by name in Signals, or only the Feedback Lead and Austin? Default: all staff with admin access (they already see the threads).
- Reward for feedback (e.g. a small credit for detailed Studio feedback before purchase)? Default: no reward; keep it two taps and fast.

## 2026-10-05 17:40 UTC update: PRR-2 sent (Review Desk fixes)
- First real use (Tom, PP-2026-0740) found four problems: Escalate notified nobody; source and master panes empty; zoom confusing; grading too slow.
- **PRR-2** sent ~17:40 UTC (`umsg_01m46j9mwmee89pc5w3p91ndj9`, prompt `lovable-prompt-PRR-2-review-desk-fixes.md`): escalation routing, pane fallbacks and pdf.js, review_flags + raster-in-plate preflight, pinch zoom/loupe/1:1, keyboard verdicts, mobile layout, print-files strip and badge. Build only.
- New policy: `claude/policies/review-desk-and-print-files.md`. New chip `prr_raster_in_plate`.

## 2026-10-06 00:45 UTC update: PRR-2 built
- PRR-2 done (commit `a06e1ce`, 22.1 cr), preview only, waiting on Austin's publish. Verification SQL: `claude/command-center/lovable-send-log-2026-10-05-review-desk.md`.
- Gaps (non-blocking): no staff screenshots, linked panes align by relative position, chip order learns per device.
- Next: Austin publishes, then a staff walk-through of review de8b05eb and one real test escalation.
