# REORDER-GUARD-1 · Every reorder is flagged, carries last time's build, and can't reach a vendor with a missing or drifting spec

BUILD only, do not publish. One job. Token: RG1-7Q4K (first line marker for the send guard).
Self-guard: if you start this job after 10:45 UTC, reply "REORDER-GUARD-1 deferred" and stop without edits.

> **Why.** PP-2026-0545 (Elnaz Torabi) was a straight reorder of PP-2026-0182 (32pt-recorded Green Uncoated, matte gold foil both sides, matte gold foil edges). It went out thinner with no gold edges and is now a full free reprint. The data to prevent it existed in six places: same `user_id`, her text "same material as the previous order", `job_precedents` for 0182 tagged `edge_foil`, her two order messages asking for gold edges, the approved proof v3 showing gold edges, and a draft `production_plans` row with two "block" findings. Nothing compared them. The order was never flagged (`is_reorder` null), the vendor assignment had `final_specs = NULL`, and the vendor told us afterwards: *"I didn't know it was a repeat order. If it is, it'd be best to note that in the order so I can match it up with the previous specs."*
>
> Audit since 1 Apr 2026: 270 of 861 paid orders came from a returning customer and only 7 were flagged as reorders. The customer portal Reorder button has 0 uses. 79% of vendor assignments had empty `final_specs` (Oct is better: 135 of 168 filled, but only 110 with thickness and 35 with edges). PLAN-1's gate was overridden 103 times since 18 Oct. The draft-plan parser reads `Edges: Standard (No Foil)` as **foil** edges.
>
> **The rule (Austin, standing):** a reorder is produced exactly like the last shipped order (paper, thickness, colour, foils, edges, size, corners) unless the customer asked in writing for a change. Thickness is always written as a number. On foiled cards, edges are matching foil unless the customer asks otherwise. A difference nobody asked for is a stop, not a send.

**Design quality directive:** Linear-grade operational UI. One clear banner, one decision, done in two clicks. Francis processes orders the same or next day, so this must add seconds, not minutes. Everything is prefilled; humans confirm rather than type. Use existing tokens and components (coral/neutral, `bg-card`, `border-border`). No new colours.

---

## Verify first (reuse, don't duplicate)

These already exist. Extend them; do NOT create parallel tables:
- `orders.is_reorder`, `orders.reorder_of`, `orders.is_reprint`, `orders.reprint_of`, `orders.parent_order_id`, `orders.source` (`admin_reorder`, `customer_reorder`, `quote_email`, …)
- `CreateReorderDrawer` → `cloneOrderToNew` (staff), `CustomerReorderDialog` (portal)
- Spec of Record: `job_specs`, `job_spec_versions` (append-only, has `kind`, `cloned_from_version_id`, `build_hash`), the admin Spec panel
- `spec_change_orders` (0 rows; reuse it for diffs if its shape fits, otherwise extend it rather than adding a new table)
- `production_plans`, `validate_production_plan`, `production_plan_draft_from_order`, the PLAN-1 check inside `vendor.assign` ("Plan incomplete: …"), `production_plan_override` events
- `vendor_readbacks` (PLAN-2), `vendor_proof_checks`, `/api/vendor/packet`, `src/pages/vendor/VendorOrderDetail.tsx`, `VendorApprovedSection`
- `order_item_vendor_assignments.final_specs` (jsonb, free-form) and the legacy `vendor_assignments.final_specs`
- `job_precedents`, `find_precedents`, `precedent_upsert`, `_precedent_family`
- Customer identity: `profiles` (+ `is_merged`/`merged_into`), `email_aliases`, `customer_phone_aliases`, `teams`/`team_members`, `orders.team_id`, `orders.trade_account_id`
- `customer_conversations` (inbound Google Voice SMS, source `gv_sms_email`), `order_messages`
- `agent_settings` (feature flags), `admin_notifications`, the Needs-you queue on `/admin/agents`
- RLS helpers `public.is_staff()`, `public.has_role()`

Before writing migrations, list what you found for each and how you'll extend it.

---

## Part 1 · Reorder detection: no returning-customer order goes unasked

Add to `orders` (verify names first):
```sql
reorder_status text default 'unknown',
  -- 'unknown' | 'suggested' | 'reorder_same_art' | 'reorder_new_art' | 'new_design' | 'not_applicable'
reorder_candidates jsonb,          -- [{order_id, order_number, shipped_at, score, signals[], spec_summary, proof_snapshot_path}]
reorder_decided_by uuid references auth.users(id),
reorder_decided_at timestamptz,
reorder_decision_note text
```
(`is_reorder` = true and `reorder_of` set whenever status is `reorder_same_art` or `reorder_new_art`.)

**`public.detect_reorder(p_order_id uuid)`**, SECURITY DEFINER, pure SQL, no AI:
- Identity: earlier orders with the same `user_id`, OR the same `team_id`/`trade_account_id`, OR the same email via `profiles` + `email_aliases`, OR the same phone via `customer_phone_aliases` (last 10 digits). Follow `merged_into`.
- Candidates are shipped or delivered, not cancelled, not test, and not reprints. When a reprint exists, its original is the candidate.
- Score per order line with `_precedent_family` (same family = strong). Text signals add score: regex `\m(re-?order|same as (last|before|previous|my)|again|repeat|like last time|previous order|my order from)\M` over the quote's title/description, the customer's own `order_messages`, and `customer_conversations` matched by phone/email in the 30 days before the order.
- Write the top 3 to `reorder_candidates`. If any candidate exists and status is `unknown`, set `reorder_status='suggested'`. If none, set `not_applicable`.
- Run it from an AFTER trigger when an order becomes paid, when an order is created by `cloneOrderToNew`/portal reorder (those set the decision directly to `reorder_same_art` with `reorder_of`, decided_by = actor), and from a "Re-check" button.

**The decision (staff UI, order header):** when `reorder_status='suggested'`, show an amber banner at the very top of OrderDetail:

```
↻ Returning customer: is this a reorder?
  [thumb] PP-2026-0182 · shipped 2 Jun · 32pt Green Uncoated · matte gold foil 2 sides · gold foil edges   [Reorder of this]
  [thumb] …                                                                                                [Reorder of this]
  [Same build, new artwork ▾]   [New design]        Signals: same customer · same product · "same material as the previous order" (SMS 12 Aug)
```
- "Reorder of this" sets `reorder_same_art`. "Same build, new artwork" (pick the order) sets `reorder_new_art`. "New design" sets `new_design` and requires a one-line note.
- Thumbnails come from the candidate's approved proof `snapshot_path` (or the first raster of its proof). Staff only.
- Also post a Needs-you card at payment time ("Ely & Mario: is PP-2026-0545 a reorder of PP-2026-0182?"), resolved by the same buttons.
- **Agents** (Orders Autopilot, Concierge) may set `reorder_same_art` only when the customer's own text matches the regex AND exactly one candidate has a same-family line. Otherwise they leave it for a human.
- Every order list row with `is_reorder` gets a small `↻ Repeat` badge. A `suggested` order gets `↻ ?`.

## Part 2 · A confirmed reorder carries last time's build

When the decision is `reorder_same_art` or `reorder_new_art`:
1. For each line, find the source line on `reorder_of` (same family; staff can re-pair in the UI). Build a **baseline** and append a `job_spec_versions` row with `kind='reorder_baseline'` and `cloned_from_version_id` set. Source priority per field: (a) the source order's `as_built` version (Part 6), (b) the source assignment's `final_specs`, (c) the source's approved `job_spec`/production plan, (d) the parsed source `order_items.product_options`. Store `{value, source, confidence}` per field.
2. Baseline fields: `size, corners, stock_name, stock_colour, caliper_pt, caliper_mm, front_process, back_process, foils[] (code + finish + side), edges {kind: none|foil|painted|ink, colour, finish}, special[] (deboss, emboss, raised, duplex…), plates_ref, approved_proof_ref`. Quantity is never diffed.
3. If the baseline's `caliper_pt` or `edges.kind` has confidence below high, or is missing, create a required task on the order: **"Last time's thickness/edges not recorded: confirm with the vendor before release."** It blocks release (Part 4) until a staff member records the confirmed value. That value also writes back to the SOURCE order's as-built.
4. Link (don't copy) the source order's production package/plates and its approved proof on the new order as "Last time's files" (`reorder_new_art` shows them as reference only).

## Part 3 · Diffs: a change nobody asked for is a stop

Compare the new order's current spec (its working/quoted `job_spec`, falling back to parsed `order_items`) with the baseline, field by field. Each differing field becomes an open diff row (`spec_change_orders` if it fits, with `order_id, order_item_id, field, baseline_value, current_value, status, evidence_ref, resolved_by, resolved_at, note`). Status values:
- `open`: blocks release.
- `keep_last`: "Use last time's". This updates the working spec and order line text. If last time's value costs more than what was paid (edges, thicker stock, extra foil), create a Needs-you money card for Austin: "Invoice the difference ($X from the quote ladder, or enter it) or write it off". The diff itself is resolved; the money card doesn't block production.
- `customer_asked`: requires picking the customer message, SMS or quote-option evidence from a list (order_messages, customer_conversations, quote) → `evidence_ref`.
- `staff_change`: requires a note of 10+ characters.

UI: diff chips in the reorder banner and the Spec panel, e.g. `Thickness 48pt → 32pt ⚠` and `Edges gold foil → none ⚠`, each with the 3 resolve buttons. Re-run the diff whenever the working spec, order line or final_specs change.

## Part 4 · The build sheet (`final_specs`) is structured, prefilled and required

1. Define one schema for `order_item_vendor_assignments.final_specs` (keep it jsonb; add `final_specs_version` usage):
```json
{ "schema": "build-sheet/1",
  "size": "3.5 x 2 in", "corners": "square", "qty": 250,
  "stock": "Green Uncoated (Racing Green)", "caliper_pt": 48, "caliper_mm": 1.2,
  "front": "matte gold foil + blind deboss", "back": "matte gold foil",
  "foils": [{"side":"front","code":"…","finish":"matte gold"}],
  "edges": {"kind":"foil","colour":"gold","finish":"matte, matches face foil"},
  "special": ["deboss 3 lines"],
  "approved_proof": "v3", "plates_ref": "…",
  "repeat_of": "PP-2026-0182", "changes_vs_last": [] }
```
For non-card products, `caliper_pt` may be replaced by `gsm` or `material_thickness_mm`; `edges.kind` may be `n/a`.
2. **Prefill** the build sheet automatically when the assignment row is created and whenever upstream changes: approved job_spec → production plan → reorder baseline with resolved diffs → parsed order line. Show a compact form on `OrderItemVendorTable` with every field prefilled; staff confirm with one "Build sheet correct" click (stamp `confirmed_by`, `confirmed_at` inside the jsonb).
3. **`public.validate_build_sheet(p_assignment_id uuid) returns jsonb issues[]`**:
   - block: missing size, stock, qty, front, back
   - block: missing `caliper_pt`/`gsm`/`material_thickness_mm` (a number; "same as last time" is not a value)
   - block: missing `edges.kind` (explicit `none` is fine)
   - block: order `reorder_status='suggested'` (undecided)
   - block: any open diff (Part 3) or an open "confirm last time's thickness/edges" task (Part 2.3)
   - block: `is_reorder` and `repeat_of` missing from the sheet
   - block: build sheet not confirmed by a human (or by an agent acting under the explicit-match rule in Part 1)
   - warn: foiled card with `edges.kind` ≠ foil and no `customer_asked`/`staff_change` reason (house rule: edges match face foil)
   - warn: `caliper_pt` < 32 with deboss (reuse the PLAN-1 `deboss_thin` logic)
4. **Enforcement point:** the same place PLAN-1 runs in `vendor.assign` and the vendor notify/release step, plus a BEFORE INSERT/UPDATE trigger on `order_item_vendor_assignments` (and legacy `vendor_assignments`) as the backstop when a row gets a `vendor_id` or is released to the vendor. Find the exact release point in code and name it in your reply.
5. **Mode flag:** `agent_settings` key `reorder_guard` = `{"mode":"warn"}` for now (Austin flips it to `enforce` right after he publishes, so the old live UI never hits an unexplained DB error). In `warn` mode, blocks show in the UI and log an `order_events` row `reorder_guard_warn`, but release proceeds. In `enforce` mode they block.
6. **Overrides:** only `has_role(uid,'admin')` may override a block from this guard, with a reason of 15+ characters, logged as `reorder_guard_override`. Agents can never override. Leave PLAN-1's own override behaviour unchanged.

## Part 5 · The vendor sees it's a repeat and checks against last time

On `VendorOrderDetail` (and `/api/vendor/packet`):
1. If `is_reorder`: a full-width banner at the top:
```
↻ REPEAT ORDER: produce exactly like PP-2026-0182
   Last time                          This time
   Thickness   48pt                   48pt
   Edges       matte gold foil        matte gold foil
   Stock       Green Uncoated         Green Uncoated
   CHANGED     (none)  — or each changed row highlighted with "customer asked"
   [Last time's approved proof]  [Last time's plates]  [Last time's finished-piece photo, if any]
```
2. Show the **build sheet** (`final_specs`) as the instruction card at the top of the page for every order, not just reorders. The vendor doesn't see it today.
3. Accepting a repeat order requires a checkbox: "I checked this against PP-2026-0182: thickness 48pt, edges matte gold foil." Store it in `vendor_readbacks` with the values shown.
4. Vendor notification emails for a repeat start the subject with `REPEAT of PP-2026-0182 ·`.
5. Firewall unchanged: vendors see build info, files and order numbers only. No prices, no customer contact details, no margins.

## Part 6 · As-built: what we actually made becomes the next baseline

When an order ships (or the finished-piece GO photo is approved, whichever comes first), append `job_spec_versions` `kind='as_built'` from the confirmed build sheet plus any vendor read-back corrections. Add a staff action "Correct as-built" (field, value, note) for when the vendor tells us otherwise later. This is the record the next reorder clones (Part 2.1a).

## Part 7 · Fix the edge parser

In `production_plan_draft_from_order` and the job_spec parser: an edge value containing `no foil`, `none`, `standard`, `no edge`, `plain` → `edges.kind='none'`. Only `foil` without a negation → `foil`; `paint`/`painted` → `painted`. Unit tests for: `Edges: Standard (No Foil)` → none; `Matte gold foil edge painting` → foil (gold, matte) with a note (house rule: foil edges); `Gold Painted Edges` → painted; `Edge Foil` → foil. Regenerate only DRAFT plans and parsed (non-human) job_specs for orders not yet released. Never touch ready plans or human-edited specs.

## Part 8 · Data repair and backfill (in the migration, data only)

1. PP-2026-0545: `is_reorder=true`, `reorder_of`=PP-2026-0182's id, `reorder_status='reorder_same_art'`, decided_by Austin (`1577f4c6-99f0-48e0-8e20-91d52406a2da`), note "Incident 29 Oct: reprint RPP-2026-0545".
2. PP-2026-0182 `as_built` (confidence medium): Green Uncoated, matte gold foil both sides, `edges {kind: foil, colour: gold, finish: matte, matches face foil}`, `caliper_pt` NULL with an open "confirm last time's thickness" task (we believe 48pt; the vendor is confirming).
3. Run `detect_reorder` on every paid order that is not shipped, delivered or cancelled. Orders already released only get the banner (no retro-block). Report counts in your reply: suggested, auto-confirmed (explicit text + single candidate), not_applicable.
4. Write `as_built` for shipped orders since 2026-04-01 ONLY where the assignment's `final_specs` is non-empty (confidence from source). Report the count.

## RLS

- New columns on `orders`: inherit existing order policies. `reorder_*` editable by `is_staff()` only.
- Diff rows: SELECT/INSERT/UPDATE `is_staff()`. DELETE: none (resolve, never delete).
- Vendor read of the repeat banner goes through the existing vendor packet route / SECURITY DEFINER function. No new vendor table grants, no inline EXISTS in policies.

## Edge cases

1. A customer with several designs (e.g. a team with 8 people): candidates are per line; staff can pair each line to a different source line or mark one line new.
2. Same customer, new design on the same paper ("Same build, new artwork"): baseline and diffs apply to build fields only, not artwork.
3. Source order was itself a reprint: use the reprint's as-built if it exists (it's the corrected one).
4. Reprints (`is_reprint`) run the same baseline/diff/build-sheet path against `reprint_of`, with decision preset to `reorder_same_art`.
5. Legacy customers (pre-2026, Zendesk era, no order in DB): no candidate, so `not_applicable`. Staff can still mark "Reorder of a legacy order" with a free-text reference + required build sheet confirmation.
6. Quantity changes are never a diff.
7. Customer changed paper/thickness on purpose via a quote option: the diff resolves `customer_asked` with the quote option as evidence (preselect it when the quote option text contains the new value).
8. Two candidates from the same family: no agent auto-confirm; a human picks.
9. `order_items.product_options` holding JSON (NFC rows): parse both shapes.
10. Merged customers (`is_merged`): follow `merged_into` for identity.
11. Guard in `warn` mode must never throw from the DB trigger; it only logs.
12. Old orders without assignments: no backfill writes to `final_specs`.

## Build sequence

1. Migration `reorder-guard-1`: orders columns, diff table extension, functions (`detect_reorder`, `validate_build_sheet`, as-built writer), triggers, `agent_settings` row `{"mode":"warn"}`, RLS.
2. Parser fix (Part 7) + tests.
3. Data repair + backfill (Part 8), reporting counts.
4. Admin UI: OrderDetail banner + decision, diff chips, build-sheet form on OrderItemVendorTable, `↻` badges on order lists, Needs-you cards.
5. Wire `validate_build_sheet` into `vendor.assign` and the release/notify step (beside PLAN-1).
6. Vendor portal: repeat banner, build-sheet card, repeat acceptance checkbox → `vendor_readbacks`, email subject prefix.
7. Tests: the 0182 → 0545 replay (a new paid order for user d2a876a4… with the "No Foil" option must show the banner, produce diffs `edges foil→none` and `caliper ?`, and be blocked from release in `enforce` mode until resolved); a new-design customer passes after one click; a vendor accept on a repeat without the checkbox fails.
8. Run the full build and fix until it passes. Reply with: the migration name, the release point you wired, the backfill counts, the test count, and the rollback (drop triggers + set mode to `off`).

## Do NOT change

- The customer portal, checkout, quote pages and Stripe (customer-facing reorder UX is a separate job).
- PLAN-1/PLAN-2 behaviour and their override rules (only add alongside them).
- `proof_text_checks` / TEXT-CHECK logic.
- Pricing, ladders, invoices (the money card only asks; it never charges).
- Existing `final_specs` values on released assignments (no rewrites of history).
- Email infrastructure (use the existing vendor notification path).
- Do not publish.

## Future (NOT building now: REORDER-GUARD-2)

Structured proof spec block stored on `proofs` and shown to the customer at approval ("You're approving: 48pt · matte gold foil edges…"); proof-vs-order diff at approval with the invoice-or-write-off card; customer "Reordering?" prompt on the quote form and a one-tap reorder link in delivered emails; spec-change capture from customer messages and SMS.
