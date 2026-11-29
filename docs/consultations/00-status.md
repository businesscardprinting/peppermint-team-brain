# Consultations — 00-status

Updated 2026-10-14 ~10:55 UTC (Austin chat: "no calls today/tomorrow/Friday, is booking broken?").

## Health check 2026-10-14 (verdict: working)
- /book loads, slots show for Thu 15 / Fri 16 and next week, form enables; availability rows and settings intact; no failed-booking alerts since 25 Sep.
- Live test booking (Austin approved) at 10:51 UTC: row + info@ event + Meet link created; cancelled via `customer-cancel` ~10:53 UTC (row `96b3f2be`, event removed). Bailey is on events automatically (`consultation_settings.default_guests`, edit "Bailey added to consultation" 13 Oct), so BOOK-BAILEY-1's core is effectively live; she received the test invite + cancel.
- The gap is demand, not a fault: last real booking Sat 10 Oct 15:41 UTC; /book visitors fell to ~2–3/day from 9 Oct while site traffic and quote requests stayed normal.
- Side ideas filed in `claude/command-center/inbox/2026-10-14-consult-booking-check.md` (gclid never captured on bookings, Beatriz still on /book, +44 phone default, React #418 on /book, a 48 h no-booking alert).

## Shipped
- Booking page creates Meet consultations on the info@ calendar (policy `claude/policies/customer-calls-hosted-by-info.md`).
- Default guest Bailey added to consultation events (13 Oct).
- CONSULT-1 portal recaps prompt: `claude/consultations/lovable-prompt-CONSULT-1-portal-recaps.md`.

## Pending
- **BOOK-BAILEY-1 remainder:** verify the rest of the original spec against what shipped 13 Oct (guest list hidden from customers, Meet "host must join first" off, backfill of upcoming events, recap staff logic). Prompt kept below; send only the missing parts.
- **Austin's call (money gate):** Workspace seat for Bailey (bailey@printpeppermint.com)? Default if silent: no seat.
- **Why /book visitors dropped from 9 Oct:** check where booking links live (quote emails, quote page, Quote Closer follow-ups, homepage CTA) and whether any lost the "book a call" link; check Google Ads changes the same week.

## Next step
Trace the /book entry points (quote page + quote/follow-up emails) for a missing booking CTA; then the gclid capture fix as a small Lovable job.

## Prompt: BOOK-BAILEY-1 (Lovable, BUILD only, no publish)

**Context:** Austin manually adds Bailey to every Google Meet consultation so she can launch it when he's not there. Make it automatic.

**Verify first and report:** how `book-consultation` / `book_consultation_for_customer` create, reschedule and cancel the info@ Calendar event (conferenceData, `sendUpdates`); the existing Meet REST `spaces.patch` call from CONSULT-1 §8; how staff identities are stored (so recap logic counts Bailey as staff).

**Build:**
1. Setting `consultation_default_cohosts` (list of emails, default `["baileykingdesign@gmail.com"]`), editable in admin settings.
2. On create and reschedule of a Meet consultation: add each address as an attendee. Set `guestsCanSeeOtherGuests = false` so customers don't see staff addresses. Keep the customer's current notification behaviour unchanged.
3. Meet space: make sure invited guests join without knocking and can start the call before the host (access type TRUSTED; "host must join first" off). If the Meet REST API can assign co-host to a guest, assign each default co-host; if not, skip and say so. Never fail a booking over a Meet API error: log `calendar_sync_error`.
4. Cancel removes the event as today. Phone consultations: no change.
5. Backfill upcoming Meet consultations (next 60 days): add the default co-hosts with `sendUpdates = none` (no email to customers).
6. Recap logic: default co-hosts count as staff (a Bailey + Austin-only meeting is internal, no recap).

**Acceptance:** a test booking shows Bailey on the event; the customer's invite hides the guest list; Bailey opens the Meet link with Austin absent and lands straight in the call; reschedule keeps her; a forced Meet API error still books. Run the full `bun run build` until it exits 0.

**Don't touch:** pricing, i18n, studio-next, `studio_brain`. Additive migrations only.
