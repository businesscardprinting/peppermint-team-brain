# Quote follow-ups: status

Updated 2026-10-08 ~21:00 UTC (Cowork, Austin chat: reply sweep).

## Reply sweep, 8 Oct evening
- Read-only sweep of all open quotes with a customer reply in the last 30 days (84) plus Google Voice texts. Nothing sent. Austin's action list (call/text today, his decisions, nudges, housekeeping, Sep stragglers): `claude/quote-autopilot/reply-sweep-2026-10-08.md`.
- **Gaps found (side ideas, also for IDEAS-INBOX):** (1) inbound Google Voice texts linked to a quote raise no "needs reply" (1192 ready-to-buy $595 sat 5 days; 1217, 1166 too); (2) dated promises ("photos early next week", "numbers by Monday") have no timer (1154 slipped); (3) Needs-you defaults that should send a customer note can lapse silently (1080, 16:00 UTC). Fix candidates: sms row in `customer_conversations` with a quote_id wakes the responder / posts Needs you; autopilot writes a promise-timer note whenever it commits to a date; Needs-you default watchdog.

## Shipped today
- **Follow-up ladder v3.2** (`claude/quote-autopilot/followup-ladder-v3.md`, canonical): touch #3 (~3.5 d, after two unanswered thread nudges) now goes as a plain personal email from the info@ Gmail inbox via Composio, subject carries the QR number so replies thread onto the quote. #4 stays on the thread and first checks the Gmail thread for a reply. Fallback to the thread if Gmail fails. Takes effect on the next hourly Quote Autopilot run (its prompt already reads this doc). `due_followups.sql` needed no change (`🤖 Follow-up #3 sent · msg=gmail:…` matches its pattern).
- **§3c for humans (Bailey's question):** post in the quote composer to take a thread (stops the bot sequence); internal notes to steer without stopping it; `🤖 Follow-up: GMAIL-ASK · <line>` to have the next run send a direct Gmail email from info@.

## Deliverability check (read-only)
- Root DMARC `_dmarc.printpeppermint.com` = `p=none; rua=mailto:info@printpeppermint.com` (monitor only). The Oct 2 inbox audit's DNS to-dos (DMARC on the `mail.` sending subdomain + rua, remove stale DKIM selectors mailjet/mail/k2/k3, TLS-RPT, Resend bounce webhook) are not confirmed done. Those are the real fix for site mail landing in junk; Gmail #3 is the workaround.

## Pending
1. **Native engine can't own #3 yet** (app mail is Resend). Needs an info@ Apps Script mail relay (same pattern as GV-RELAY-1) before `followups_owner` flips to native. Spec sketch in ladder §6.
2. **Bailey's tools:** GV-RELAY-1 Apps Script step (Austin, ~3 min) unlocks "Send text" from tickets; her own Workspace Business Standard + Voice Standard ring group on the 214 number (decided 3 Oct, not done; money gate).
3. **Composer toggle "Send as direct email"** for staff (Lovable job, after the relay exists), replacing the GMAIL-ASK note.
4. Email DNS clean-up above (infra: exact records + rollback before touching).
5. Austin's call/text list from the 8 Oct sweep (see doc above).

## Next step
Watch the first Gmail #3 sends in the Quote Autopilot run reports (look for `variant=3G`); confirm replies thread onto the quote. Austin works the sweep's "call or text today" list; Quote inbox cleanup lane takes the September stragglers.
