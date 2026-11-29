# Staff Quote Desk ("New AI quote") · 00-status

Owner: Cowork (Austin chat, 14 Oct 2026). Asked for by Bailey ("can the AI quote from within our system? if I add specs?") after staff lost Google/Gemini.

## Design
- One button **New AI quote** on /admin/quotes (also on customer profiles): customer (search or new), "What do they want?" brief, files, and one choice:
  - **Let me see it first** (default): AI builds quote + renders, staff reviews; it sends itself 2 h after it's ready unless held.
  - **Send it for me**: AI sends as soon as ready.
  - **Price check only**: numbers + renders for staff, customer gets nothing.
- Built by the existing Quote Autopilot, so same pricing brain, renders, voice and firewall as every web quote. No new cron, no new AI calls in Lovable.
- Agent rules: `playbook.md` (this folder).

## Shipped
- 14 Oct ~09:15 UTC: STAFF-QUOTE-1 sent (`umsg_01m4wtehmke3qt42tynada6pz5`). **Built** (commit 765c61e, 19.8 cr): drawer, status pills, "My AI requests" filter + sidebar count, AI draft card (Send now / Edit message / Change price / Hold / Resume), Needs-you label "Staff review · first name", in-app notification, RPCs `staff_create_ai_quote` + `staff_ai_quote_set_mode`, view `quote_staff_request_v`, Ops Bus `quote.staff_draft_ready`. Migrations 0483/0484 live.
- 14 Oct 11:38 UTC: DB gate updated (`agent_gate_quote_autopilot()` + `agent_gate()`), tested (returns `staff_review_due: 0`, no errors). Inbox notes: quote-autopilot `6389db71`, quote-closer `6a3a3d2d`.
- 14 Oct 11:40 UTC: STAFF-QUOTE-1b sent (`umsg_01m4x3afhaezqryk7sms6m9ymh`, commit ee32ac99): brief moved staff-only + test; pill "Usually within the hour".
- 15 Oct ~11:45 UTC: verified live (deploy `mv9ckyvq`): drawer + AI draft card in the live bundle; Bailey's account is staff. **This check only covered permissions, not a real insert; see the incident below.**
- 15 Oct ~11:50 UTC: how-to emailed to Bailey (info@ → baileykingdesign@gmail.com, cc austinterrill@gmail.com; thread `1a13f66464e27b7c`).

## Incident · 15 Oct ~14:29 UTC · create fails for everyone
- Bailey's first try: toast `new row for relation "quote_messages" violates check constraint "quote_messages_source_check"`.
- Cause (not load, not the live dev work): 1b's `staff_create_ai_quote` inserts the internal staff-brief note with `source='staff-desk'`; `quote_messages_source_check` allows only portal, email, system, ticket_import, collaborator, choice_link, feedback. The RPC rolls back, so no staff AI quote has ever saved (`quote_origin='staff'` = 0). The toast never reached `client_issues`.
- Direct one-line DB hotfix (`'staff-desk'` → `'portal'` on that insert) was refused by this chat's permission check.
- ~14:40 UTC: STAFF-QUOTE-FIX-1 sent to Lovable (`umsg_01m4zwbc7ketht9sgjj1zrtz4w`, BUILD, wait=false): migration with the fix, sweep all quote/order message inserts for disallowed source values, regression test, human toast + client_issues log. Queued behind PLAN-1 (running), PLAN-2, PLAN-3. DB part is live on save; toast needs publish.
- ~14:42 UTC: Bailey told in thread `1a13f66464e27b7c` (msg `1a13fc5e956b0c00`): our bug, nothing saved or sent, we'll write when it's fixed, don't retry until then.
- LESSON: "verified live" for a write path means running the RPC once (inside a rolled-back test), not checking role and bundle.

## Pending
1. STAFF-QUOTE-FIX-1 lands → confirm with `select pg_get_functiondef('public.staff_create_ai_quote(jsonb)'::regprocedure)` (no `'staff-desk'` on the quote_messages insert) → email Bailey in thread `1a13f66464e27b7c` "fixed, try again". Faster path if Austin OKs it: the one-line direct DB hotfix above (seconds, rollback = swap back).
2. Bailey's first real test + feedback.
3. **Timing mismatch:** pill says "Usually within the hour" but the Quote Autopilot runs every ~2 h or less. Fix: fire the Autopilot on a staff request (wake gate / AGENT-WAKE-2) or change the pill copy.
4. Not built: real screenshots (agents' built-in browser is signed in as a customer), "Send it for me" copy email, product dropdown.
5. Mirror `agent-gate-functions.md` with the new gate text at the next gate edit (DB is current).

## Next step
Item 1, then watch for Bailey's first `quote_origin='staff'` row; if it sits in "Queued for AI" past the next Autopilot pass, fire the Autopilot once by hand.
