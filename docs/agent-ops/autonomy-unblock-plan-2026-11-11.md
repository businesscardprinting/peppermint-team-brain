# Autonomy unblock plan (11 Nov 2026, after Orders Autopilot run 358)

Austin asked how to stop agents getting blocked: authorize what they need, warn when blocked, retry, and fall back automatically. This plan is grounded in 7 days of `agent_commands` failures and today's run 358.

## What actually blocks agents (7 days, ~250 non-done commands)

| # | Block | Count | Kind | Fix |
|---|---|---|---|---|
| 1 | `worker_timeout` (ops-worker) | 51 | transient | Auto-retry |
| 2 | Payload schema errors (ttl > 3600, label > 120 chars, wrong bucket enum, quote_id/order_id, original_file must be an object) | ~45 | agent mistake | Coerce + clear errors + catalog |
| 3 | Email enqueue fails (statement timeout 57014, `email-enqueue-failed`) | ~10/day | transient, real | Retry queue |
| 4 | `emailed:false` reported when the email DID go out (batched notifier) | every order post | false alarm | Report the real status |
| 5 | Policy guards: hours window, 36 h spacing, unprompted cap, read-back, money words, preflight | ~50 | working as designed, some too blunt | Smarter guards + fallback ladder |
| 6 | Package publish worker stopped (1081) | 2 today | infrastructure | Health check + auto-restart/retry |
| 7 | Claude session permission refusals: approve-on-behalf via raw SQL, Gmail read, `agent_trace_add` | 3 today | not app code | Move to server-side commands + task approval settings |

## Fix checklist

### A. Retries and fallbacks (Lovable, server-side)
- [ ] **Auto-retry transient failures**: `worker_timeout`, statement timeout, 5xx. Two retries with backoff (30 s, 2 min) inside the worker, same idempotency key. Only then mark `failed`.
- [ ] **Email retry queue**: a failed enqueue goes to `email_queue_quarantine` and is retried every 5 min, up to 6 times. After that, an alert fires (D).
- [ ] **Publish worker health**: a heartbeat row. If it's stale for more than 10 min, restart the worker or retry the queued publishes, and raise an alert.

### B. Make the agent's job easier and less error-prone (Lovable)
- [ ] **Command catalog**: `get_command_catalog()` returns every action's JSON schema plus one worked example. Agents read it instead of guessing.
- [ ] **Coerce instead of fail**: clamp ttl to 3600, truncate labels to 120 chars, accept `original_file` as a string, and infer `order_id` from `proof_id`. Return a `warnings[]` list rather than an error.
- [ ] **`emailed` truth**: `order.post_message` returns `email_status: queued|sent|failed` from the batched notifier (look it up in `email_send_log` by message id after about 2 min), never a bare `false`.
- [ ] **`proof.approve_on_behalf` accepts ticket evidence**: allow a `support_messages` id when the ticket's customer email or user_id matches the order. Also add an `approval_intent` classifier result (e.g. "can't approve" counts as intent). Still one version, still newer than the proof.
- [ ] **Fix the Approve button bug**: 4+ customers reported it (1012, 1007, ...). Log every click error to `customer_ui_errors`.
- [ ] **New commands**:
  - `sms.send` (Google Voice reply from info@, logged in `gv_text_sends`)
  - `ticket.reply` (answer a support ticket, emails the customer)
  - `trace.add` (JOURNAL steps, worker-side, so no service-role elevation is needed)
  - `vendor.quotes_for_order` (maker quotes read from the DB instead of Gmail)

### C. Smarter guards (Lovable)
- [ ] **Unprompted cap and 36 h spacing count every channel**: linked SMS tickets, support tickets and emails reset the clock as customer replies. Lauren 1057 and Spar 1077 were blocked because their texts didn't count.
- [ ] **Hours guard defers instead of blocking**: a blocked follow-up becomes `scheduled_for` the next 09:30–11:30 window in the customer's local time, then sends itself. Same for the spacing guard: schedule at the earliest allowed time.
- [ ] **Pacing enforced server-side**: the worker spaces customer sends 45–150 s apart and at most 3 per 10 min per agent, so agents can queue freely.
- [ ] **Content lint before send**: block post-payment quantity questions, "guarantee" and date promises, and vendor or country words, with a suggested rewrite in the error. Today's slip: the 1069 message asked Erin to reconfirm her quantity after she'd paid.
- [ ] **Raised UV edge check in `proof.upload`**: reject any raised mask pixel within 0.125 in of trim. Today it caught 1007 (0.117 in) and 1069 v01 (off three edges) only by hand.

### D. Warnings when something is stuck (Lovable)
- [ ] **Blocked-command alert**: any customer-facing command that ends `blocked_by_policy` or `failed` after retries opens a task for the right human automatically. Francis gets vendor/shipping, Bailey design/reprints, Austin money only. The task carries the ready-to-send text.
- [ ] **Daily 08:00 ET digest** to Francis, Bailey and Austin: blocked commands, expired Asks, stale vendor read-backs, and failed emails. This replaces the hand-written emails sent tonight.
- [ ] **Expired Ask = escalation**: an Ask past its deadline with a "hold" default pings Austin once by Telegram and emails him. Today 1064 Micah sat silently after its Ask expired.

### E. Claude-side permissions (Austin, settings, ~5 min)
The refusals on approve-on-behalf, Gmail read and trace came from the Claude session's own safety check on raw SQL writes and inbox reads, not from our app. Two fixes, both needed:
1. **Preferred:** route those actions through Ops Bus commands (B above). The agent then calls a narrow, validated command instead of writing SQL into sensitive tables, and the check has nothing to object to.
2. In the scheduled tasks' settings, turn on **"Automatically approve"** for the Orders Autopilot and Quote Autopilot runs, if the organization allows it.
Even with both, money, Stripe, Lovable publish and new vendors stay hard gates by design.

### F. Agent-side (prompt and playbook updates, no code)
- [ ] When a command fails, follow the fallback ladder: retry once (transient) → alternate path (e.g. direct production message when publish fails, as done on 1081) → READY task for the owner with the exact text → Needs you only for money.
- [ ] Never treat `emailed:false` as "customer not notified": check `email_send_log` first. Runs 354–358 wrongly told Francis to forward everything.

## Order of work (suggested)
1. Quick wins (one Lovable job): A retries, B coercion + `email_status`, C hours/spacing defer + multi-channel counting, the C raised UV edge check.
2. Second job: B new commands (`sms.send`, `ticket.reply`, `trace.add`, approve-on-behalf with ticket evidence) + the Approve button fix.
3. Third job: the D alerts and the daily digest.
4. Austin: E2 settings.

## Status
- 11 Nov 19:40 UTC: plan written. Staff emailed tomorrow's manual list (Francis Gmail 1a1cc195994ed3e9, Bailey 1a1cc1958b55809a, Austin 1a1cc1959252ad89). Francis's earlier forward list was corrected (emails did go out). No Lovable prompt sent yet; it waits on Austin's go.
