# GMAIL-THREAD-1 · Every email in and out of info@ lands on the right ticket, quote or order

BUILD only, do NOT publish. Code + one additive migration + one new 10-minute sync (no AI, $0 per run). A NEW job. Run after HUMAN-FIRST-1a (it reuses `admin_ticket_timeline`).

## Why (Austin, 22 Oct)
"Yes, please save the Gmail replies onto the tickets. We need every incoming and outgoing reply threaded on every relevant ticket, quote, or order, so we humans have the whole context and can follow the whole sequence of events."

Today:
- Replies Austin (and agents using Gmail) send from info@ are never stored in the admin. The inbound handler only sees forwarded *received* mail, and mail from our own domain is dropped or filed as system (`supabase/functions/inbound-email-handler/index.ts` ~1067-1104, 1557-1570).
- 513 recent tickets sit in "new" with no recorded reply, though many were answered from Gmail.
- A Gmail client already exists, unused: `src/lib/support/gmailMirror.server.ts`. It calls Lovable's Google Mail connector gateway with `GOOGLE_MAIL_API_KEY`. `agent_settings.gmail_mirror_enabled` is false and the mirror has never run.

## 0. Connection check first
Reuse the `gmail()` helper pattern from `gmailMirror.server.ts`. If `GOOGLE_MAIL_API_KEY` isn't set or `/users/me/profile` fails, build everything anyway and say clearly in your reply that Austin must link the Google Mail connector for info@printpeppermint.com in Lovable. Do not ask for credentials in chat.

## 1. Migration (additive)
- `email_sync_state (mailbox text primary key, history_id text, last_run_at timestamptz, last_error text)`.
- On `support_messages`, `quote_messages` and `order_messages`, add if missing: `gmail_message_id text`, `gmail_thread_id text`, `rfc_message_id text`. Add a partial unique index on `gmail_message_id` per table, so a message is never stored twice in the same table.
- `email_unmatched (id, gmail_message_id unique, direction, from_email, to_emails, subject, snippet, sent_at, gmail_thread_id, created_at, resolved_at, resolved_to_type, resolved_to_id)`. Staff read; owner and admin update.

## 2. Sync job `email-sync` (server route + 10-minute cron)
- Mailbox: info@printpeppermint.com (the connector's account).
- Uses the Gmail history API from `history_id`. On the first run, backfill the last 30 days with `messages.list` (`in:sent OR in:inbox`, newer_than:30d).
- For each message, work out the **direction**:
  - `outbound` when From is @printpeppermint.com;
  - `inbound` otherwise.
- **Skip** newsletters, notifications and our own automated sends that are already stored. A message is already stored when its RFC Message-ID or Gmail id matches an existing row, including rows written by `send-support-message` and the quote/order senders.
- **Match** to records, first hit wins, and record every hit:
  1. In-Reply-To / References header → any stored `rfc_message_id`.
  2. Gmail thread id → any stored `gmail_thread_id`, or a quote note containing `thread=gmail:<id>`.
  3. Subject tokens: QR-2026-####, PP-2026-####, ST-######.
  4. Customer email (the other party), in this order:
     - their open quote (customer's last activity within 60 days);
     - else their open order;
     - else their open ticket.
- **Write** one row on the primary record's thread table, with:
  - `source = 'gmail'`, `is_internal = false`;
  - sender: the staff user for outbound (map the From address to a staff user if possible, else the owner user), the customer for inbound;
  - the HTML/text body, with quoted history stripped using the existing quote-stripping helper the inbound handler uses;
  - attachments saved to the record's attachment bucket (cap 25 MB each; larger ones listed as a link-less note "attachment too large: name.pdf");
  - `gmail_message_id`, `gmail_thread_id`, `rfc_message_id`.
  - **Never send anything.** These rows are records only. No notifications to customers, no follow-up timers reset by *inbound* rows the system already handled.
- **Link, don't copy:** when one message relates to several records (a ticket converted to a quote, an order made from a quote), store it once on the primary record. Every related record shows it through the timelines:
  - `admin_ticket_timeline` already unions linked quote/order threads;
  - make sure the quote and order pages also show their linked ticket's messages and, for an order, its source quote's thread (read-only, with an "on QR-…" chip). If HUMAN-FIRST-3's `RecordTimeline` isn't built yet, add a compact "Earlier conversation" section to OrderDetail and QuoteDetail that reads the same union.
- **Ticket status:** an outbound Gmail reply on a ticket makes exactly the status change that a staff reply from the admin ticket page makes today (reuse that code path; don't invent a status). An inbound reply reopens the ticket as today.
- **Unmatched** messages go to `email_unmatched`. On the Tickets page, add an "Unmatched email · N" chip for owner and admin with **Attach to…** (pick a quote, order or ticket) and **Ignore**.

## 3. Safety
- Firewall: these are records of real emails, so store them as sent. Mark vendor emails (From/To on a vendor domain from the vendors table) `is_internal = true` on orders, so they never show in the customer portal.
- Customer portal: inbound/outbound customer rows may show in the portal thread, as today's quote and order messages do. Internal rows never do.
- No AI calls. Gmail API quota: at most 200 message GETs per run.
- Log each run to `email_sync_state`; on errors, keep the history_id and retry next run.

## 4. Settings
- `agent_settings.email_sync_enabled` (default true once the connection works). Turning it off stops the cron work immediately.

## Don't touch
`send-support-message` and the quote/order send paths, the existing inbound forwarding handler (keep it; de-dupe against it), pricing, Stripe, publish, the sidebar.

## Tests + reply
- Tests:
  - direction detection;
  - matching order (headers → thread → subject token → customer email);
  - de-dupe against rows the app sent itself;
  - a converted ticket's Gmail reply shows on the ticket and on its quote;
  - vendor mail stored as internal;
  - ticket status moves to replied;
  - unmatched path;
  - no customer notification fired.
- Report:
  - whether the connector is linked;
  - backfill counts (outbound / inbound / matched per table / unmatched);
  - how many "new" tickets changed status.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, migration, cron name, tests, the counts above, and a one-line rollback (turn off `email_sync_enabled`).
