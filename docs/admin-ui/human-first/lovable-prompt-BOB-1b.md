# BOB-1b · Bob sees screenshots, finds past jobs by customer, reads call notes, pings a teammate, answers "what needs me?"

BUILD only, do NOT publish. Code only. No cron. Cost note: attached images are sent to the model as images, which adds roughly 1–2 cents per image to that request. Budgets and caps are unchanged. Run after BOB-1a. A NEW job.

## Why (Austin, 22 Oct)
Austin's example of what the team should be able to say after a call: "I just had a call with Benjamin Miller, use the call notes, quote 32 pt vs 48 pt, find the exact paper we used on his sample, kick off the 2D proof and a render." Today Bob can't:
- read an attached screenshot (paths are passed instead of images, ~`engine.server.ts:812`);
- find an order by customer or company (`search_records` matches order numbers only, ~408);
- see specs (`get_record` strips quote specs to option names and prices, ~151);
- ping a teammate;
- search call notes;
- answer Francis's question from 21 Oct, "which orders need my attention?"

## 1. Images
Attached PNG/JPG/WebP, and page 1 of an attached PDF (rasterised), go to Claude as image content blocks. Keep the existing per-request file size cap; max 4 images per request.

## 2. Find past jobs and their specs
- `search_records(query)` also matches quotes and orders by customer name, email or company. It uses the service-role client as today, so join `orders`/`quote_requests` to `profiles` (and any company field) explicitly. Staff-only callers, as today.
- Return the 10 newest, each with: number, customer, company, date, status, and a one-line spec summary.
- `get_record` keeps specs: product, size, paper/stock name and weight, finishes, quantities.
  - **Strip** vendor names, vendor costs, margins and production locations from what the model sees. Use the existing firewall term list.

## 3. New tools (free, staff-internal only)
- **`notify_teammate(user, message, record?)`**
  - Sends through `notifyStaff()` in `src/lib/desk/notify.server.ts`.
  - When a record is open, also posts an internal note on it: "Bob (for Bailey): …".
  - Recipients: staff only, resolved by name from `staff_directory()` if HUMAN-FIRST-1a has landed, else the existing staff lookup. Refuse customers and vendors.
- **`search_calls(query | customer | record)`**
  - Searches `customer_conversations` call notes (Meet notes are ingested every 2 h by `code-jobs/notesIngest.server.ts`).
  - Returns headline, date and key facts. There is no attendees column; don't invent one.
  - If nothing matches and the call may be under 2 h old, say so and offer to ping Austin. Never guess.
- **`what_needs_me()`**
  - Lists the caller's open items from the same sources the attention sweep uses today (`src/lib/attention/sweep.server.ts`): their open action notifications, overdue items, and quotes where the customer's message is the last one.
  - Shows the 7 most urgent with customer @ company, what, and a link.
  - When HUMAN-FIRST-2's owner column exists, include Needs-you cards owned by the caller.

## 4. Live Chat context
On `/admin/live-chat` and `/admin/live-chat/$id`, pass the open chat as context: visitor name, email, last 10 messages.
- **Wrap all visitor text with `wrapUntrusted`.** It is customer input and must never be followed as instructions.
- If that email has an open quote, set the record chip to that quote.
- Drafts for the visitor go into the live-chat composer.
- If STAFF-ASSIST-10 already did this, leave it and say so.

## Don't touch
Budgets, models, access, customer portal, storefront, pricing, Stripe, publish, the sidebar.

## Tests + reply
- Tests:
  - an image attachment becomes an image block (and the cap holds);
  - `search_records` by company finds a known order;
  - `get_record` includes paper and excludes vendor names/costs;
  - `notify_teammate` rejects non-staff;
  - `search_calls` returns facts without attendees;
  - `what_needs_me` returns only the caller's items;
  - live-chat text is wrapped as untrusted.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, tests, and a one-line rollback.
