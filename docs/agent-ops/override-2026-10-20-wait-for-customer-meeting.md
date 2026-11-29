# Override 2026-10-20: a customer waiting on their own meeting is not a stale lead

**Austin, 20 Oct 2026** (on Kast, QR-2026-0540, Pablo Galimany): "There's no need to start a closing sequence just yet because the lead hasn't really gone stale yet. It's just waiting for the designer to do his legwork with the client ... If we don't hear from him by Thursday, or maybe by Friday, then we probably should drop him a ping: hey man, how'd the meeting go with the client?"

## Rule (Quote Closer, Quote Autopilot, Reply Responder)
1. When a customer says they're taking the quote to a client, partner or internal team, or waiting on samples, and gives a date, the lead is **waiting, not stale**. No follow-up ladder, no closing moves, no discount.
2. Post the internal note `🤖 Follow-up: HOLD until <their date + 2 days, 14:00 UTC> · <why>`. With no date, hold 3 business days from their message.
3. If nothing comes back by then, send **one** short check-in in Austin's voice (15–40 words): how did the meeting go, any questions or changes from the client? Mention a sample kit that still hasn't arrived. Then the normal ladder resumes from where it was.
4. If the deal is Austin's (an "Austin owns this" note), the check-in still goes out only when Austin has said so for that quote; otherwise it's an Ask with the check-in drafted.

## Asks in Needs you
- An Ask whose deadline has passed and whose default already happened is **stale**. Mark it `superseded` with a one-line `human_note` on the next run. Never leave it pending: it shows on the quote as "wants approval" and Austin can't tell what it's for.

## Applied today
- Kast ask `253c6f50` (14 Oct, "short thank-you plus neon photos", deadline 16 Oct) set to `superseded`.
- QR-2026-0540: internal HOLD note until Fri 23 Oct 14:00 UTC, and `agent_inbox_notes` `c6cc7fe6` to quote-closer. Austin authorized the one Friday check-in for this quote.
- Closer card updated (§5 row "Waiting on their side", §8 stale asks).
