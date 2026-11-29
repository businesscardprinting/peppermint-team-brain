# REPLY-HOURS-FIX-1 (drafted 30 Oct 2026 ~14:50 UTC, Cowork, Austin said "yes, send the fix")

**Timer:** queued for the 06:00 UTC morning dev window on Sat 31 Oct (override 2026-10-21 no-dev-in-peak-hours). Build only; Austin publishes.

**Why:** 7 customer replies sat unsent for 7–17 h on 29–30 Oct (Kunwar @ South Mountain Capital, La Gravinese, Marc @ Triangle Blue Print, Juliana, Michelle, Miguel @ herbal hushh, Nik @ Redemption Roofing). Answers to customers were blocked as after-hours follow-ups, the blocked rows never retried, three were parked as approval cards, and the Closer's next run couldn't re-insert them. Resent by hand 30 Oct 14:36–16:0x UTC.

---

## Prompt (send as written)

Fix the Ops Bus so a reply to a customer is never stuck. Four parts. Database and edge-function changes only, no UI redesign. Don't publish; I will.

**1. The hours rule applies to unprompted follow-ups only.**
Today `thread.post` and `quote.resend` get `blocked_by_policy` with "Follow-up outside weekday 09:00–17:30 customer time" even when they answer a customer message (example: QR-2026-1692 cmd 0b0c4c55, QR-2026-1341 cmd 27ccd332). New rule:
- A command is a **reply** (never subject to the hours rule or the follow-up caps) when ANY of these hold: the payload has `reply_to`; the latest non-internal message on the quote/order is from the customer (not staff) and is newer than our last outbound customer message; or `payload.kind` is `reply`, `requote` or `first_quote`.
- `quote.send` (first quote) is always a reply-class send.
- Only unprompted follow-ups and check-ins keep the weekday 09:00–17:30 customer-time window. When the customer timezone is unknown, use the phone area code / country to guess it, and fall back to US Eastern, not to "blocked".
- Keep everything else: thread holds, the 10-minute same-customer spacing, banned-words lint, money gates.

**2. Blocked sends retry on their own.**
When a command is `blocked_by_policy` with a `retry_after`, re-run the policy check at `retry_after` (the existing cron or `agent_commands_sweep_stale` is fine; no new cron if one already runs every few minutes). If it now passes, send it and mark `done` with `result.retried_at`. If the thread has a newer customer message or a newer outbound message by then, don't send: mark it `superseded` with the reason, and create a Needs-you item so the lane owner rewrites it. Max 3 automatic retries, then Needs you.

**3. Hours blocks never become approval cards.**
A command that was blocked only by the hours rule must not be converted to `pending_approval` (QR-1692/1669/1461 sat in Needs you overnight that way). It waits for its `retry_after` instead. Approval cards stay for money, the $10k auto-send cap and the existing human gates.

**4. `thread.post` without `quote_id` or `order_id`.**
About a dozen Closer posts failed with "thread.post needs quote_id" on 29 Oct. If `payload.quote_id` / `payload.order_id` is present but the column isn't, copy it into the column on insert. If neither exists but `payload.reply_to` is a quote/order message id, resolve the thread from that message. Only fail when none of these resolve.

**5. Visibility.**
Add a Needs-you item, deduped per thread, when a customer-reply command (rule 1 class) has been blocked or pending for more than 60 minutes, titled "<first name> @ <company> is waiting on our reply since <time>". Include the blocking reason and a one-click "Send now" that approves it.

**Tests:** a reply to a customer message at 03:00 customer time sends immediately; an unprompted follow-up at 03:00 waits and auto-sends at 09:0x; a blocked reply whose thread got a newer customer message is superseded, not sent; a `thread.post` carrying only `payload.quote_id` succeeds; the 60-minute Needs-you item appears and clears when sent.

Report: the files and functions changed, migration names, test results, and how many existing `blocked_by_policy` rows the new rule would have sent.

---

## Rollback
Revert the commit. The policy function returns to its previous version, and the retry job is a no-op once the function is restored.
