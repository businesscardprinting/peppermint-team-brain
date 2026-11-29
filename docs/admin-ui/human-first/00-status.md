# Human-first admin · 00-status

Owner: Cowork chat "Bailey call: admin interface, AI, human/agent handoffs" (22 Oct 2026). Rule: `claude/agent-ops/override-2026-10-22-human-first-admin.md`. Mockups (Design canvas, 6 artboards): https://claude.ai/artifact/7qf2NK1X6p7mTzViKHAwFJ

## Goal (Austin, 22 Oct)
Every admin screen lets a person or an agent see, in seconds:
1. what happened;
2. what's next and whose move it is;
3. which button moves it forward.

People and agents work the same quote, order or ticket like teammates. The team's admin shows daily work; the AI engine room is Austin's.

## Austin's verdicts (22 Oct, ~20:00 UTC)
- **Plan approved:** "human first admin, cleaning everything up… I think you can start implementing now." He will test as Bailey or as a test account.
- **The staff assistant is named "Bob."** BOB-1a/1b replace PICA-1a/1b.
- **Reply Responder off:**
  - It's a duplicate of the Quote Closer, still in shadow mode since 30 Sep.
  - It made 443 runs (~$15 a month) and sends 137 "🤖 Responder (shadow)" notes a week onto quote threads.
  - It has never sent anything to a customer.
  - Turned off by the Fri 06:02 UTC wake-up (`enabled=false`, `sms_enabled=false`).
- **Social queue:**
  - Posts must meet the current SEO/AEO + Peppermint brand-voice standard, otherwise pause.
  - The 71 old Pinterest pins from 11–12 Oct are held (`status = cc_hold_review`) by the Fri 06:02 wake-up, before the 13:07 poster run. Some are thin or read like internal notes, e.g. "The ref outlined cream envelopes in navy, green, red…".
  - The ~33 newer rows stay queued. These are case-study films and pins made since 14 Oct under the current lens; sampled ones (doublet AIR, RiFF RAFF) are on standard.
  - The social lane re-grades the held rows (see the inbox note).
- **Gmail threading: yes.** "Every incoming and outgoing reply threaded on every relevant ticket, quote, or order." → GMAIL-THREAD-1.

## Build queue
All BUILD only. Publish is Austin's. Sends happen on session wake-ups inside the 06:00–12:00 UTC window (wait=false, logged in that day's send log). The wake-ups need Austin's Mac to be on and the Claude desktop app open.

A separate reviewer agent checked the prompts against the code. Its fixes are in:
- an admin-only ticket hook (the portal reuses `useTicket`);
- no re-queue of stale money or vendor decisions;
- no touching of stall MAYDAYs;
- release through a definer RPC that resolves the trace steps.

| When (UTC) | Job | What |
|---|---|---|
| Fri 23 Oct 06:02 | data | Reply Responder off; hold 71 old pins for re-grade |
| Fri 23 Oct | HUMAN-FIRST-1a | Admin ticket thread shows both sides (quote/order replies, styled by direction); staff names fixed |
| Fri 23 Oct | GMAIL-THREAD-1 | info@ Gmail sync: every sent and received email stored on the right ticket/quote/order; linked records show each other's threads; unmatched list; 30-day backfill. Needs the Google Mail connector linked in Lovable |
| Fri 23 Oct | HUMAN-FIRST-1b | No Approve button for unhandled actions; honest toasts; "Needs Austin" instead of disabled buttons; staff clear "unopened files" holds after opening them |
| Fri 23 Oct | BOB-1a | Assistant named **Bob**; Go cards decided in code, each with a plain sentence and cost; Done / Need from you / Next; firewall check at composer insert |
| Mon 26 Oct 06:02 | HUMAN-FIRST-1c | Call alerts go only to the call's lead; "Calls today · Lead: X" in the email; "I'll take this one" |
| Mon 26 Oct | BOB-1b | Bob reads images, searches past jobs by customer/company (vendor info stripped), notify_teammate, search_calls, what_needs_me, live-chat context |
| Mon 26 Oct | HUMAN-FIRST-2a | Owner + lane on every Needs-you card, `cardText`, 7-day stale (not money / MAYDAY / customer-waiting) |
| Mon 26 Oct | HUMAN-FIRST-2b | Agents sign their notes; Agent log collapse |
| Tue 27 Oct 06:02 | HUMAN-FIRST-2c | My queue (`/admin/queue`) as the team landing page; one needs-you place; Agents for owner + admin; Parked menu |
| Tue 27 Oct | HUMAN-FIRST-3 | One page pattern: Next-step bar → one timeline → facts → More |

Wake-ups (session one-shots; cancel with delete_trigger):
- Fri `trig_01Pjo1HeCdubbeJHoNbc9s8d`
- Mon `trig_01ByRwhqGgzEqLT6qDSjLqgp`
- Tue `trig_019YNiq4U6CDFyburoku2Q5t`

To skip a job, add a line **HOLD: <job>** to this file.

Cost:
- Wake-ups: about $1–3 each, one-time.
- Lovable: about 10–20 credits per build, so roughly 110–170 credits for all 10 builds.
- Ongoing: the Gmail sync is a 10-minute job with no AI ($0 in tokens). Bob's image reading adds about 1–2¢ per attached image, inside the existing budgets.
- Turning off the Responder saves about $15 a month.

## Waiting on Austin
1. Publish each build after it lands, plus the still-unpublished ADMIN-NAV-2 and STAFF-TRAIN-1.
2. If GMAIL-THREAD-1 reports that the Gmail connector isn't linked: link Google Mail (info@) in Lovable → Connectors.
3. Test as Bailey once the builds are published.
4. Then the training guide: a screenshot walkthrough of the new screens for the team.

## Next step
The Fri 06:02 UTC wake-up runs the two data steps, then sends 1a → GMAIL-THREAD-1 → 1b → BOB-1a and logs them. Read each reply and update this file.
