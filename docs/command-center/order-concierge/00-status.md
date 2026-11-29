# Order Concierge: status

**Updated 2026-10-13 ~19:55 UTC (scheduled shadow run 18).**

## Now
- **Live and autonomous** (Austin, 2026-10-06). It may message customers, vendors and teammates as Austin's office. Hard gates are unchanged: money, new vendors, publish/Stripe, source files, and MAYDAY decisions.
- **NOT YET APPLIED: the scheduled task update.** On 2026-10-06 the update to `trig_01Phen9nqND9YCZ3ju4B72CD` was blocked by the session's permission check and needs Austin's go. The update would rename it to "Order Concierge (live)", run it every 2 h every day at :12 UTC, and point the prompt to `00-charter.md` + the autonomy override. Until then it still runs as "Order Concierge (shadow mode)" at 06:52 and 12:52 LA time, weekdays, flag-only. Runs 11 to 18 ran as shadow (alerts and internal notes only, no customer or vendor messages).
- **NOT YET APPLIED: the canon links.** `standing-overrides.md` (table row "Order Concierge and Reply Responder can't message customers yet") and the `one-voice-protocol.md` lane row "Read-only / internal: Order Concierge (shadow)" still say read-only. Both docs are too large to rewrite safely from this chat. Add a top block linking `override-2026-10-06-concierge-autonomy.md` and edit those two rows (exact edits are in the override file §"What changes").
- Charter: `00-charter.md`. Learned rules: `mistakes-and-fixes.md`. Run logs: `claude/command-center/order-concierge-runs/` (latest: `2026-10-13-run-18.md`).

## Run 18 (Oct 13, ~19:55 UTC)
- **26 red, 50 amber open.** New: 0 red, 1 amber (vendor handoff PP-0739, Hank, no in-hand date). 1 resolved by me (PP-0684 deadline intake). 1 internal note.
- **Still live: the "expired" auto-dismissal of spec and physics alerts.** `recheck_operational_alerts()` dismissed PP-0770 (red spec match) at 14:25 UTC today. PP-0751 (red) and PP-0779 (amber) are next. Fix (Austin-only Lovable publish): add `concierge_spec_match` and `concierge_physics` to the function's exclusion list.
- **Red ack-gate crossings coming:** PP-0597 and PP-0744 (Hank) about Wed 05:00 UTC; PP-0793 and PP-0800 about Wed 15:00-17:00 UTC.
- **Status fixes (Francis):** PP-0730, 0754, 0759, 0769, 0783 shipped but still `production`; PP-0303 and RPP-0073-2 have tracking but `production`; PP-0573 `shipped` with no date or tracking.

## Run 15 (Oct 12, ~13:55 UTC)
- **27 red, 80 amber open.** New: 3 red (PP-0783 avi: vendor job due Oct 9, no tracking, hard date Wed Oct 14; PP-0600 Natalie Gitelmaker and PP-0622 Curtis Bomgaars: windows passed, today's promised window not posted), 11 amber (pre-ship 0482, 0672, RPP-0557; reply clock RPP-0551; deadline intake 0800, 0803, 0804, 0807, 0809; vendor handoff 0545, 0793). 14 internal notes. 1 resolved by me (0482 red, replaced by amber), 13 by the hourly job since Oct 9.
- **Out of scope but urgent:** PP-0624 (shipped Oct 5) quality complaint wants a free corrected order and a reply today, none since Oct 11 21:06 UTC.
- **DB degraded:** about half of queries 504; all writes succeeded.
- **Status fixes (Francis):** 0276, 0595, 0542 look real; 0303, 0529, 0656, 0660, RPP-0073-2 are holdover/first-print only.
- Still open from earlier: ack-table sync and 4over exemption (Austin, Lovable); the hourly job closing alerts on `partially_shipped`; the Oct 9 review has no record in the project.

## Run 13 (Oct 8, ~14:10 UTC)
- **36 red, 84 amber open.** New this run: 3 red (PP-0634 guardrails: Oct 30 event + CLF never acknowledged; PP-0529 ack gate: CLF 1,041 h; PP-0781 spec match: item says silver back, customer and proof say ivory), 9 amber (ack gate 0645; vendor handoff 0702, 0762, 0782, 0785; deadline intake 0781, 0784; physics 0595; pre-ship 0741). 11 internal notes written. 1 alert resolved by me (0761 ack gate: assignment replaced by 4over). 30 resolved by the hourly job (26 handoffs on package publish, 3 acks, 1 reply clock).
- **Finding:** 4over has no portal login, so it can never acknowledge. The ack-gate fix (Austin-only) should exempt it. The in-hand-date handoff rule also fires on nearly every 4over assignment.

## Run 12 (Oct 7, ~19:55 UTC)
- **35 red, 105 amber open.** New: 0 red, 11 amber. 10 internal notes. **7 alerts were dismissed as "expired" by a system job at 14:25 UTC** (physics on 0597, 0642, 0649, 0675, 0684, RPP-0539; spec match on 0597); not re-raised. Austin to confirm that expiry was intended.

## Run 11 (Oct 7, ~13:55 UTC)
- **40 red, 99 amber open.** New: 0 red, 7 amber. 7 internal notes. **Not written on purpose:** PP-2026-0656 pre-ship (its holdover shipment row makes `dash_order_shipped()` true, so the hourly job would wipe the alert).

## Run 10 (Oct 6, 19:5x UTC)
- **40 red, 106 amber open.** New: 4 red, 42 amber (RPP-2026-0398, PP-2026-0638, PP-2026-0597).
- **Finding: the ack-gate reads the wrong table.** 33 older orders have `order_item_vendor_assignments.acknowledged_at` null but the legacy `vendor_assignments.acknowledged_at` set. Run 10 raised 33 reds from the item table, saw the pattern, and retracted them. Fix in Lovable (Austin-only): write the ack to both tables, or read either. Note `recheck_operational_alerts()` also reads only the item table.

## Shipped Oct 6
- **DB patch:** `recheck_operational_alerts()` no longer wipes late, pre-ship and guardrail alerts on "vendor assigned", and deadline intake no longer clears on `ship_window_start` (~14:52 UTC). Rollback: `rollback-recheck-operational-alerts-2026-10-06.sql`. Runs 10 to 15 confirmed it held.
- **Internal notes back on:** `update_order_message_timestamps()` skips internal rows (re-verified in runs 11, 12, 15 and 18: `last_staff_message_at` did not move after the notes).
- **AGENT-BOARD-1** sent to Lovable (`umsg_01m48v065qeajrh835hga3z7kj`, build only): the migration for the patch; `agent_board_posts` and `thread_holds`; the RPCs `agent_board_post`, `claim_thread`, `release_thread` and `agent_board_brief`; auto-posts from red alerts, agent runs and inbox notes; the `/admin/agents` Board tab and a Board strip on order and quote pages.
- Owner split emailed to Francis and Bailey at 14:24 UTC (from the run 09 chat).

## Pending
1. **Austin:** PP-2026-0783 (avi, hard date Wed Oct 14): vendor job overdue, no tracking; Francis to get tracking or an air-freight fix today. (Run 17 saw it shipped Mon 23:18 UTC with UPS tracking; Francis still needs to fix the status.)
2. **Austin:** PP-2026-0624 quality complaint (free corrected order demanded, reply owed today). Money decision.
3. **Austin:** PP-2026-0634 (Savannah, Oct 30 event): CLF must start; print files already exist in Drive (22 names + 28 blanks).
4. **Austin (Lovable):** sync vendor acknowledgments into `order_item_vendor_assignments`, make the recheck job read either table, and exempt 4over (no login) from the ack gate.
5. **Austin:** approve the scheduled-task update to "Order Concierge (live)" (see Now).
6. **Austin (Lovable):** stop the "expired" auto-dismissal of `concierge_spec_match` and `concierge_physics` alerts (run 18 finding; PP-0770 lost on Oct 13).
7. **Review (was Fri Oct 9):** red precision, corrections, token spend; decide on the 2 h cadence and on moving the checks into server code (STALL-1 plus a Concierge-checks job). Fold in the ack-table finding, the vendor-handoff in-hand-date rule and the "event" keyword noise.
8. **Gaps in the checks:** (a) customer messages on an original (shipped) order's thread about its reprint (RPP-0398) are invisible to the per-order guardrails and reply clock; follow `reprint_of`. (b) `dash_order_shipped()` treats a holdover or partial shipment as shipped, so the hourly job wipes pre-ship alerts on orders like PP-2026-0656. (c) `orders.last_customer_message_at` is moved by internal vendor emails (PP-0656); the reply clock needs an `is_internal` filter. (d) Ship-window fields go stale after a new window is told in chat (RPP-0557 shows Oct 1-3); read the latest told window from messages.
9. **Inbox doorman:** routing mostly exists already (`inbound_email_log`, `support_tickets`); the gap is Gmail mail that never hits the forwarder and a single "who answers" owner per ticket. Scope with `claude/inbox-agent/`.
