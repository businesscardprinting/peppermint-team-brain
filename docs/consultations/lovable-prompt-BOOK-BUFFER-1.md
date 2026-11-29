# BOOK-BUFFER-1 · Real breathing room between consultations (Lovable, BUILD only, no publish)

Written Mon 2 Nov 2026 ~20:30 UTC (Cowork, Austin chat: "build in a little more padding between calls, even an extra 5 or 10 minutes"). Send in the 06–12 UTC window (edge-function change). Owner: consultations lane (`claude/consultations/00-status.md`).

## Why
On 2 Nov Austin had to cut two or three creative calls short to make the next one. Settings say 20-minute calls plus a 5-minute buffer, but the buffer only spaces the slot grid. Every conflict check in `book-consultation` matches the **exact start time** only, so an off-grid reschedule (19:45, between the 19:40 and 20:05 grid slots) went straight through. That also means we can't simply raise the buffer: a new grid would offer slots that overlap calls already booked on the old grid.

## Build (edge function `supabase/functions/book-consultation/index.ts`, no migration)
1. **One overlap helper**, e.g. `isSlotFree(date, time, durationMin, excludeId?)`:
   - load that date's consultations with status `confirmed` or `rescheduled` (see `override-2026-11-02-rescheduled-calls-are-live`: both are live calls);
   - a candidate start S is free only if, for every booking B, `S >= B.end + buffer` or `S + duration + buffer <= B.start` (use each booking's own `duration_minutes`; `buffer = consultation_settings.buffer_minutes`).
2. **Use it everywhere a time gets booked or offered:**
   - `get-slots` (replace the exact-time `bookedTimes` Set);
   - `get-available-dates` (a date with no free slot is not available);
   - `book` (the race-condition re-check);
   - `book_consultation_for_customer` (staff booking): same check, but staff may pass `allowOverlap: true`; then book and log one `operational_alerts` row "tight booking";
   - `send-reschedule-request` (propose_time), `confirm-reschedule`, `reschedule` (staff), `customer-modify`.
   - Keep the existing 409 messages word for word.
3. **Slot grid** stays `window start + k × (duration + buffer)`, then drop any grid slot that fails the helper.
4. **Admin, consultations list/day view:** flag pairs of booked calls whose gap is smaller than the current buffer ("Tight: 5 min before the next call"). These are bookings made under the old rule. Read-only, no data change.
5. **Admin availability page** (`/admin/consultations/availability`): make sure slot length and buffer are visible and editable, with helper text: "Runway after each call. 15 = a 20-minute call plus 15 minutes before the next one can start."

## Do not change
- The value of `buffer_minutes` (Cowork sets it to 15 after this build is verified), slot length (20), availability hours, blocked dates.
- Customer email copy, calendar sync, Meet settings, `default_guests`, `staff_guest_overrides`, owner trigger `a00_consult_owner`.
- Pricing, i18n, studio-next, `studio_brain`.

## Acceptance (unit tests on the helper + one end-to-end check)
With buffer 15 and a 20-minute booking at 16:20:
- starts from 15:50 to 16:50 are blocked; 15:45 and 16:55 are free.
- An off-grid booking at 19:45 blocks the 35-minute grid slots 19:25 and 20:00; 20:35 is free.
- `confirm-reschedule` and `customer-modify` refuse a time inside another call's runway.
- With buffer 5 (today's value) the live slot list for Tue 3 Nov and Wed 4 Nov is unchanged except slots that overlap an off-grid booking. Report both lists before and after.
- Run the full build and fix until it passes.

## Report
Commit, the functions touched, test results, and the live `get-slots` output for 3 and 4 Nov at buffer 5 (read-only).

## Rollback
Revert the commit. If the buffer was already raised: `update consultation_settings set buffer_minutes = 5;`
