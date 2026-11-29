# Override · 18 Nov 2026 · Bailey availability 19 Nov – 1 Dec + Thanksgiving closing

Austin, Cowork chat 18 Nov ~15:15 UTC: plan tasks and calls around Bailey's schedule; when she's unavailable, Austin takes the call. Probably closed Thu or Fri next week.

## Bailey's schedule (her message 18 Nov 16:12 Berlin)
| Day | Bailey | Calls go to |
|---|---|---|
| Thu 19 Nov (Lisbon) | 09:00–11:00, 11:30–13:30, 14:30 onward. Appointments 11:00–11:30 and 13:30–14:30 Lisbon (12:00–12:30 and 14:30–15:30 Berlin) | Bailey, except Austin during those two windows |
| Fri 20 Nov (Lisbon) | All day | Bailey |
| Mon 23 Nov | Flying to Chicago, lands ~17:00 CT (00:00 Berlin) | **Austin** |
| Tue 24 Nov (Chicago, CT = Berlin −7) | All day | Bailey (US calls fit her day) |
| Wed 25 Nov | Thanksgiving eve, laptop only, no calls promised | **Austin**; Bailey async only |
| Thu 26 Nov | Off (Thanksgiving) | **Closed** |
| Fri 27 Nov | Driving back (~5 h), laptop maybe | **Closed** (also Austin's wedding day) |
| Mon 30 Nov | Flying back to Lisbon | **Austin** |
| Tue 1 Dec | Lands Lisbon AM; afternoon only | Austin AM, Bailey PM |

## Done in the system (Cowork, 18 Nov)
- Booking calendar blocked Thu 26 – Fri 27 Nov (`consultation_blocked_dates` 5d17d61a). Customers can't book those days.
- Christopher Dunn, Thu 19 Nov 14:10 Berlin phone call: pinned to Bailey (she's free 11:30–13:30 Lisbon).
- `consultation_settings.routing.bailey_schedule_overrides` holds the table above (data only; the host planner does not read it yet). Until it does, the morning host planner and Taskmaster follow this file: any booking in a Bailey-unavailable window gets pinned to Austin.
- Handy is closed Thu 26 + Fri 27 (Suzanne, 17 Nov); no hub shipping those days.

## Rules for agents
- Bailey's async work (proofs, thread replies, Studio) continues on her partial days (Wed 25, Fri 27), but nothing time-critical depends on her then.
- Bailey's Today-board lane: don't load call-dependent items on Mon 23, Wed 25, Thu 26, Fri 27, Mon 30. Route them to Austin or Francis.
- Pending Austin's decision: the customer-facing holiday notice (site banner + quote/order auto-replies + ship-date maths). Recommendation: closed Thu 26 – Fri 27 Nov, reopen Mon 30 Nov.
