# REORDER-GUARD-2 · The approved proof carries the spec, customer asks land in the order, and customers can say "reorder" in one tap

BUILD only, do not publish. One job. Token: RG2-9M3T. Runs AFTER REORDER-GUARD-1 (reuse its diff rows, build sheet schema `build-sheet/1`, `reorder_status`, and the `agent_settings.reorder_guard` mode flag; if RG-1 isn't in the codebase yet, reply "RG-2 waiting for RG-1" and stop).
Self-guard: if you start this job after 11:00 UTC, reply "REORDER-GUARD-2 deferred" and stop without edits.

> **Why.** On PP-2026-0545 the customer asked twice in the order thread for gold edges, her proof v3 showed gold edges, and she approved it. But the order line still said "Edges: Standard (No Foil)" and nothing compared them. Her texts ("same material as the previous order", deboss line widths "like my order from 2019") went to separate SMS tickets and never reached the order. The proof is a PDF, so the spec she approved isn't stored as data anywhere (`proofs.compare_payload` is set on 1 of 1,552 proofs). And customers almost never tell us it's a reorder in a way the system can read: the portal Reorder button has 0 uses.
>
> **House rule:** the approved proof beats the order line. If the approved proof lists a spec the order doesn't (edges, thickness, paper), the order, the build sheet and the invoice are updated before release, and any upgrade is either invoiced or written off on the record. Never silent.

**Design quality directive:** staff side, Linear-grade (one chip, one decision). Customer side, Print Peppermint premium: calm, editorial, Apple-like clarity with warmth. No discount vibes, no orphaned words, balanced rows, tokens only. Customers see rasters only, never source files. Firewall: no vendor names, production locations, costs or partners anywhere customer-facing.

---

## Verify first
`proofs` (`file_path`, `version`, `approved_at`, `approved_by_*`, `approval_evidence_quote`, `snapshot_path`, `snapshot_sha256`, `compare_payload`, `is_draft`, `review_hold`), the proof upload flow (staff + agent), the customer proof approval page, `customer_conversations` (source `gv_sms_email`), `customer_phone_aliases`, `email_aliases`, `CustomerReorderDialog`, `email_reorder_link()` and whether a `/ro/<token>` route exists, the quote request form + Studio intake, the shipped/delivered email templates, RG-1's diff rows and `validate_build_sheet`. Extend; don't duplicate.

## Part 1 · Every proof carries a structured spec block

1. Add `proofs.spec_block jsonb` (nullable) + `proofs.spec_block_hash text`. Shape: the customer-safe subset of `build-sheet/1`: size, corners, qty, stock, caliper_pt, caliper_mm, front, back, foils (finish + colour, no internal codes), edges, special, plus `repeat_of_order_number` when the order is a reorder.
2. On proof upload (human or agent), show a compact "Spec on this proof" form **prefilled** from the order's build sheet → working job_spec → reorder baseline. The uploader confirms with one click or edits. Agents fill it from the same sources.
3. A proof can't be sent to the customer without a confirmed `spec_block` (respect the `reorder_guard` mode: `warn` logs `proof_spec_missing`, `enforce` blocks). Thickness must be a number.

## Part 2 · The customer sees exactly what they're approving

On the customer proof approval page, beside the proof raster, a clean "What you're approving" list:
```
Size          3.5 × 2 in, square corners
Paper         Racing Green uncoated
Thickness     48pt (1.2 mm)
Front         Matte gold foil, blind deboss
Back          Matte gold foil
Edges         Matte gold foil
Quantity      250
```
- For a reorder: a line above it, "Made to match your June 2026 order (PP-2026-0182)", and any changed row tagged "changed at your request".
- On approval, store `spec_block_hash` in the approval evidence (alongside the existing approval fields) so we can prove which spec was approved.
- Mobile-perfect, equal row heights, no orphans. Uses existing proof page components and tokens.

## Part 3 · Approval compares proof vs order vs build sheet

On proof approval (and again at release):
1. Compare the approved `spec_block` with the order's working spec / `order_items.product_options` and the build sheet, field by field.
2. Each mismatch becomes an RG-1 diff row with `source='proof_vs_order'`. The resolve buttons are: **"Proof is right: update order + build sheet"** (default, house rule), **"Order is right: proof was wrong"** (this reopens the proof), or **"Customer asked"** (with evidence).
3. Choosing "Proof is right" on a paid-for upgrade (edges, thicker stock, extra foil, extra side): create the Needs-you money card from RG-1 ("Invoice $X difference or write it off"). For 0545 that would have been +$132 for edges.
4. Open diffs block release through `validate_build_sheet` (mode flag respected).

## Part 4 · Customer asks land on the order, whatever the channel

1. **Texts on the order page:** a collapsed "Texts from this customer" panel on OrderDetail lists `customer_conversations` matched to the customer by phone (`customer_phone_aliases`, `orders.phone`, `profiles.phone`) or email in the last 90 days, newest first, with a count badge when unread since the last staff view.
2. **Possible change requests:** a server-side scan (trigger on insert into `order_messages` where the author is the customer, and into `customer_conversations`) for customers with an order that is paid and not yet released or shipped. Regex, no AI: `\m(edge|edges|thick|thickness|\d+\s?pt|caliper|paper|stock|foil|colou?r|pantone|size|corner|deboss|emboss|letterpress|same as|like (my|the) (last|previous|old)|from 20\d\d)\M`. A hit creates an RG-1 diff row with `field='customer_request'`, `current_value` = the message excerpt, and `evidence_ref` = the message. UI chip: **"Customer asked about the build: not in the order yet"** with **[Apply to spec]** (opens the spec editor prefilled with the excerpt beside it) and **[Not a change]** (one click). It blocks release (mode flag respected). One open row per message; multiple customer orders → the row goes on each open order with a note.
3. Agents (Orders Autopilot, Reply Responder) must resolve or escalate these rows; they may not mark "Not a change" when the excerpt contains `edge|thick|pt|paper|stock|foil`.

## Part 5 · Customers can say "reorder" without knowing they should

1. **Quote form and Studio intake:** if the visitor is signed in and has shipped orders, show a quiet row under the email field: "Reordering something we've made for you?" with up to 4 thumbnails of their past approved proof rasters (`snapshot_path`), each with the date. Picking one sets `quote_requests.reorder_of_order_id` (add it, uuid, nullable) and shows "We'll match it exactly: same paper, thickness and finishes. Tell us anything you'd like changed." When that quote converts, the order gets `is_reorder=true`, `reorder_of`, `reorder_status='reorder_same_art'` (decided_by null, note "customer chose on quote form") and RG-1's baseline/diff runs.
2. **`/ro/<token>` reorder page** (from `email_reorder_link`): if the route doesn't exist, build it. It shows the past card raster, the "Same as last time" spec list (customer-safe), a quantity picker using the existing reorder pricing logic in `CustomerReorderDialog`, a "Change something?" note field (which becomes a `customer_asked` diff with evidence), and a primary Buy button (existing CTA component). It reuses the portal reorder creation path; it doesn't duplicate it.
3. **Delivered email:** add one understated line with the `/ro/` link: "Need more? Reorder these in one tap." Use the existing template system; no new sender.
4. **Customer portal:** on shipped/delivered orders, give the existing "Reorder this" button primary visual weight (existing BuyButton/GoButton conventions, text-only label).

## RLS
- `proofs.spec_block`: staff write. The customer reads their own order's approved/sent proof through the existing proof page access path. Vendors read it through the packet route.
- `quote_requests.reorder_of_order_id`: written by the intake function (SECURITY DEFINER, validates that the order belongs to the matched customer). Never trust a client-supplied order id without that check.
- The customer `/ro/` page is token-scoped. Show nothing beyond that order's rasters, customer-safe spec and price.

## Edge cases
1. A typed email matches a customer but the visitor isn't signed in: never show thumbnails (a stranger could type someone's email). Show only a text prompt, "Reordering? Sign in to pick your card, or mention your old order number", with the existing magic-link sign-in. Thumbnails appear for signed-in customers only.
2. Customers with many past designs: show the 4 most recent distinct designs (by family + artwork), with "See all" linking to the portal.
3. Proof uploaded for a non-card product: `caliper_pt` may be `gsm`/`material_thickness_mm`; edges `n/a`.
4. A text arrives after release: the chip still appears (no block), plus an urgent Needs-you card "Customer asked about the build after it went to the vendor".
5. Regex noise ("thanks again, love the colour"): the one-click "Not a change" keeps it cheap. Log hit/dismiss counts so we can tune.
6. Legacy proofs without `spec_block`: no retroactive requirement; the approval page simply omits the list.

## Build sequence
1. Migration `reorder-guard-2`: `proofs.spec_block`, `spec_block_hash`, `quote_requests.reorder_of_order_id`, scan triggers, RLS.
2. Proof upload spec form + send guard.
3. Customer approval page spec list + approval evidence hash.
4. Approval-time diff → RG-1 diff rows + money card.
5. OrderDetail texts panel + customer-request chips.
6. Quote form / Studio reorder row, `/ro/` page, delivered-email line, portal button weight.
7. Tests: replay 0545 (proof spec shows gold edges, order says none → open `proof_vs_order` diff; "Proof is right" creates a +$132 money card); her SMS "please confirm the gold edge trims" → customer_request chip; an anonymous email match shows no thumbnails; `/ro/` creates a reorder with `reorder_of` set.
8. Run the full build and fix until it passes. Reply with the migration name, files touched, test count and rollback.

## Do NOT change
Checkout/Stripe, pricing ladders, the TEXT-CHECK logic, RG-1's gate logic (only feed it), email sender/infrastructure, the vendor portal (RG-1 owns it). Do not publish.
