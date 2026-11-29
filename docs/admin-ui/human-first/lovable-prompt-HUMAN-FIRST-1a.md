# HUMAN-FIRST-1a · The admin ticket page shows both sides of the conversation

BUILD only, do NOT publish. Admin front end + one additive migration (two SQL functions). No table changes, no cron, no AI calls, $0 run cost. A NEW job, not a follow-up.

## Why (Bailey, 22 Oct)
"On a support ticket I can see what they send us, but I can't see what we replied."

Audit of the live code and DB (22 Oct):
- The admin ticket thread reads only `support_messages` (`useTicket()` in `src/hooks/useTickets.ts:131-198`, rendered in `src/pages/admin/TicketDetail.tsx:530-587`).
- Our replies are written elsewhere:
  - Agents post on the linked quote (`quote_messages`) or order (`order_messages`).
  - A converted ticket continues on its quote.
  - Of 614 recent customer tickets, 5 show a reply on the ticket and 59 have replies only on a linked quote/order.
- Bubbles are styled "is this me" (`TicketDetail.tsx:531`), so for Bailey every teammate or agent reply looks like an inbound customer email.
- `fetchExtras` (`TicketDetail.tsx:155-158`) reads `user_roles`, whose RLS lets non-admins read only their own row. Bailey's assignee list and staff name map are empty.

## Hard constraints
- **Admin only.** `useTicket()` is also used by the customer portal (`src/pages/dashboard/SupportDetail.tsx:39`). Do NOT change `useTicket()` or anything the portal renders. Build a new admin-only hook.
- **No change to what customers receive.** The ticket composer keeps sending exactly as today.

## 1. SQL (additive migration)
- `staff_directory()`:
  - SECURITY DEFINER, `stable`, executable only when `is_staff()`.
  - Returns `user_id, display_name, role` for staff users only. No emails, no other data.
- `admin_ticket_timeline(p_ticket_id uuid)`:
  - SECURITY INVOKER, so existing RLS still applies to every row.
  - Raise unless `is_staff()`.
  - Returns rows from:
    - `support_messages` for the ticket;
    - `quote_messages` for `support_tickets.converted_to_quote_id` (set when `solved_reason = 'converted'`; see `drizzle/migrations/0361_inbox_answer_guard_1.sql:166`), plus any quote linked in `ticket_associations` (check its real column names);
    - `order_messages` for `support_tickets.linked_order_id` and any order in `ticket_associations`. (`converted_to_order_id` is never set today; include it anyway.)
  - Columns:
    - `id`, `origin` ('ticket' | 'quote' | 'order'), `origin_ref` (QR-/PP- number or null), `origin_id`;
    - `created_at`, the body/html fields, attachments;
    - `sender_id`, `sender_name`, `sender_email`;
    - `msg_source` (the existing `support_messages.source` value: email, sms_out etc.; null for other tables);
    - `is_internal`, `automation`, `direction`.
  - **Name the new column `origin`, not `source`**: `support_messages.source` already exists and `TicketDetail.tsx:554,577-578` uses it for the email view, "via email" and the Text tag.
  - `direction`:
    - `internal` when `is_internal`;
    - `outbound_agent` when `automation LIKE 'agent:%'`, or the internal/outbound body starts with 🤖;
    - `outbound_staff` when `_agent_is_staff(sender_id)` (the existing definer helper, which works for every staff role; don't read `user_roles` directly) or `sender_email` ends with `@printpeppermint.com`;
    - `inbound` otherwise.
  - De-duplicate conversion copies (`convertTicketToQuote.server.ts` copies ticket messages into `quote_messages`): skip a quote row whose body matches a ticket row and was created at or after that ticket row, within the conversion window (the ticket's `solved_at` when `solved_reason = 'converted'`, ±10 minutes).

## 2. Admin hook + rendering
- New `useAdminTicketTimeline(ticketId)` in `src/hooks/useAdminTicketTimeline.ts`:
  - Calls the function.
  - Subscribes to realtime INSERTs on `support_messages` for the ticket, and on `quote_messages` / `order_messages` for the linked ids.
- `TicketDetail.tsx` uses it for the thread. Keep `useTicket()` for everything else on the page.
- Rendering by `direction`, never by "is this me":

| direction | Placement and style |
|---|---|
| inbound | left, neutral grey |
| outbound_staff | right, dark, with the sender's name |
| outbound_agent | right, light indigo, an "Agent" tag and the agent name (from `automation`, e.g. `agent:quote-closer` → "Quote Closer"; else "Agent") |
| internal | full-width amber note |

- Rows with `origin` quote/order:
  - get a small chip "on QR-2026-1154" linking to that record;
  - are read-only here: no delete-note button (`DeleteInternalNoteButton` targets `support_messages`), no `MessageAIInsight`. Those controls stay on ticket rows only.
- Internal notes from the linked quote/order are collapsed by default into one line, "21 internal notes · show". Ticket-level internal notes stay visible.
- Sender fallback:
  - inbound with no name → the ticket's customer name/email;
  - an outbound or system row is never labelled "Customer".
- If the ticket was converted or has a linked quote/order, show one line under the header: "This conversation continues on QR-…. Their replies there show here too." Add a button **Reply on QR-…** that opens that record's page at its composer. Do NOT reroute the ticket composer.
- Staff names: replace the `user_roles` read in `fetchExtras` with `staff_directory()` for the assignee list and the name map.

## Don't touch
Customer portal (`src/pages/dashboard/*`) and `useTicket()`, send paths, `send-support-message`, quote/order pages, pricing, Stripe, publish, the admin sidebar.

## Tests + reply
- Tests:
  - direction classification (all 4, including a Bailey-viewer case where a teammate's reply is `outbound_staff`);
  - `origin` doesn't collide with `msg_source`;
  - conversion de-dup;
  - linked-order rows appear;
  - quote rows have no delete/insight controls;
  - the portal `SupportDetail` output is unchanged (snapshot);
  - `staff_directory()` returns no emails and refuses non-staff.
- Smoke (read only): render ST-261016-096 and ST-261013-183. Report the inbound / staff / agent / internal counts shown.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, migration name, tests, smoke counts, a one-line rollback.
