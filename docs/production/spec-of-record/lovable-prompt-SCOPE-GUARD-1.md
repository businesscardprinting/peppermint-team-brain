# SCOPE-GUARD-1 · What was sold is what gets proofed, built and costed; any change is priced and invoiced; complex jobs get a spec-lock call; four sign-offs before the point of no return

BUILD only, do not publish. One job. Token: SG1-4QK8. Runs AFTER REORDER-GUARD-1 and REORDER-GUARD-2. Reuse their diff rows, `build-sheet/1`, `proofs.spec_block`, the money card and the `agent_settings.reorder_guard` mode flag. If RG-2 isn't in the codebase, reply "SG-1 waiting for RG-2" and stop.
**HELD for Austin's go (30 Oct). Not sent.** Rules: `claude/agent-ops/override-2026-10-30-call-gate-and-four-checkpoints.md`, `claude/agent-ops/override-2026-10-30-brand-blues-pantone-one-design.md`.

> **Why (PP-2026-0882, Donald @ Kenosis).**
> - He paid $950 at 19:43 UTC on 21 Oct for the OLD option: letterpress logo, gold edges, **kraft** envelope.
> - Five hours earlier he'd asked for an ivory envelope and a blind emboss, so the paid order line was stale from minute one. Checkout flagged `intent_mismatch` (emboss); nobody handled it.
> - After payment he added two gold foil borders, an ivory cotton envelope and a new print position on the envelope front. Nothing priced the change.
> - Proof V2 then added more on its own: a printed card back, several options/pages, and a metallic foil logo. None of it was paid for or asked for.
> - The proof's spec text was retyped by hand and wrong: "16pt" envelope, "PMS 171M", "no deboss" on a letterpress card.
> - We never had a production cost. Both vendor quote requests went unanswered, and Hank answered 10 of 317 VQRs in 30 days.
> - He asked for a human call twice; one booking was missed and there's still no recap of the call that did happen.
>
> RG-1/RG-2 catch thickness, edges and proof-vs-order drift. They don't count the **elements and designs that were sold**, don't **price** added elements, don't require a **real cost**, don't force a **call** on complex jobs, and don't make each team **sign** their checkpoint.

**Design quality directive:** staff side, Linear-grade (one card, one decision). Customer side, Print Peppermint premium. Firewall: no vendor names, costs or locations customer-facing. **Don't be anal:** simple, unchanged jobs pass every checkpoint in one click; only open diffs and triggers stop a job.

## Verify first
Before building, read these and extend them; don't duplicate:
- `quote_requests.options` (specs, choices), `order_items.product_options`, `number_of_sets`, `job_specs`/`job_spec_versions`, `orders.intent_mismatch`
- RG-1 diff rows and `validate_build_sheet`; RG-2 `proofs.spec_block` and the money card
- `order.amend` (Ops Bus) and the amendment/balance pay flow; `vendor_quote_requests`
- `order_item_vendor_assignments` (cost fields), `cost_observations`, `orders.margin_snapshot`, `operational_alerts`
- `consultations` (status, notes, notes_summary), `/book`, the vendor portal packet route

## Part 1 · Sold elements are data
1. Add `sold_elements jsonb` to each quote option (written by `quote.set_options`, back-filled by a parser from the option's specs text). Copy it onto `order_items` at checkout.
   - Shape: `{designs: {card: 1, envelope: 1}, elements: [{piece, side, process (letterpress|offset|digital|foil|deboss|emboss|edge|liner|stock), colours[], foil_code, location, note}]}`.
   - Example 0882:
     - card/front/letterpress/[7546U, 5405U]/logo
     - card/front/letterpress/[7546U]/rule
     - card/edges/foil/171M
     - card/back/none
     - envelope/stock/kraft
     - envelope/flap/letterpress/[7546U, 5405U]
     - envelope/inside/liner
2. Show it on OrderDetail as a compact "Sold" list beside the build sheet.

## Part 2 · Add-on price table (Austin owns the numbers)
1. New table `scope_addon_prices`: `process, piece, qty_tier, price_cents, note, updated_by`. Admin-only edit (Austin). Seed rows as DRAFT, flagged "Austin to confirm":
   - extra foil element/side +$100 @100
   - foil edges +$125
   - painted edges +$75
   - extra spot colour per location +$50
   - envelope stock upgrade +$50
   - printed back side +$75
   - extra design (per additional design) +$95
2. No agent can write this table.

## Part 3 · Changes are priced the moment they're applied
When any RG diff resolves as `customer_asked`, or "Proof is right", and adds an element that's not in `sold_elements`:
1. Draft an amendment from `scope_addon_prices` (sum per added element, per qty tier). Store it as `scope_amendments` (`order_id, elements_added jsonb, suggested_cents, status draft|approved|sent|paid|waived, approved_by, waived_reason`).
2. Put a Needs-you card for Austin: "Donald @ Kenosis added 4 things after paying (gold rule on card, gold rule on envelope, ivory cotton envelope, front corner logo). Suggested +$300. [Approve & send] [Edit] [Waive]".
   - Approve calls `order.amend` and sends the pay link in the order thread (owner's voice).
   - Waive needs a reason.
3. Removed elements don't auto-credit. Show them on the card for Austin's call.

## Part 4 · Proofs can't add scope
1. On proof upload, compare the proof's `spec_block` elements and design count with `sold_elements` plus approved `scope_amendments`.
2. An element or design that isn't covered is an `out_of_scope` diff row, with [Remove from proof] or [Price it] (Price it → Part 3).
3. A proof whose file has more than one option per piece is blocked unless a paid "extra design" element exists. Detection:
   - the uploader declares "options in this proof: N" (default 1);
   - and a text check for `Option [2-9]` / `Concept [B-Z]` in the PDF text layer.
4. `spec_block` text on the proof PDF is generated from the build sheet. Retire free-typed spec text on agent-built proofs. Validator rejects:
   - an envelope caliper over 8pt;
   - `PMS` followed by a foil code (`\d{3}(-\d+)?M`);
   - "no deboss/emboss" when the build sheet has letterpress or deboss;
   - a stock colour word that contradicts the build sheet (kraft vs ivory/white).

## Part 5 · A real cost before release
1. Every order line needs a vendor cost before `vendor.assign` release:
   - `order_item_vendor_assignments` cost, or a `cost_observations` row tied to the line;
   - entered by Francis/Austin, or by the vendor portal.
   - Respect the mode flag: `warn` logs `release_without_cost`, `enforce` blocks.
2. Low-confidence quotes: a VQR unanswered after 48 h raises a Needs-you card for Francis: "Get Hank's price for PP-…: one locked spec, pasted ready for WhatsApp". Include a copy button with the vendor-ready spec from the build sheet.
3. At release, write `orders.margin_snapshot` (price incl. amendments, cost, ratio). If the ratio is under 2.5×, add a Needs-you card for Austin.

## Part 6 · Stale spec at checkout
1. At checkout, compare the paid option's `created_at` with the customer's latest message on that quote, and check for any open requote or thread hold. If the customer wrote after the option was built, or a requote was pending, set `orders.spec_stale_at_checkout = true` and open a `customer_asked` diff for each message after the option, with the excerpt.
2. `orders.intent_mismatch` (already detected) must be handled before proof V1 goes to the customer: [Apply to spec] or [Not a change, with reason]. Respect the mode flag.

## Part 7 · Spec-lock call gate (complex jobs only)
1. `order_complexity` (computed, recomputed on every spec, diff or message change). The call is required when any is true:
   - 2+ resolved or open `customer_asked` diffs after payment;
   - a multi-piece set (2+ distinct `designs` pieces) with any post-payment diff;
   - 3+ special processes on one piece AND an open diff;
   - a customer message matching `\m(second[- ]guess|not sure|unsure|talk to (a|your) (designer|person|human)|human interaction|call)\M`;
   - `spec_stale_at_checkout`.
2. When required: an amber "Spec-lock call needed" banner on the order, and the Orders Autopilot asks for the call once (book link, Austin or Bailey).
   - Proof drafts can still be made.
   - Approval and release are blocked (respect the mode flag) until a `consultations` row for the order is `completed` AND a recap is posted. The recap is a structured "Locked spec" note: elements, price difference, who agreed. It becomes `job_spec_versions kind='locked'`.
3. Escape hatches:
   - The customer declines a call → staff send the written locked spec as "please confirm", and the customer's written yes (picked as evidence) satisfies the gate.
   - 2 business days without a booking → Needs-you card for Bailey to phone.
   - Admin override with a reason (Austin only).
4. A `possible_no_show` with no notes after 30 min blocks nothing new, but posts "call outcome missing" to the owner's daily list until resolved.

## Part 8 · Four sign-offs before the point of no return
On OrderDetail, a 4-step "Checks" strip. Each step is a one-click tick for clean orders and lists open issues otherwise. Ticks are stored in `order_checkpoints` (`order_id, step, signed_by, signed_at, snapshot_hash, note`). Re-sign is required if the spec hash changes afterwards.
1. **Sold** (auto): `sold_elements` + approved amendments cover the locked spec, and the amendment is paid or waived.
2. **Designer**: proof `spec_block` = locked spec; designs per piece = sold. Signed by the assigned designer (human). Agents can prepare but not sign.
3. **Order processor**: the order line text matches the approved proof (offer [Rewrite line from locked spec]), cost entered, invoice total right. Signed by Francis or Austin.
4. **Vendor read-back**: in the vendor portal, the packet shows the build sheet next to the approved proof raster. The vendor ticks each row (stock + thickness, per-side processes + colours, foil codes, edges, pieces, quantities) or raises a mismatch. A mismatch reopens step 3.
   - **Plates/dies may not start until step 4 is ticked (the point of no return).** Show "Locked for production" with the date.
   - Respect the mode flag; `enforce` blocks `vendor.release_to_plates`.
   - Agents can never sign steps 2–4.

## Part 9 · Data repair
- Back-fill `sold_elements` for open paid orders (not released) from the parser. Report counts and parse failures.
- Compute `order_complexity` and `spec_stale_at_checkout` for open paid orders. Report how many need a call.
- PP-2026-0882:
  - `sold_elements` as in Part 1;
  - open `customer_asked` diffs for the 4 added elements, evidence = order message 21 Oct 22:24 UTC;
  - `spec_stale_at_checkout = true` (kraft line vs his 14:22 UTC ivory ask);
  - a `scope_amendments` draft at +$300 (status draft, Austin to approve);
  - call gate required.

## Tests
- Replay 0882:
  - stale-at-checkout flagged;
  - 4 added elements → amendment draft +$300 → Needs-you card;
  - call gate on; approval blocked until the consultation is completed with a recap.
- A proof with "Option 2" text → blocked. Envelope "16pt" → validator error. "kraft" on the proof vs ivory in the build sheet → error.
- Release with no cost: warn logged; blocked in enforce mode.
- Vendor mismatch at read-back reopens step 3.
- A simple unchanged order passes all 4 steps with one click each.
- RG-1/RG-2 tests still pass.
- Run the full build and fix until it passes. Reply with the migration name, files, test count and rollback.

## Do NOT change
Checkout/Stripe, pricing ladders, quote send logic beyond writing `sold_elements`, email infrastructure. Vendor portal: only add the read-back panel (Part 8.4) on top of RG-1's packet view. Do not publish.
