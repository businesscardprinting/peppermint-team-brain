# Team feedback loop · 00-status

Owner lane: User Feedback Team (internal side). Started 19 Nov 2026 (Austin chat).
Austin, 19 Nov: collect feedback from every team member daily, long term, so the interface, admin, UX, workflow, operations, strategy and structure keep improving. Build the systems (org + tech) that let each person do their job as effectively and efficiently as possible.

## Intake log
### 2026-11-19 · Aurora (designer → becoming project manager)
Works well: proofs, files and conversation together; team notes; quotes going well; desktop app good for comparing proofs.
Pain:
1. Spends more time working out job status than reviewing. Unclear who claimed it, which files are latest, what's left. Orders say "in production" while checks are still open.
2. One Review Desk item can't be graded (she isn't sure if it's a bug or her).
3. Reminder emails don't match the Review Desk checklist; she prefers the desk checklist.
Asks: owner + next step on every review; latest approved files stand out; checklists stay current (no repeat work); warnings say which need action; emails match the desk; faster order-to-order and proof loading; grading works.
Her headline: "what's ready, what's blocked, who acts next".

## Data check (live DB, 19 Nov ~15:40 UTC)
Aurora's prepress_reviews (non-test): 211 passed, 64 sent back (275 graded, she's productive). Still open on her name: 31 overdue, 24 escalated, 3 in review, plus 41 superseded rows that still carry her name with no decision.
- **Escalations have no answerer.** 24 open escalations, oldest PP-2026-1063 since 10 Nov. Policy says agents answer them every run; that isn't happening.
- **Superseded items:** `decideReview` refuses anything not open/escalated ("Already decided (superseded)"). If an item she opened gets replaced by a newer version mid-review (e.g. PP-1164, PP-1166 superseded 07:37–07:41 UTC today after her claim last night), grading fails. Likeliest cause of the "can't grade" item; confirm which order with her.
- Overdue does not mean blocked: proofs already went to customers (after-the-fact QC policy), but the desk doesn't make that obvious enough.
- No release errors in 14 days, so it isn't the pass-then-send failure.

## Proposed fixes (not sent; waiting on Austin)
1. REVIEW-DESK-CLARITY-1 (one Lovable job): status strip per item (owner, next step, who acts, blocked by what); "latest" badge + grey-out on older file versions; superseded items vanish from every list and an open-but-replaced item shows "Replaced by v2, open it" instead of a dead grade button; plain error text on any grade failure; warnings split into Action needed / FYI; reminder emails rendered from the same checklist source as the desk; prefetch next item for speed.
2. Escalation answering: Orders Autopilot/Taskmaster sweep (already in policy) actually runs; clear the 24-item backlog once by hand.
3. Order status truth: "in production" only when every review on the order is decided or explicitly waived.
4. Daily feedback ritual for all staff: one-line "what slowed you down today" on the Today board / Taskmaster email reply, logged here; weekly roll-up to Austin.

## Next step
Austin picks: send REVIEW-DESK-CLARITY-1 (default: send Fri 20 Nov if silent, build only), and confirm the daily feedback ritual. Ask Aurora which order wouldn't grade.
