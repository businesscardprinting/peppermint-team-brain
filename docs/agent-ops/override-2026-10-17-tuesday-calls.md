# Override 2026-10-17 (Austin, Cowork): block every SECOND Tuesday for calls, not every Tuesday; Bailey covers calls 25 Oct – 1 Nov

"I had previously blocked Tuesdays on my calendar for calls. I don't want to do that. I need to be blocking every second Tuesday. The reason I did that is that when my kids come, I don't get flooded with calls. Go ahead and turn that off for this coming Tuesday… make the calendar open for calls and appointments this coming Tuesday, the 20th of October."

"While I'm in Turkey, I'd like Bailey to handle pretty much all the calls unless it's a super-duper important, urgent, or high-profile client. She can let me know."

Board run: fold this into the top of `standing-overrides.md`.

## Rule
1. Tuesdays are bookable like Mon/Wed/Thu/Fri (13:00–21:00 Berlin). Only kids-week Tuesdays are blocked.
2. Kids-week Tuesdays follow the "Austin kids" rotation on the shared family calendar (biweekly Tuesday handover: 13 Oct, 27 Oct, 10 Nov, …). Tue 20 Oct is open.
3. Agents proposing call times for Austin skip blocked Tuesdays; never propose one.
4. **25 Oct – 1 Nov (Austin travelling, back Mon 2 Nov): Bailey takes every call** (Meet consultations and phone appointments). Agents proposing calls that week propose Bailey, not Austin. Austin is pulled in only for: high-profile clients (well-known brand, celebrity, influencer, big company), genuinely urgent or unusually big orders, MAYDAY (anger, chargeback, legal), or a client who insists on Austin. Bailey flags those to him by text/WhatsApp; agents send them to Needs you as usual. Expect slower replies from Austin that week.

## Done 17 Oct ~20:05–20:20 UTC
- `consultation_availability` Tuesday row `c65e8f1a` set `is_active = true`.
- `consultation_blocked_dates`: every 14 days from 27 Oct 2026 to 30 Mar 2027 (27 Oct, 10 Nov, 24 Nov, 8 Dec, 22 Dec, 5 Jan, 19 Jan, 2 Feb, 16 Feb, 2 Mar, 16 Mar, 30 Mar), reason "Kids week Tuesday".
- Rollback: set the Tuesday row inactive again; delete those blocked_date rows by reason.
- Bailey emailed from info@ (Gmail `1a14b81b7e033925`, to baileykingdesign@gmail.com): covering calls 25 Oct – 1 Nov, the escalation list above, Meet fallback (if the Meet waits for the host, WhatsApp-call the client and tell Austin), note on the quote after each call. No consultations booked that week as of 17 Oct 20:15 UTC.

## Watch
- If the custody schedule changes (Austin wants 7/7 or 14/14), re-derive the blocked Tuesdays. Extend the series before 30 Mar 2027.
- Booking hours run to 21:00 Berlin (20:00 Lisbon), past Bailey's usual ~16–18:00 Lisbon finish. If late slots get booked that week, check she can take them.
- BOOK-BAILEY-1 remainder (Meet "host must join first" off) is still unverified; if Bailey can't open a Meet without info@, that's the first fix.
