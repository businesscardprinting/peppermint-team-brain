# Order Concierge: mistakes and fixes (read at the start of every run; rules here bind)

Format: `date · order · what happened · root cause · fix · RULE`

## Seeded from runs 01-09 and the 2026-10-06 review
- 2026-10-05 · all late orders · The hourly `recheck_operational_alerts()` wiped every late and dispute alert about an hour after each run. · Root cause: auto-resolve fired on "vendor assigned" and "proof posted". · Fix: function patched 2026-10-06 ~14:52 UTC; AGENT-BOARD-1 Part 0 captures it as a migration. · **RULE:** if open red alerts drop sharply between runs with no shipments, check `details->'resolution'->>'by'` and the function definition before re-raising.
- 2026-10-03 · RPP-2026-0073-2 Julia Fulk · A human told the customer "your order has been delivered" when only the first print had shipped. · Root cause: the original order and the reprint were mixed up. · Fix: apology sent Oct 6. · **RULE:** before saying "shipped" or "delivered", match the tracking to the specific order number (reprints carry RPP-…); if unsure, say "in production" and check.
- 2026-10-06 · two Julias · Austin conflated Julia Fulk (RPP-0073-2, delivery mix-up) with Julia Melchior (PP-0643, the laser-cut chargeback, lost). · **RULE:** in reports, always write the full name, company and order number, never a first name alone.
- 2026-10-06 · run 09 · The task prompt said 120 days, but the plan said "every unshipped order". · Fix: this charter. · **RULE:** every paid, unshipped order is in scope, whatever its age.
- 2026-10-06 · notes "on hold" · Internal notes were held because they were thought to reset `last_staff_message_at`. The trigger has skipped internal rows for a while. · **RULE:** before keeping a safety hold, re-verify the reason it exists.
