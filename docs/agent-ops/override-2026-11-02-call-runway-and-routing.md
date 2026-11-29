# Override 2 Nov 2026 (Austin, Cowork): 15-minute runway between calls; Austin closes the big ones, Bailey takes the rest when his day is full

Austin, after a 7-call Monday: "I had to cut at least two or three of them off kind of prematurely… maybe we can build in a little bit more padding in between calls. Even an extra 5 or 10 minutes… I really hate to get in the middle of a creative conversation and then have to rush the person off the call, making them seem unimportant."

"I'm the best closer that we got, so it's good for me to hit as many of those calls as I can, especially on the big orders… There may be days where, to balance out my day and prioritize my time and energy, it'll make sense to funnel off some of the less important leads to Bailey."

Board run: fold into the top of `standing-overrides.md`.

## Rule
1. **Runway.** Consultations stay 20 minutes on the booking page, with **15 minutes of runway** after each one (`consultation_settings.buffer_minutes = 15`, up from 5). Nothing may be booked inside another call's runway, whether by the booking page, a reschedule, staff or an agent. Reading taken: Austin said "5 or 10 extra", so 10 extra on top of the existing 5. The cost is about 14 bookable slots a day instead of 19, which is still double the busiest day so far.
2. **Until BOOK-BUFFER-1 is live, do not raise the buffer.** Today's conflict checks only match exact start times, so a new grid would overlap calls already booked on the old one.
3. **Agents booking or proposing times by hand** (Closer, Taskmaster, Cowork) leave at least 15 minutes between the end of one call and the start of the next on the same host's day.
4. **Who hosts.** Austin keeps the high-value calls: big deals, known or fast-growing brands, trade or agency potential, VIPs, anyone who asks for him. Bailey is the default for order-status calls, small or vague first calls, and kids-week Tuesdays, inside her hours (about 13:00–18:30 Berlin). On busy days the lowest-scored calls are suggested to Bailey until Austin is back at his daily budget (6, his to change).
5. **Nothing moves silently.** Agents suggest; Austin taps. Until CALL-ROUTE-1 ships, a suggestion is a Needs-you card (or a line in chat) naming the call and the reason; the move happens only after his yes.
6. **The customer is never made to feel less important.** A call that moves to Bailey keeps its time, and the reminder names the host. Bailey gets the full call card before the call.

## Builds
- `claude/consultations/lovable-prompt-BOOK-BUFFER-1.md`: the overlap guard everywhere a time is booked. After it is verified, Cowork sets `buffer_minutes = 15`.
- `claude/consultations/lovable-prompt-CALL-ROUTE-1.md`: per-call host score, a daily call plan, a one-tap approve card, Bailey notification, and `/book?with=austin|bailey`. $0, no AI.
- Both are queued for the Tue 3 Nov 06–12 UTC window (edge function and migration).

## Rollback
`update consultation_settings set buffer_minutes = 5;` Revert either build's commit.
