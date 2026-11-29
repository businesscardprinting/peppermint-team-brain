# Staff Quote Desk: how the Quote Autopilot handles staff-requested quotes

v1.1, 14 Oct 2026 (Austin, Cowork: "We used to do quoting through Gemini... build an interface... that lets my employees initiate a quote that will be done by AI." Bailey asked for it). Build: STAFF-QUOTE-1 (commit 765c61e) + 1b. Columns are live in the DB (migrations 0483/0484); staff see the button after Austin publishes.

## What a staff request looks like
- `quote_requests` row, `quote_origin='staff'`, `source_page='staff-desk'`, `status='new'`, `staff_requested_by` = the staff member, `staff_request_mode` in `review` (default) · `send` · `price_check` · `hold`.
- The brief (call notes/specs) is staff-only: read it from `quote_staff_request_v` (field `staff_brief`) or the internal note `🧾 Staff brief (<first name>, mode=<mode>): …`. After 1b, `description` holds only a neutral line ("Quote requested with <first name> at Peppermint"). The brief is **not a customer message**: never quote it back, never answer it as if the customer wrote it, never copy it into anything customer-facing. The customer is the row's name/email/company.
- Files on the row are the customer's art (open every one, Art Read as usual).

## What the Autopilot does (every run, same quality bar as any first quote)
1. Pick it up like any new quote: claim note, one-voice check, POSTURE + ART READ, cost book × customer band, renders (no render, no send), vendor RFQ when needed. The staff brief beats a guess; where it's silent, intuit the closest spec and say so in POSTURE.
2. Then by mode:
   - **send**: send the first quote exactly as for a web request. Note `🤖 Staff desk: sent for <first name>`.
   - **review**: write `options`, stage the send as `agent_commands` `quote.send` with `status='pending_approval'` (same as the >$10k staging), then Ops Bus `quote.staff_draft_ready {quote_id, review_minutes:120}`. Do not send. Note `🤖 Staff desk: draft ready for <first name> · auto-send <time UTC>`.
   - **price_check**: write `options` + renders + POSTURE, then `quote.staff_draft_ready`. No staged send, no customer contact, `quoted_at` stays null.
   - **hold**: touch nothing.
3. **Auto-send sweep** (start of every run; `agent_gate('quote-autopilot')` counts it as `staff_review_due`): staged `pending_approval` `quote.send` commands whose quote has `staff_request_mode='review'` and `staff_review_until < now()` and no staff customer message since → approve the command (status → approved; the kick trigger runs it). Note `🤖 Staff desk: review window passed, sent`.
4. If the staff member edited and sent it themselves, or put it on hold, the thread is theirs (one-voice). After the first quote is out (`quoted_at` set) the Quote Closer owns follow-ups as usual, unless the staff member posts again.
5. Never: message the customer in price_check or hold mode; send a second first quote; show cost, vendor or margin anywhere customer-facing (the "Why this price" block is staff-only).

## Gate (applied 14 Oct 11:38 UTC, Cowork)
In the DB function `agent_gate_quote_autopilot()` (source of truth; mirror `claude/agent-ops/gates/agent-gate-functions.md`):
- `new_quotes` and `stuck_new_claims` skip rows with `staff_request_mode='hold'` or (`review`/`price_check` and `ai_draft_ready_at` set).
- New count `staff_review_due`; `agent_gate()` treats it as work.
- Rollback: re-run the pre-change definitions in `agent-gate-functions.md` (its quote-autopilot function and `agent_gate` key list are the pre-change text, plus the note at the end).
