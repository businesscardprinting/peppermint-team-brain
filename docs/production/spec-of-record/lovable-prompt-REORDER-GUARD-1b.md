# REORDER-GUARD-1b · Finish RG-1: make the reorder question actually fire, record as-built, show the badge

BUILD only, do not publish. One job. Token: RG1B-2W8N. Self-guard: if you start after 10:30 UTC, reply "RG-1b deferred" and stop.

> RG-1 (commit 1bf7d1e4, migrations 0630–0634, report `docs/reorder-guard-1-report.md`) landed the schema, the warn-mode checks, the edge parser and the banner. But the core promise isn't working yet: **0 orders have `reorder_status='suggested'`**, so no returning-customer order is being asked. Your report lists the gaps; finish the ones below. Keep `agent_settings.reorder_guard.mode = "warn"`. Don't change anything RG-1 got right.

## 1. Detector runs, and is verified
- Confirm the AFTER trigger calls `detect_reorder` when an order becomes paid, and when staff/portal reorder creates one. If it isn't attached, attach it. Wrap it so a detector error can NEVER block payment or order creation: log it to `order_events` and continue.
- Split it: `score_reorder_candidates(order_id)` (pure, read-only, returns jsonb) + `detect_reorder(order_id)` (writes `reorder_candidates`/`reorder_status`, only when the status is `unknown`).
- Identity: same `user_id`, `team_id`/`trade_account_id`, `email_aliases`, `customer_phone_aliases` (last 10 digits), following `merged_into`.
- **Backfill now:** run `detect_reorder` on every paid order not shipped, delivered or cancelled. Reply with counts: suggested / not_applicable / errors, and list the 10 most recent suggested order numbers with their top candidate.

## 2. Agent auto-confirm (narrow)
Orders Autopilot / Concierge may set `reorder_same_art` only when the customer's own text matches the reorder regex AND exactly one same-family candidate exists. Record `decided_by` as the agent's actor and the note "auto: customer text + single candidate". Everything else stays `suggested` for a human.

## 3. Badges + Needs-you
- Order lists (admin Orders list, Francis's queue, vendor-assignment views): `↻ Repeat` badge when `is_reorder`, `↻ ?` when `suggested`. Tooltip: "Repeat of PP-… " / "Returning customer: decide on the order page".
- A Needs-you card per `suggested` order is created at payment time (and by the backfill for open orders), one card per order, resolved by the banner buttons.

## 4. As-built
- Insert PP-2026-0182's `as_built` version now (confidence medium): Green Uncoated, matte gold foil both sides, `edges {kind: foil, colour: gold, finish: matte, matches face foil}`, `caliper_pt` NULL. Keep the open confirmation task on 0545; when staff record the confirmed thickness there, it writes back to 0182's as-built too (verify that path).
- On ship (the existing shipped transition), append `kind='as_built'` from the confirmed build sheet. Use the finished-piece GO photo approval only if it already exists as a record; don't build new capture.
- Backfill `as_built` for shipped orders since 2026-04-01 ONLY where `final_specs` is non-empty. Reply with the count.

## 5. Legacy `final_specs` must not clobber the structured sheet
The existing assignment editor (free-text/legacy path) can overwrite the confirmed `build-sheet/1` jsonb. Fix it:
- legacy text goes into `vendor_notes` (or a `legacy_text` key inside the sheet);
- any edit after confirmation clears `confirmed_by`/`confirmed_at` and re-runs `validate_build_sheet`.
Add a test.

## 6. Previous files on repeat packets
On the vendor packet for a repeat, show links to the source order's approved proof raster and its production package/plates (reference only, clearly labelled "Last time"). Repeat notification emails get the `REPEAT of PP-…` subject prefix. Confirm both in your reply.

## Tests
- Replay: a new paid order for 0545's user with the "No Foil" option → status `suggested` with 0182 as the top candidate → Needs-you card → "Reorder of this" → diffs `edges foil→none` and `caliper ?` → `validate_build_sheet` returns blocks (warn logged).
- Detector error is swallowed at payment.
- Legacy editor save after confirmation un-confirms.

Run the full build and fix until it passes. Reply with: the counts from 1 and 4, files touched, test count, and anything still not done.

## Do NOT change
Customer portal, checkout, Stripe, pricing, PLAN-1/PLAN-2 override rules, TEXT-CHECK, the mode flag (stays warn). Do not publish.
