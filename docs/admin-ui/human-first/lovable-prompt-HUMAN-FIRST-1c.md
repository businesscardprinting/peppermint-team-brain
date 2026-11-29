# HUMAN-FIRST-1c · Call alerts go to the person leading the call, and the daily email says who leads

BUILD only, do NOT publish. One migration (replace two SQL functions) + email template + one small admin button. No new cron, no AI, $0 run cost. A NEW job.

## Why (Bailey, 22 Oct)
"The email tells me every single day: every call is yours, you're lead. But I know you're usually taking them… then I get the Mayday, the call's starting in 10 minutes."

Audit:
- `consult_safety_tick` (`drizzle/migrations/0497_consult_safe_1.sql`) adds a `bat_signals` row for every call, sets `level = 'mayday'` at the start stage, and emails the owner plus every co-host directly. 83 emails reached Bailey in 7 days, 47 of them MAYDAY.
- `routeOwners()` (`src/lib/bat-signal/core.ts` ~340) then sends any MAYDAY to every lane.
- Austin led 19 of the last 20 calls.
- Bailey must stay a calendar guest on every call (Austin wants that: `consultation_settings.default_guests`). Only the alerts and the email wording change.

## 1. `consult_safety_tick` (replace the function, same signature)
- **Start-stage alert:** `level = 'owner'` (not mayday). Recipients: the consultation's owner/lead only. If no owner is set, Austin (`role = 'owner'`).
- **Escalation:** on the NEXT tick, if the call has started, the lead hasn't acknowledged ("I'm on it"), and there is no sign the call is happening (whatever signal the function already uses), raise to `mayday` and notify the co-hosts. Don't promise a 3-minute escalation: the tick runs every 15 minutes.
- Earlier reminder stages (e.g. 10 minutes before) go to the lead only.

## 2. `routeOwners()`
- Signals of kind call/consultation are routed to the consultation's lead user, not to lanes. If the lead isn't a lane person (Austin is not a lane), deliver to Austin directly through the same path other owner-level alerts use. Never return an empty recipient list for a call; fall back to Austin.

## 3. `consult_set_owner(p_id, p_owner)`
- When the owner changes, keep the previous owner as a co-host, so they stay on the calendar invite. Keep `default_guests` (Bailey) on every invite.

## 4. Daily team email (`bat-signal-team`) and Bailey's view
- Add a **Calls today** block at the top. One line per call:
  - time in the reader's time zone;
  - customer + company;
  - one line from their booking note;
  - **Lead: <name>**;
  - "files attached: yes/no".
- Wording rule: the email never says "you're lead" / "yours" unless the reader IS the lead.
- Each line links to `/admin/consultations/<id>`. On that page add a button **I'll take this one** (staff only, calls `consult_set_owner` with the current user). Show **Give it back to Austin** when the current user is the lead. No unauthenticated action links in email.

## Don't touch
Booking flow, calendar sync, `default_guests`, customer emails, the assistant, the sidebar, pricing, Stripe, publish.

## Tests + reply
- Tests:
  - the start-stage alert goes to the lead only (lead = Bailey; lead = Austin; no lead → Austin);
  - the next-tick escalation reaches the co-hosts;
  - a call signal never routes to an empty list;
  - the owner change keeps the old owner as co-host;
  - the email for a non-lead says "Lead: Austin", never "yours";
  - the button sets and resets the lead.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, migration, tests, a sample rendered "Calls today" block for tomorrow's calls (read only), and a one-line rollback.
