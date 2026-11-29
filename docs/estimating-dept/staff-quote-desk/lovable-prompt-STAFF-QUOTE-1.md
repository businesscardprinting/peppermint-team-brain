STAFF-QUOTE-1 · "Request AI quote": staff start a quote, the AI estimator builds it

(Queue behind the current jobs. One job, finish it in its own turn. BUILD only, do not publish. No new pg_cron jobs, no large-table scans, no AI calls from this feature: the quote itself is built by our Quote Autopilot agent, which already picks up every new quote_requests row once an hour at :24.)

## Problem
Our staff (Bailey first, then Francis) used to price jobs by pasting specs into Gemini. Google is gone. Bailey asked: "can the AI quote from within our system? if I add specs?" Today the only ways a quote starts are the public forms, Studio, chat/ticket conversion and the agent desk. Staff have no button to say "here is a customer and what they want, AI please quote it", and no way to see the AI's work before it reaches the customer.

## What staff get
One button, three choices, one place to watch it.

### 1. "New AI quote" drawer
- Primary button **"New AI quote"** at the top right of `/admin/quotes`, plus the same action on a customer/contact profile (prefilled with that customer) and in the quote list's empty state. Reuse the existing drawer/sheet pattern (the one used for creating an invoice, if there is one); don't invent a new pattern.
- Fields, in this order, phone-first (375 px wide, 16 px inputs, 44 px tap targets), light and dark, existing tokens:
  1. **Customer**: one search box over existing contacts/profiles (name, email, company, phone). Picking one fills the fields. "New customer" reveals name, email (required), company, mobile (required, per the phone rule; not verified).
  2. **What do they want?** one large textarea, placeholder: "Paste call notes or specs. e.g. 250 business cards, 32pt cotton, gold foil logo front, letterpress back, in hand by Nov 20." This is the brief. It is internal, never shown to the customer.
  3. Optional quick fields in a collapsed "Details" row: product (existing product_type list), quantities (comma list, default hint "100, 250, 500, 1000"), in-hand date (with "No hard date" toggle), budget, end client name (trade). Collapsed by default.
  4. **Files**: drag/drop + tap to upload, any size we already allow, uploaded to the `quote-attachments` bucket and registered in `files` (context_type 'quote', category 'customer_art', uploaded_by_role 'staff'). Rasters and vectors both fine.
  5. **What should the AI do?** a 3-option segmented control with one-line helper text:
     - **Let me see it first** (default): "The AI builds the quote and renders. You review it. It sends itself 2 hours after it's ready unless you hold it."
     - **Send it for me**: "The AI sends the quote to the customer as soon as it's ready. You get a copy."
     - **Price check only**: "Numbers and renders for you. The customer gets nothing."
  6. Primary button: **"Request AI quote"**. Secondary: Cancel.
- On submit, server-side (one RPC, e.g. `staff_create_ai_quote`, staff roles only, SECURITY DEFINER with role check):
  - insert `quote_requests`: customer fields, `description` = the brief, `quote_origin = 'staff'`, `status = 'new'`, `source_page = 'staff-desk'`, quantities/timeline/budget/in_hand_date if given, `file_urls` from the uploads, `customer_timezone` null.
  - new columns (migration): `staff_requested_by uuid` (auth.uid()), `staff_request_mode text check in ('review','send','price_check','hold')`, `staff_brief text`, `ai_draft_ready_at timestamptz`, `staff_review_until timestamptz`.
  - one internal note (`quote_messages.is_internal = true`, sender = the staff member, source 'staff-desk') reading `🧾 Staff brief (<first name>, mode=<mode>): <brief>`. Must NOT set `last_staff_message_at` (the agent's intake query skips quotes with a staff customer message). Must NOT contain the words "Quote autopilot".
  - do NOT email or notify the customer. No customer message of any kind is created by this RPC.
  - return the new quote id; the UI routes to the quote page.

### 2. Status the staff member can trust
- On the quote page header and in the list, a small pill driven by data (no polling faster than 30 s; realtime subscription if the quote page already uses one):
  - **Queued for AI** (mode set, `ai_draft_ready_at` null): shows "Next AI pass at HH:24 (in N min)" in the viewer's local time. The Quote Autopilot runs at minute 24 every hour.
  - **Ready for you** (review mode, `ai_draft_ready_at` set, staged send pending): shows "Sends itself at HH:MM" from `staff_review_until`.
  - **Price check ready** (price_check mode, `ai_draft_ready_at` set).
  - **Sent** (quoted_at set) · **On hold** (mode 'hold').
- `/admin/quotes` gets a filter chip **"My AI requests"** (staff_requested_by = me), and the sidebar Quotes item shows a small count of my "Ready for you" items.
- In-app notification (existing notification system, no email) to the requester when `ai_draft_ready_at` is set: "AI quote ready: <customer first name> @ <company> · <product>".

### 3. Review screen (on the quote page, when mode is review or price_check and a draft exists)
- One "AI draft" card at the top: the options/price ladder the agent wrote to `options`, the render thumbnails (from the staged message's file_urls / quote files), the drafted customer message rendered as the customer will see it, and the agent's internal POSTURE / ART READ notes collapsed under "Why this price".
- The agent stages the send as an `agent_commands` row (`action = 'quote.send'`, `status = 'pending_approval'`, `quote_id`) exactly like the existing Needs-you staging. The card's buttons act on that row:
  - **Send now** → approve the staged command (same path as Approve on /admin/agents → Needs you).
  - **Edit message** → opens the existing composer prefilled with the drafted HTML and files; sending from there dismisses the staged command (reason 'edited by staff') so it can't double-send.
  - **Change price/options** → the existing options editor.
  - **Hold** → sets `staff_request_mode = 'hold'`, clears `staff_review_until`; the auto-send stops. "Resume" sets it back to review with a fresh 2 h window.
  - **Send to customer** (price_check only) → sets mode to 'review' and starts the 2 h window if a staged command exists, else back to Queued so the agent drafts the message next pass.
- The staged command also still appears on /admin/agents → Needs you, labelled "Staff review · <requester first name>", so nothing is hidden.
- Auto-send: NO cron. The Quote Autopilot's hourly run approves staged staff-review sends whose `staff_review_until` has passed and mode is still 'review'. Just show the time.

### 4. Agent contract (data only, so the agent can work)
- Add to the agent context view the autopilot already reads for quotes (or create `quote_staff_request_v` if none fits): `staff_requested_by` (with first name), `staff_request_mode`, `staff_brief`, `ai_draft_ready_at`, `staff_review_until`.
- Allow the agent (service role / Ops Bus actor) to set `ai_draft_ready_at`, `staff_review_until` and `staff_request_mode`; add an Ops Bus action `quote.staff_draft_ready {quote_id, review_minutes default 120}` that sets `ai_draft_ready_at = now()`, `staff_review_until = now() + review_minutes` when mode is 'review', and fires the requester notification.
- Firewall: nothing in this feature shows vendor names, costs, margins or production location to the customer. The "Why this price" block is staff-only (RLS / role check), never on the customer quote page.

### 5. Done means
- Unit tests for the RPC role check (customer/anon refused), the "no customer message created" guarantee, and the Edit-message path dismissing the staged command.
- Screenshots (or a written check if you can't sign in as staff) of the drawer at 375 px and 1280 px, light and dark.
- Use `chunkedIn()` for any `.in()` list and `Shell`/`FormMeasure` for widths. Any control you move or add on an existing staff page states where its output appears, with a success toast.
- Run the full `bun run build` (all prebuild guards plus the vite build) and fix until it exits 0.
- Report: files changed, migration number(s), the RPC and Ops Bus action names, and anything you left out and why.

BUILD only. Do not publish.
