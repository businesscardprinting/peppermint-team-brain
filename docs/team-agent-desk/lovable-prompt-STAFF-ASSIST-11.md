# STAFF-ASSIST-11 · Bob gets the brain and the reach: canon, estimates, any record, legacy history, lessons

> DRAFT 28 Oct 2026 (Cowork). NOT SENT. Waiting for Austin's go. Send inside the 06:00–12:00 UTC code window, one job, build only.

BUILD only, do not publish. One additive migration (three new tables, below). No new edge function: host server pieces inside the staff assistant's existing function. No new cron.

Builds on STAFF-ASSIST-1…10 (tools `get_record`, `search_records`, `cost_book_lookup`, `create_staff_ai_quote`, `requote_this_quote`, `propose_quote_change`, `write_customer_message`, `preflight_file`, `request_files`, model routing, Go cards, budgets, `staff_ai_runs`, `staff_ai_messages`). If `propose_quote_change` or `requote_this_quote` is missing from the code, stop and tell me.

## Why (Austin, 28 Oct)
Real case: Austin asked the assistant on `/admin/orders/SP-15744` to price a reorder and find the old proof. In 5 runs it (1) said "I won't guess a number", then invented a 1.7–1.9× markup by stacking add-ons, both against our pricing method; (2) said three times "I can only requote/change the quote I'm on" because the work was on QR-2026-1656, not the page he was on; (3) told him to confirm an address the customer had already saved in his account; (4) never saw that the Quote Autopilot priced the quote 25 minutes later. Austin: "We do guess numbers all the time. We estimate based on our historic orders with Hank and other vendors, as well as some market data… you should have the same intelligence here." The goal: the team gets the same quality of answer from the assistant that Austin gets from Cowork, for quoting, reorders, proofs, print files, renders and spec calls.

## 1. Canon pack (`staff_ai_canon`) + `brain_lookup`
- Table `staff_ai_canon`: `id`, `topic` (text, unique), `title`, `body` (markdown, ≤ 6,000 chars), `tags` text[], `source` (text), `updated_at`, `updated_by`. RLS: read for staff roles (admin, order_processor, designer, owner); write owner + service role only. Full-text index on title + body.
- Tool `brain_lookup({ topic?, query? })`: returns up to 3 rows (exact topic first, else FTS rank). Cheap, no Go.
- System prompt: always load topics `pricing-method`, `firewall` and `assistant-rules` (short, ≤ 1,500 tokens total, cached). Other topics on demand via the tool. Tell the model: "For prices, specs, production choices and reorders, call `brain_lookup` before answering. Our canon beats your general knowledge."
- Seed rows from the attached file `staff-ai-canon-seed.md` (one `## topic` heading per row). Topics: `pricing-method`, `customer-bands`, `production-rules`, `precedent-first`, `reorders`, `render-bar`, `firewall`, `source-files`, `voice-card`, `assistant-rules`. (Cowork keeps these rows current by SQL; no build needed for later rule changes.)

## 2. `estimate_price` tool (never refuses)
Input: spec text or structured flags (family, qty list, two_sides, cotton, thick_48, edge, emboss_deboss, duplex, letterpress, spot_uv, dyed_stock), customer email or company (optional), `pricing_category` (default/reorder/…).
Server logic (exactly the method in canon `pricing-method`):
- Query `cost_observations` per tier: rows of the same `product_family`, single set, quantity within 0.6–1.6× of the tier; score by flag matches.
- Landed basis = median of best matches (match ≥ 2) when there are 3+; else bucket median nudged toward p75 for each process the matches lack. **Never add per-process add-ons on top.** Landed = production + inbound freight + $30.
- If the family has no rows, fall back to the nearest family and say so; confidence = low.
- Markup: band from the customer read (canon `customer-bands`; if no read, default 3.0×), never below the category floor in `agent_settings.markup_floors`. Prices are whole, round dollars (no cents).
- Output: per tier landed range, recommended price, markup, confidence (high n≥5 / medium 2–4 / low 0–1), the 3 best-match rows (order number + one-line build), and one line "what would move it".
- Low confidence or lowest tier > $1,000 → the result card also offers a **Ask Hank** button that stages `vendor.request_quote` (existing Ops Bus action) with a spec-only note; Go required.
- The model must use this tool instead of refusing. Remove any instruction or guard text that tells the assistant not to estimate or guess prices.

## 3. Any record from any page
- Every record tool (`get_record`, `propose_quote_change`, `requote_this_quote`, `write_customer_message`, `request_files`, `post_internal_note`) takes an optional `record` (QR-/PP-/SP-/RPP- number or email). The page chip is the default, not a lock.
- Before `create_staff_ai_quote`, look up open quotes for that customer; if one exists, default to working on it (no question), and say which one in one line.
- Go cards only for: customer-facing sends, spend over 25¢, money (discounts, refunds, credits), vendor messages. "Record has customer text" alone no longer forces a Go on free internal actions (search, notes, estimates, requote requests).

## 4. Fuller `get_record`
- Customer: saved addresses with `label`, `created_at`, `updated_at` (flag addresses created in the last 7 days as "new"), profile company, last login, live chat conversations (last 3, with last 5 messages), every quote and order (with order items, totals and ship-to where present).
- Quote/order: internal notes and `agent_commands` from the last 72 h (actor, action, status, brief), so the assistant sees what the autopilots already did.
- When a quote has an autopilot run in flight or a staff-review draft, say so first.

## 5. Legacy reach
- Table `legacy_customer_history` (staff-only RLS, same roles as above): `id`, `email` (lower), `customer_name`, `company`, `legacy_ref` (SP-/Woo order number), `ticket_id`, `ordered_at`, `spec_text`, `price_cents`, `ship_to` (text), `proof_links` text[], `art_links` text[], `archive_files` text[] (file names only), `notes`, `source`. Index on email and legacy_ref; FTS on spec_text + notes. Rows are loaded later by SQL from our archive (not part of this build). Empty table must be handled gracefully.
- Tool `legacy_history({ email?, ref? })`: returns the customer's legacy rows newest first. Tell the model: on any reorder, "same as last time" or SP- order, call this first and repeat what printed and shipped (canon `precedent-first`).
- Tool `drive_search({ query })` only if a Google Drive credential already exists in project secrets; if none exists, don't add one, just skip this tool and say so in your report.

## 6. Lessons loop
- Table `staff_ai_lessons`: `id`, `run_id`, `proposed_by` (user), `lesson` (≤ 400 chars), `scope` (pricing/specs/proofs/files/renders/voice/tools), `status` (draft/active/rejected), `approved_by`, `approved_at`, `created_at`.
- Tool `propose_lesson`: the model calls it when a staff member corrects it ("that's wrong", "we always…", "don't…"); one line, scoped. No Go.
- `/admin/ai-usage` gets a **Lessons** tab (owner only): Approve / Edit / Reject. Active lessons (max 40, newest first) are appended to the system prompt under "House lessons".
- After every finished run, show a one-tap 👍 / 👎 under the last reply (👎 opens the existing reason chips). Save to `staff_ai_runs.feedback`.

## 7. Model routing
- `estimate_price` follow-up reasoning, spec choices ("which build"), `revise_layout` and `proof_draft` run on Opus 5.5; routing, lookups and drafts stay on Sonnet 5.5 / Haiku as today. Log model per step in `staff_ai_runs.tool_spend`.
- When the assistant still can't do something (new vendor, a file it can't reach, a multi-step investigation), it posts a `🤝 Handoff →` internal note + `agent_inbox_notes` row to the right lane (quote-autopilot / orders-autopilot), and tells the user what happens next and when to look. Never a bare "I can't".

## Guardrails
- Firewall: vendor names, costs, margins, markup and production location never appear in customer drafts, option text or images. Run the existing firewall check on every customer draft.
- Margin numbers stay staff-only.
- No pricing-rule changes: the tool reads `agent_settings.markup_floors` and canon; it never writes them.

## Tests
- `estimate_price` on fixtures: (a) 32pt cotton thermography 500 → uses VQR-2026-0012 rows, no stacking, landed within ±10% of $205; (b) unknown family → low confidence + Ask Hank card; (c) price ≥ floor; whole dollars.
- Record override: on an order page, `propose_quote_change({record:'QR-…'})` works.
- `get_record` customer returns addresses with created dates and live chat.
- Lessons: draft → approve → appears in the next run's system prompt; reject → doesn't.
- No Go on `brain_lookup`, `estimate_price`, `get_record`, `legacy_history`, `post_internal_note` for customer-text records.

Run the full build and fix until it passes. Report: files changed, the migration name, each tool's payload contract (copy verbatim), the system-prompt diff, and test results.
