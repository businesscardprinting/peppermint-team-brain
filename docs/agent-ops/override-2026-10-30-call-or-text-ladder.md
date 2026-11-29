# Override 30 Oct 2026 (Austin, Cowork "today list" chat): when email stalls, a person calls or texts

**Austin, 30 Oct:** "When quotes or orders get stuck or stalled, or we're waiting on some response from the client… we should have built into our process a point at which we call the customer or we send them a text message… That should be something that gets passed off to Francis or Bailey to just ping the customers, especially when it's an important or time-sensitive project… Otherwise, they're ultimately going to blame us if they didn't see their proof and then there was a week delay, and then we auto-approved it."

Context: email fails quietly (spam, buried inboxes, bounces). Until 30 Oct ~2,100 customer addresses were silently auto-blocked (see `override-2026-10-29-email-delivery-guard.md`). This rule sits on top of that one and on the Team V2 "24 h proof → personal reach" line in standing-overrides.

## The ladder (defaults set by Cowork from Austin's ask; Austin can change any number)
| Situation | Email (agents) | Text | Call | Owner |
|---|---|---|---|---|
| Proof waiting for approval | when posted + 12 h nudge | 24 h | 48 h, then every 2nd business day | Bailey |
| Proof/question on a job with a date ≤ 14 days out | when posted | 6 h | 12 h | Bailey |
| We need something to start/ship (address, phone, a pick, a file) | when asked + 24 h | 24 h | 48 h | Francis |
| Hot quote gone quiet ($1,000+, or customer engaged: replied, booked, asked questions) | normal follow-ups | business day 3 after their last message | business day 5; last "keep it open?" on day 10 | Bailey |
| Email bounced / blocked / "📭 Not emailed" | resend from info@ Gmail same hour | same day + ask them to add info@ to contacts | same day if time-sensitive | whoever sees it |
| Paid amendment or balance not showing | payment link | 24 h | 48 h | Francis |

## Rules
1. **No auto-approval, auto-release or auto-close while a customer question is open** until at least one text or call attempt is logged on the thread.
2. Texts and calls only 09:00–19:00 in the customer's time zone, Mon–Sat. (Email keeps the no-quiet-hours rule.)
3. Log every attempt as an internal note: `📞 Called, voicemail …` / `💬 Texted …` + one line. Agents read it and stop nudging that step.
4. Max two texts per customer per week; stop for anyone on hold, busy, or who asked not to be texted.
5. No phone on file → agents look up Stripe billing phone, quote form, email signature, company website (Firecrawl) before giving up, and put the number on the Needs-you item.
6. Texts come from a named person (Bailey/Francis), one line on what we need, firewall applies (no vendors, costs, production location).
7. Agents raise the step as a Needs-you / Taskmaster task for Francis or Bailey with the customer's phone and a ready-to-send text. Calls stay human for now.

## Not built yet (next steps, need Austin's go)
- **Detection flag** "needs a human voice" in the stall watchdog + Quote Closer, using the timers above (server-side SQL in Lovable, no tokens).
- **Sending texts** needs Twilio: Google Voice can only reply to a text the customer started. Only 16 of ~10,834 customer profiles have `sms_opt_in`; add opt-in wording at checkout and on the quote form first (consent wording to be checked; not legal advice).
- **Daily "Today" list** as an admin page in Lovable (live, zero token cost). Stop-gap alternative: a morning Claude run republishing the checklist artifact, ~$1/day on Sonnet (~$20–25/month), ~5× on Opus. Not scheduled.
- Optional later: voice agent for simple status calls (Austin open to automated status calls; test on low-stakes proofs).

## First applied
30 Oct 2026: checklist artifact "Peppermint Today · 30 Oct" (https://claude.ai/artifact/4BeKJWM7TPAXkep8jRRMrZ), Bailey items B4, B7–B21 and Francis F11–F12 follow this ladder.

Fold into standing-overrides.md at the next board run.
