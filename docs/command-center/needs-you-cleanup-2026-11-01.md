# Needs you cleanup · 1 Nov 2026 (Cowork, Austin approved: "clean up the 507 overdue items down to 20 live items")

Nothing was deleted. Commands were set to `superseded`; notifications were closed. Every change carries the prefix `Cowork cleanup 1 Nov (Austin approved): <reason>` (commands: `rejected_reason` + `human_note`) or `Cowork cleanup 2026-11-01 (Austin approved): <reason>` (notifications: `closed_reason`). No customer or vendor message was sent and no blocked send was released.

## Where the "N overdue items" email number comes from
`attention_overdue_items(p_user)` counts **admin_notifications** for Austin (kind = action, not closed, not hidden, due_at < now). It is not `agent_commands`. The biggest sources were `agent_approval` (one per Ops Bus command), `proof_text_red`, `order_stall_mayday` and `order_stall`. Both tables were cleaned.

## Before → after
**agent_commands open** (pending_approval + blocked_by_policy): 320 → 34
- blocked_by_policy 234 → 14 (8 are scheduled auto-retries that send themselves Mon 2 Nov)
- pending_approval 86 → 20 (17 asks, 1 email campaign, 1 Tatcha amend, 1 quote merge in Bailey's lane)

**Austin's admin_notifications open** (the digest): 524 → 37 (34 overdue)
- agent_approval 299 → 24 · proof_text_red 105 → 2 · order_stall_mayday 45 → 5 · order_stall 43 → 0 · prepress_escalation 10 → 3 · possible_lockout 7 → 0 · campaign_failure 4 → 0 · customer_upload_failed 4 → 1 · responder_escalation 2 → 1 · others 0–1

## What was closed and why (commands, 286 superseded)
- 117 blocked sends overtaken by a later customer-facing message or action on the same thread.
- 38 blocked sends on quotes already paid/closed; 22 on orders already shipped/closed.
- 26 `order.hub_late_at_vendor` alerts (duplicates of the stall flag + Taskmaster's Francis vendor list; Hank consolidated chase 31 Oct). Orders: PP-2026-0597, 0659, 0671, 0720, 0731, 0735, 0740, 0742, 0744, 0745, 0779, 0786, 0788, 0800, 0803, 0814, 0824, 0832, 0838, 0839, 0849, 0852, 0855, 0857, RPP-2026-0624.
- 29 `order.spec_drift_decision` cards (detector flood: package layer names vs structured order fields; no add-on billing). Orders: PP-2026-0751, 0766, 0844, 0864, 0870, 0879, 0894, 0904, 0905, 0909 (×2), 0911 (×2), 0914, 0917, 0918, 0920, 0923 (×2), 0933, 0934, 0936, 0938, 0943, 0946, 0954, 0955, 0959, RPP-2026-0416.
- 4 drip campaigns 9+ days overdue (not sent late; newest kept as 45c775c3).
- 33 asks whose default fired, Austin decided, or the matter closed: 74144ea4, e01869d5, dcd10389 (Julia, $90 back approved 30 Oct), 51aeded2, 74130499, 4fc680f6, 8d8e1fc3 (Natalie → reprint), 7802ad4f, 6f70c168, 450912eb, 22252a2a, ce80086c, 49fa4a8c, fc8a8929, 635fd01e, 396f2112, 0a3997fc, 4b55addf, 33bda6d8 (WASHOUT → LuxuryCards), 239a0b8f, 482abff1, 1f322178 (Derrick → bronze 115), f9ecb3e6, 90ab9ba8, 5eec6f6a, aa2ae373, 49d250fa, d5d4de68, 27396406, d2369214, 30ced467, 8905ee04, a7568d28.
- 17 specific blocked sends: 34d975ef + 7834b48a (duplicates of Claire's queued Mon message f6180186; note f6180186 asks about blank pages 2/14/15 but not the 50-copy check), 547c1bc5 (outdated sticker-only offer to La Gravinese, would have fired Mon), staff retries 62120a06/38bc6629/919c64fe/44fbec75, already-answered 0105e9d2/68c14d08/dcbe0f12/51acf6d4/0e021e53/ac894c1b/1f291ca7/00709f56/80d1721a, a8abb5ab (Brandey refund wording waits on ask 3484ad56).

## Notifications closed (487)
275 agent_approval whose command is closed · 81 proof_text_red on orders already in production/shipped · 22 proof_text_red tool failures/duplicates (TEXT-CHECK-2 pending) · 41 order_stall (Francis/Bailey hold own copies) · 40 order_stall_mayday that were vendor/production-only (ack, read-back, assignment, proof) · 7 stale prepress escalations · 7 possible_lockout + 1 auth_failure (aged) · 4 campaign_failure · 3 customer_upload_failed (2 since quoted, 1 duplicate) · 2 proof-approved FYIs · 1 ops task · 1 duplicate Stripe-key escalation.

## Updated, left open
- 3770b4cf Aretha PP-2026-0922: note added (Mr. Ye asked 31 Oct for a notebook-only price; notepads to 4over).

## Rollback
Backups (RLS on, no policies): `public.cowork_needsyou_backup_20261101` (320 commands: id, status, rejected_reason, human_note, human_note_at) and `public.cowork_needsyou_notif_backup_20261101` (524 notifications: id, closed_at, closed_reason, hidden_reason).

```sql
-- commands
update agent_commands a set status=b.status, rejected_reason=b.rejected_reason, human_note=b.human_note, human_note_at=b.human_note_at
from cowork_needsyou_backup_20261101 b
where a.id=b.id and a.status='superseded' and a.rejected_reason like 'Cowork cleanup 1 Nov%';
-- notifications
update admin_notifications a set closed_at=b.closed_at, closed_reason=b.closed_reason
from cowork_needsyou_notif_backup_20261101 b
where a.id=b.id and a.closed_reason like 'Cowork cleanup 2026-11-01%';
```
Drop the two backup tables after ~2 weeks if nothing needs restoring.
