# QUOTE-FULL-REQUEST-1 — the quote page always shows the customer's whole request, and nothing a customer sends gets stranded on a converted ticket

Build only. Front end + converter code + one small additive migration if needed. No prices, Stripe, AI calls, crons or publish.

## Why (evidence from the live DB, 20 Oct)
- QR-2026-1512 (Chris Fields, Construction Innovators NC): the "Initial submission" block on /admin/quotes/<id> ended at "Front Side: ~16pt Premium Uncoated Ult…". `quote_requests.description` was stored as the first **500 characters + "..."** (503 chars) of the ticket's first message (`support_messages`, 1,533 chars, ticket ST-261020-104), when the Inbox Agent auto-converted the ticket (`support_tickets.quote_suggestion_state = 'auto_converted'`).
- 112 of 179 ticket-converted quotes since April had this truncation. **Data is already fixed by SQL** (backup table `_bak_quote_desc_20261020`); do not re-truncate or overwrite them.
- Chris then posted again **on the ticket** 15 min after conversion: a note plus 3 files (.EPS artwork + 2 JPG). That never reached the quote, so staff quoted without seeing the artwork. 71 such stranded customer messages across 30 quotes were copied over by SQL today as internal notes (marked `<!-- sm:<support_message_id> -->`). Use that marker for idempotency.

## 1. Never truncate the stored request
- Find every code path that creates a `quote_requests` row from another source: ticket auto-convert (Inbox Agent / quote detect), manual "Convert to quote" on a ticket, chat conversation convert, email intake, reorder-from-ticket. Remove any `slice(0, 500)`/`substring`/`"..."`/`truncate` applied to the **stored** `description`. Store the customer's text verbatim.
- If the ticket has more than one customer message before conversion, store them all in order, separated by a thin divider with each message's timestamp.
- Copy attachments (`support_messages.file_urls`) from those messages onto the quote so they show in the quote's files/attachments area, same as uploads made on the quote itself.
- Keep any AI summary in its own field (it already lives in `support_tickets.quote_suggestion.summary`). It must never replace the customer's words.
- Truncation is allowed only at display time in list views (quote list rows, cards, notifications), never in the database.

## 2. "Initial submission" block on the admin quote page
- Show the complete request. No line clamp and no "…". Preserve line breaks, bullets and indentation (`whitespace-pre-wrap`, tab = indent). Readable body size, comfortable line length, good contrast in dark mode.
- Only for very long requests (over ~60 lines) start at about 30 lines with a soft fade and a "Show full request" button **inside** the block. Anything shorter is fully open with zero clicks.
- Under the text, one small muted line: "From ticket ST-xxxx · 20 Oct, 18:07" linking to the ticket, plus "Copy" (copies the plain text). It should be quiet and not compete with the request.
- Defensive fallback: if `source_ticket_id` is set and the ticket's first customer message is longer than `description`, render the ticket text instead. That way an older bad row can never show a cut-off request again.
- Same treatment anywhere else staff read the original request on a quote (the drawer/quick view, staff assistant context, the "View as customer" summary).

## 3. Customer messages posted on a ticket after it became a quote (or order)
- When a non-internal `support_messages` row is inserted on a ticket whose `converted_to_quote_id` (or `converted_to_order_id`) is set, mirror it into that quote's thread (`quote_messages`, or `order_messages` for orders) as a **customer** message with its `file_urls`, tagged "via ticket ST-xxxx". Make it idempotent on the support message id (reuse the `<!-- sm:<id> -->` marker or add a nullable `source_support_message_id` column with a unique index).
- After mirroring, the quote is the only place that answers. The converted ticket must not start its own reply timers, overdue alerts or responder runs (one voice per customer). The mirrored quote message triggers the normal quote reply flow exactly once.
- Customer side: on a converted ticket in the customer portal, show a clear banner at the top, "This request is now your quote QR-xxxx", with a button to open it. The reply box there should post straight into the quote thread, so customers stop writing into a dead ticket.

## Done when
- Converting a ticket with a 3,000-char message stores all 3,000 chars and copies its files; the quote page shows it fully open.
- A customer reply with files on a converted ticket shows up in the quote thread within seconds, with files, and only once.
- QR-2026-1512 shows Chris's whole spec, and his EPS/JPG files show in the thread.
- Tests for: no truncation on each convert path, the display fallback, mirror idempotency, and no ticket-side timers after conversion.

Run the full build and fix until it passes.
