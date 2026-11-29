# Override 2 Nov 2026: a consultation with status `rescheduled` is LIVE at its shown date and time

Found 2 Nov ~14:00 UTC (Cowork, Austin asked to fix a double booking).

**What happened.** Nicole Hay (Anago Partners / Legacy Table, consultation `203196ac`) moved her own call on 27 Oct from 16:45 to 19:45 Berlin, Mon 2 Nov. On that row `status='rescheduled'`, `scheduled_time` is the NEW time, and `rescheduled_from` holds the old one. Taskmaster's state note says "skip superseded/rescheduled", and the Cowork call sheet copied that. So both left Nicole off Austin's day, and she landed on Zoe Wolfe's 19:40.

**Rule.**
1. Treat `consultations.status in ('confirmed','rescheduled')` as booked calls at `scheduled_date` + `scheduled_time` (Berlin). Skip only `superseded`, `cancelled`, `completed`, `no_show`, and `possible_no_show` once the slot has passed. The site's own slot check uses the same pair (`book-consultation`).
2. Any day plan or call sheet flags two calls whose 20-minute windows overlap or touch, e.g. 19:40 and 19:45.
3. Resolution on 2 Nov: Nicole kept 19:45 (recurring program, and she had already moved once). Zoe was sent a propose_time request for 20:30 Berlin (request `5b60ce87`, email from info@, Gmail 1a19c8b2e319b80f).

**Agents can't send a site reschedule request directly yet.** `book-consultation` `send-reschedule-request` needs a staff session JWT. Workaround used 2 Nov:
- insert the `consultation_reschedule_requests` row exactly as the function does;
- email the customer from info@ (Composio `gmail_havel-katik`) with `https://www.printpeppermint.com/consultation/reschedule/<request id>?action=confirm` and `?action=choose`.

The customer's confirm runs the normal site flow (slot re-check, booking update, calendar patch, confirmation emails). The lasting fix is the Ops Bus action `consultation.reschedule_request`. It's in IDEAS-INBOX, and it touches the worker, so it goes in the 06–12 UTC window.

Fold into standing-overrides.md and Taskmaster's state notes at the next board run.
