# Override 2026-11-17 · Stale check before any delayed or batch send (Austin)

Austin, 17 Nov evening (quote sweep chat): "Some of the stuff may be stale too. We need to figure out a way to double-check stuff if it's stale, so we're not repeating or doing unneeded work."

## Rule
Before sending anything drafted earlier (a held batch, a scheduled nudge, a sweep), re-read each thread. Drop or rewrite the message if any of these is true:
- the customer has written since the draft was made;
- another agent or person has posted to the customer since the draft;
- the quote converted, has a linked order, or the customer paid;
- there's an open thread hold, or a Follow-up HOLD with a future date;
- the quote is closed or archived.

What it looked like on 17 Nov: QR-1960 (Marion @ Northeast Tool) got a flat-card offer ($525 foil / $499 gloss) from the Autopilot at 18:01. A sweep message drafted earlier went out at 21:07 asking "want us to price a quick-ship version?". A correction had to follow.

## Bulk sends
Filter in SQL before inserting:
- `last_customer_message_at < now() - 48 h`
- `last_staff_message_at < now() - 24 h`
- status not converted, closed or archived, `followup_state` not stopped
- an explicit exclude list for anything Austin has already handled.

Report the count sent and the count skipped, with the reasons.

## Idea (to build)
A server-side `stale_check(quote_id, drafted_at)` the worker runs before every `thread.post` older than 30 minutes. It holds the send if anyone has posted since `drafted_at`, and the hold appears in Needs-you with "stale draft" as the reason. That moves this rule into code instead of agent discipline.
