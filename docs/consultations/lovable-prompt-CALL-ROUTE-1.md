# CALL-ROUTE-1 · Call plan: Austin closes the big ones, Bailey takes the rest when his day is full (Lovable, BUILD only, no publish)

Written Mon 2 Nov 2026 ~20:30 UTC (Cowork, Austin chat). One additive migration plus an edge-function touch, so send in the 06–12 UTC window, AFTER BOOK-BUFFER-1 has built. No AI, $0 per call. Owner: consultations lane (`claude/consultations/00-status.md`). Folds in the older ideas BOOK-HOST-1, BOOK-BAILEY-2 and the "call-lead suggester".

## Why
Austin, 2 Nov: "I'm the best closer that we got, so it's good for me to hit as many of those calls as I can, especially on the big orders… There may be days where, to balance out my day and prioritize my time and energy, it'll make sense to funnel off some of the less important leads to Bailey."

Today every consultation lands on Austin: `a00_consult_owner` sets `owner_staff_id` to Austin unless a quote or order says otherwise. Nobody looks at which calls actually need him. 2 Nov had 7 calls back to back, including order-status calls.

## 1. Data (one additive migration)
**`consultations`** gets:
- `host_suggestion` text (`austin` | `bailey`), `host_score` int (0–100), `host_reasons` text[] (max 3 short lines);
- `host_pinned` boolean default false (customer asked for a host, or a person decided);
- `host_decided_by` uuid, `host_decided_at` timestamptz, `host_notified_at` timestamptz.

**`consultation_settings.routing`** jsonb, default:
```json
{
  "austin_id": "1577f4c6-99f0-48e0-8e20-91d52406a2da",
  "bailey_id": "96ce2722-1875-4448-a48d-99d632495b2c",
  "austin_daily_budget": 6,
  "closer_threshold": 60,
  "bailey_window_berlin": ["13:00", "18:30"],
  "bailey_weekdays": [1, 2, 3, 4, 5],
  "kids_week_tuesday_anchor": "2026-10-27",
  "auto_apply": false
}
```
Kids-week Tuesdays are every 14 days from the anchor (27 Oct, 10 Nov, 24 Nov, …). Bailey takes those calls (standing rule from 20 Oct) except the escalation list below.

## 2. Score each call (SQL function, no AI)
`consult_host_score(consultation_id)` returns score, reasons and suggestion. Score 0–100, capped:

| Signal | Points |
|---|---|
| Deal value from the linked quote (`quote_id`, else the newest open quote from the same email in the last 60 days): ≥ $5,000 / ≥ $2,000 / ≥ $1,000 | +35 / +25 / +15 |
| No quote: `budget_range` "$2,500+" or higher / "$1,000–2,500" / "$750–1,000" / anything else | +25 / +15 / +8 / +5 |
| `quote_requests.lead_tier` A / B, if that column exists (LEAD-TIER-1, not built yet; skip silently if missing) | +30 / +15 |
| `profiles.vip_manual` or an existing high LTV tier in `customer_intelligence_stats` (check the real enum values) | +20 |
| Returning customer with ≥ $2,000 lifetime revenue | +10 |
| Business email domain (not gmail, yahoo, aol, outlook, hotmail, icloud, proton, gmx, web.de, live, msn, comcast …) | +10 |
| Premium or complex spec words in `notes`, `reason_detail` or the linked request (packaging, box, rigid, metal, NFC, letterpress, foil, emboss, edge, acrylic, frosted, invitation suite, team, staff, launch) | +5 each, max +15 |
| Trade signals (agency, studio, designer for clients, print shop, reseller) | +10 |
| `reason = 'question'` | −10 |
| `reason = 'current_order'` with an existing order | cap the score at 30, reason "order status call" |

Score ≥ `closer_threshold` → suggest Austin. Below → Bailey-eligible. Each reason line is plain words, e.g. "$3,100 quote", "luxury yacht charter, frosted plastic", "order status, PP-2026-0882".

**Always Austin (pinned, never suggested away):** booked through `/book?with=austin`; the notes ask for Austin by name; an open MAYDAY or chargeback on the customer; a call Austin kept by hand.

## 3. Day plan
`plan_consultation_hosts(day date)` writes `host_suggestion` for every live call that day (status `confirmed` or `rescheduled`), in this order:
1. Pinned calls keep their host.
2. Kids-week Tuesday: every call below 80 inside Bailey's window → Bailey.
3. Order-status calls inside Bailey's window → Bailey.
4. If Austin still has more calls than `austin_daily_budget`, move the lowest-scored Bailey-eligible calls inside Bailey's window until he is within budget.
5. Tight pairs (gap smaller than `buffer_minutes`, from bookings made before BOOK-BUFFER-1): suggest the lower-scored call to Bailey if it is in her window.
6. Calls outside Bailey's window or weekdays stay with Austin, reason "after Bailey's hours".
7. Never give Bailey two calls that overlap or break the buffer.

Runs on: consultation insert or reschedule (that day only), and a pg_cron job at 05:30 UTC for today and tomorrow (SQL only).

## 4. Austin decides (nothing moves silently)
- **Call plan strip** at the top of `/admin/consultations` and on `/admin/today`, for today and tomorrow. Two lanes, Austin | Bailey. Each card shows:
  - Berlin time, plus the customer's local time;
  - first name @ company, what they want in one line, value, a score chip;
  - the reasons on tap;
  - buttons "Give to Bailey", "Keep with me", "Take it back".
  - Austin's count against his budget ("Austin 5 of 6").
  - Works at 390 px.
- **One Needs-you card per day** when the plan suggests moves (not one per call). Example: "Tue 3 Nov · 5 calls. Suggest Bailey takes 16:20 Donald Williams (order status, PP-2026-0882) and 16:45 Marc @ Great Lakes Candle Co ($795 quote). [Approve all] [Pick]". The card expires once the calls are over.
- `auto_apply` false (shipped default): suggestions only move when Austin taps. If true, unanswered suggestions apply at 10:00 Berlin.

## 5. When a call moves to Bailey
- `owner_staff_id` = Bailey; fill `host_decided_by` and `host_decided_at`.
- Calendar event: add the line "Host: Bailey King" to the description. Bailey is already a default guest; Austin stays on as a guest. Send no customer calendar update if the API allows `sendUpdates='none'`.
- Notify Bailey once (`host_notified_at`): a Today board item plus an email to baileykingdesign@gmail.com with the call card (who, what, quote link, notes, files, Meet link or phone number). Reuse the existing staff reminder path (`staff_reminders_sent`).
- Customer: the 1-hour reminder email gains one line naming the host ("You'll be speaking with Bailey from our design team" / "You'll be speaking with Austin, our founder"). Leave the rest of the email unchanged.
- "Take it back": owner returns to Austin, and Bailey gets a one-line "no longer yours" note.

## 6. Booking links (BOOK-HOST-1)
`/book?with=austin|bailey&quote=<id>` sets the owner and `host_pinned`, and links the quote. With `with=bailey`, only show slots inside Bailey's window and weekdays. No parameter = today's behaviour plus the plan above.

## 7. Agents
Expose `owner_staff_id`, `host_suggestion`, `host_score` and `host_reasons` wherever agents read consultations (Taskmaster's day list, agent quote context). Agents may propose a host in a note but never reassign; only Austin's tap (or `auto_apply`) moves a call.

## Guardrails
- No AI calls. No cron besides the one SQL job.
- Score and reasons are staff-only. Never in customer emails, the portal or PDFs.
- Don't touch pricing, Stripe, quote sends, Meet access settings, `default_guests`, or BOOK-BUFFER-1's overlap rules.

## Tests
Use the real Tue 3 Nov bookings, read-only:
- Donald Williams 16:20 (current_order, PP-2026-0882) → Bailey, "order status call".
- Norm Karel 20:05 → Austin, "after Bailey's hours".
- Budget 3 with 5 calls → the two lowest-scored calls inside her window go to Bailey.
- Pinned `with=austin` never moves.
- A kids-week Tuesday (10 Nov) sends sub-80 calls to Bailey.
- Approve-all moves owners and notifies Bailey exactly once; "Take it back" restores the owner.
- The strip renders at 1440 px and 390 px.
- Run the full build and fix until it passes.

## Report
Migration name, function names, the computed plan for Tue 3 Nov and Wed 4 Nov (live data, not applied), screenshots, test results.

## Rollback
Drop the cron job and the trigger hook. The columns are additive. Owners only changed where someone tapped; to undo, set `owner_staff_id` back to Austin for rows with `host_decided_at` set.
