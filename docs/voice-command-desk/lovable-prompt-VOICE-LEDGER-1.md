# VOICE-LEDGER-1 · The Command Log: every spoken or typed order, the chain it started, and whether it made money

BUILD only, do NOT publish. One additive migration + one founder-only admin page. No cron. No AI calls (run cost $0). A NEW job. Run after anything already queued.

## Why (Austin, 23 Oct, voice note)
Austin works by talking: after a call he dictates an order to an agent ("he's on quote 1575, needs reassurance it's matte gold 171M not shiny gold, update the specs, send him a personal note, get him to check out") and the agents do the steps. He wants every such order logged with the chain of actions it started and the result (paid or not), for himself first and then for every teammate using Bob, so we can see which orders work, find which link broke when something goes wrong (wrong idea, wrong data, wrong quote number, agent error), and coach people over time.

Worked example to test against (real, 23 Oct UTC): QR-2026-1575, Bryan Abbott @ Lipton Coins Fine Art & Antiques. 16:24 Bryan asks "matte, not glossy?" → ~17:00 phone call → 17:10 Cowork runs `quote.set_options` + `thread.post` (agent_name `cowork`) → 18:21 Bryan pays $495 → PP-2026-0903. Command to cash: 71 minutes.

Today nothing ties the instruction to those steps or to the payment. Bob's requests sit in `staff_ai_runs.request_text`; Cowork's actions sit in `agent_commands` with no link to what Austin asked.

## 1. Migration (additive only)

### `public.command_ledger` (one row per order a person gives an agent)
- `id uuid pk default gen_random_uuid()`, `created_at timestamptz default now()`
- `user_id uuid not null` (who gave the order; profiles.id)
- `channel text not null` check in (`bob`, `cowork`, `desk`, `telegram`, `other`)
- `input_mode text not null default 'unknown'` check in (`typed`, `dictated`, `voice_note`, `unknown`)
- `raw_text text not null` (verbatim, never rewritten)
- `word_count int generated always as (coalesce(array_length(regexp_split_to_array(btrim(raw_text), '\s+'), 1), 0)) stored`
- `goal text` check in (`close`, `reassure`, `requote`, `proof`, `vendor`, `fix`, `internal`, `other`) nullable
- `record_kind text` check in (`quote`, `order`, `ticket`, `none`) nullable, `record_id uuid`, `record_number text`
- `status text not null default 'open'` check in (`open`, `done`, `failed`, `cancelled`), `closed_at timestamptz`
- Review fields: `fault_at text` check in (`instruction`, `data`, `agent`, `vendor`, `customer`, `none`) nullable, `review_note text`, `reviewed_by uuid`, `reviewed_at timestamptz`
- `is_reconstructed boolean not null default false` (row written after the fact from records)
- `source_ref text` (Bob run id, Cowork session label, etc.)
- Indexes: `(user_id, created_at desc)`, `(record_id)`, `(created_at desc)`.
- RLS on. Select: admins see all; a staff user sees only rows where `user_id = auth.uid()` (no UI for staff yet). Insert/update only through the RPCs below (definer). Use the existing `public.has_role` / `public.is_staff` helpers; no inline EXISTS.

### Link columns (nullable, `on delete set null`, indexed)
- `agent_commands.command_id uuid references command_ledger(id)`
- `staff_ai_runs.command_id uuid references command_ledger(id)`
- `staff_closing_moves.command_id uuid references command_ledger(id)`

### Triggers
- `agent_commands` BEFORE INSERT: if `command_id` is null and `payload ? 'command_id'` and the value is a valid uuid that exists in `command_ledger`, set `command_id` from it. Never fail the insert because of this (bad value → ignore).
- `staff_ai_runs` BEFORE INSERT:
  - if `parent_run_id` is not null and `command_id` is null → copy the parent's `command_id`;
  - if `parent_run_id` is null and `command_id` is null → insert a `command_ledger` row (channel `bob`, input_mode `unknown`, raw_text = `request_text` (skip if empty), user_id, record_kind/record_id/record_number from the run, source_ref = run id) and set `command_id`.
- `staff_closing_moves` BEFORE INSERT: if `command_id` is null, take it from the newest `staff_ai_runs` row of the same user on the same quote in the last 10 minutes.
- After any `agent_commands` row linked to a command finishes, nothing else changes; status is closed by the RPC or by the view's outcome.

### RPCs (security definer, `search_path = public`)
- `command_open(p_raw_text text, p_channel text, p_input_mode text default 'unknown', p_record_number text default null, p_goal text default null, p_user_id uuid default null) returns uuid`
  - Caller must be staff (`is_staff(auth.uid())`), OR the call has no `auth.uid()` (service role / SQL by Cowork) and `p_user_id` is a staff user. Otherwise raise.
  - Resolve `p_record_number` (QR-…, PP-…, ST-…; also accept a bare number like `1575` → try `QR-2026-1575`, then `PP-2026-1575`) to kind + id. If it doesn't resolve, keep the text and leave kind/id null (that's useful evidence of a wrong number).
- `command_close(p_id uuid, p_status text)` (owner or admin).
- `command_review(p_id uuid, p_fault_at text, p_note text)` (admin only).

### Backfill (in the migration)
- One `command_ledger` row per existing top-level `staff_ai_runs` row (same rules as the trigger, `is_reconstructed = false`, created_at = the run's created_at), then set `command_id` on those runs and their children. Report the counts.

### View `public.command_outcomes_v` (security_invoker = on, so RLS applies)
One row per command with:
- `steps_total`, `steps_failed`: linked `agent_commands` (status `done` vs `failed`/`blocked_by_policy`/`error`) + linked `staff_ai_runs` + linked `staff_closing_moves`.
- `first_step_at`, `last_step_at`.
- `ai_cost_cents`: sum of linked `staff_ai_runs.cost_cents` (Cowork token cost isn't known here; leave it out, don't guess).
- `customer_reply_at`: first non-internal customer message on the record after the command (quote_messages / order_messages, sender is the customer).
- Quote records: `paid_order_number`, `paid_amount_usd_cents` (`orders.total_amount_usd`), `paid_at` (`orders.payment_date`, else `created_at`) for a non-test order with `orders.quote_id = record_id` created within 14 days after the command; `minutes_to_cash`.
- `attribution`:
  - `closed_after` = paid within 14 days AND this command is the newest command on that record before the payment;
  - `assisted` = paid within 14 days but a later command also touched it;
  - `waiting` = not paid yet, under 14 days old;
  - `no_sale` = 14 days passed, not paid;
  - `n/a` = not a quote.
- `trouble` (orders created from it, or order records): `issue_reported_at` set, or a reprint order (`reprint_of` = that order) within 60 days. Boolean + short reason.

## 2. Founder-only page `/admin/commands` ("Command log")
Admins only for now (same guard as `/admin/ai-usage`). Do NOT edit the sidebar (another job is rebuilding it); add a "Command log →" link in the `/admin/ai-usage` page header instead.

Layout, calm and readable, mobile-first as well as desktop, follows the existing admin look:
- **Top row, 5 tiles for the chosen range (7 / 30 days):** orders given · share spoken (dictated + voice note) · closed-after revenue · median command → cash · AI cost per $100 closed. One line of plain text under each, no colour unless something is really wrong.
- **People table:** person · orders · avg words · % spoken · closed-after count and $ · median command → cash · failed steps. Sort by any column.
- **List, newest first:** person avatar/initial · time · channel + mic icon when spoken · the first ~140 chars of the order · record chip "Bryan @ Lipton Coins · QR-2026-1575" (customer first name @ company; never vendor names) · chain chips (✓ done, ✕ failed, count) · outcome chip ("Paid $495 · 71 min", "Waiting", "No sale", "Trouble"). Filters: person, channel, outcome, has failed step, not reviewed.
- **Drawer on click:** full verbatim order text; record link; timeline of every linked step in time order (action name in plain words, status, time, link to the message or run), customer reply time, payment; then the **Review** box: "Where did it go wrong?" one tap from instruction / data / agent / vendor / customer / nothing, plus a note. Saves through `command_review`.
- Empty state: "No orders logged yet. Orders given to Bob are logged automatically; Cowork chats log theirs when they act on a customer."

## Don't touch
Bob's panel and engine code (BOB-1b is queued for Monday), budgets, models, the sidebar, customer portal, storefront, pricing, Stripe, publish. No cron, no AI calls.

## Tests + reply
- Tests:
  - `command_open` resolves `1575` → QR-2026-1575 and keeps an unknown number as text;
  - `command_open` refuses a non-staff caller;
  - an `agent_commands` insert with `payload.command_id` gets linked; a bad uuid is ignored and the insert still works;
  - a top-level `staff_ai_runs` insert creates a ledger row; a child run inherits it;
  - the view gives `closed_after` + 71 minutes for a fixture shaped like the Bryan example, and `assisted` when a later command exists;
  - staff RLS: a staff user sees only their own rows; an admin sees all;
  - `/admin/commands` 404s / redirects for non-admins.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, migration name, backfill counts (ledger rows created, runs linked), files, tests, a one-line rollback (drop the view, triggers, link columns and table), and screenshots of `/admin/commands` from a fixture preview route if you can't sign in as staff (preview host only, 404 on production).
