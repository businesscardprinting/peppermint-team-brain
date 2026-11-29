# TODAY-BOARD-3 · Roster hours for alerts + Austin lane fixes (small)

BUILD only, do not publish. One small migration. No AI, no emails.

## 1. Roster work windows (alerts fail closed without them)
Set `team_roster.timezone` and `today_work_windows` (local time, ISO days, end exclusive) in a migration:

| Person | user_id | timezone | windows |
|---|---|---|---|
| Francis | 8025b20a-1066-4883-9e50-585167e402ba | Asia/Manila | Mon–Fri 13:00–19:00; Mon–Fri 21:00–23:59; Tue–Sat 00:00–01:00 (= 05:00–11:00 and 13:00–17:00 UTC) |
| Bailey | 96ce2722-1875-4448-a48d-99d632495b2c | Europe/Lisbon | Mon–Fri 09:00–17:00 |
| Tom | 0af05cf8-eaaf-4bbf-99ed-26884ebfed1c | America/Sao_Paulo | Mon–Fri 09:00–18:00 (provisional) |
| Aurora | f7dadc32-638d-437e-ba16-e732d9263966 | Europe/Berlin | Mon–Fri 09:00–18:00 (provisional) |

Notes:
- Tom's and Aurora's hours are provisional until they confirm. Add a comment on the column saying so.
- Make the "Turn on alerts" banner on `/admin/today` also show a one-line hint when the viewer has no roster window ("Your alert hours aren't set; ask Austin").

## 2. Austin lane: priority is wrong
Monday's Austin lane has all 6 scheduled calls and both MAYDAY asks in Today / If time, under 10 plain asks. Change the rank rules:
- **Scheduled calls are always Now (1).** Any `consult` item with a `due_at` on the board date is priority 1 in every lane, outside the 5-per-lane cap. They are fixed appointments.
- **MAYDAY asks are always Now (1).** An `ask` whose title or payload starts with or contains "MAYDAY" (case-insensitive) sets `mayday = true` and priority 1, outside the cap. This is our own agents' structured flag convention, not customer text, so it's trusted here.
- **Drop non-decision asks.** Don't create items for asks that are status cards rather than decisions:
  - titles starting "Team card";
  - empty/generic titles like "Ask. Needs a person to review it." Instead, show those as one muted line under the lane: "N other asks in Needs you".
- Then rebuild `2026-11-02` (idempotent) and report the Austin lane in order with priority and due time.

## Report
- Migration name.
- `select name, timezone, today_work_windows from team_roster`.
- The Austin lane for 2026-11-02.
- Per-lane priority counts.
- A dry run of `today_board_alerts` for Monday 06:00 UTC that shows who would get which alert, with nothing sent.
