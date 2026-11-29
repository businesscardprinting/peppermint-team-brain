# Portals clean-up: status

Kickoff: `claude/kickoff/portals-harmonize-and-view-as-customer-kickoff.md`. Audit and proposal: `claude/portals/00-audit.md`. Austin approved the proposal and suggestions on 2026-10-03: "I trust you."

## 2026-10-03 (UTC)

**~04:15–04:35: Step 1, the audit, is done.**
- Read-only: code at `ed03f5d` plus database queries.
- Screenshots are deferred until View-as can be used on screen.

**04:38–05:12: Step 2, View-as (VA-1), is built. Commit `874c8cf`, 21.3 credits. Not published.**

*Database hook (live now):*
- `public.pp_view_as_pre_request` is set as `pgrst.db_pre_request` on `authenticator`.
- If the `x-pp-actas` header is absent, it returns immediately. If the header is present, it checks the session hash, that the actor is the requester, and that the actor still has an admin, owner or order_processor role. It then sets the JWT claims to the target customer and makes the request read-only.
- **Rollback:**

  ```
  ALTER ROLE authenticator RESET pgrst.db_pre_request; NOTIFY pgrst, 'reload config';
  ```

*Verified by me, 05:45:*
- The hook is configured as described.
- Anonymous REST reads return 200 (`graph_products`, `case_studies`).
- An anonymous request with a forged `x-pp-actas` gets 401 `view_as_session_invalid`, so it fails closed.
- The live site returns 200.

*Verified by Lovable with SQL test sessions:*
- The database answers as the target customer:
  - Ty: 1 order and 1 quote
  - Lillian: 2 quotes, 0 orders
  - Kayla: 240 orders
- Writes are refused, including writes inside RPCs.
- Another staff member can't reuse someone else's session key.

*App:*
- `useAuth().user` becomes the target customer; the real staff member is available as `actor`.
- The legacy `isImpersonating` branches were removed from the portal and vendor pages.
- A shared `WriteGuard` disables write controls in about 15 areas, with a tooltip.
- **Banner:** "Viewing as {name} (read-only) · Exit".
- **View-as buttons** are on the customer profile, quote and order pages.
- **Session history:** on the customer profile's staff activity card, and as a full list at `/admin/settings/view-as`, linked from Team.
- **Removed:** `VendorView` and the dead redirect routes.

*Open:*
1. **Nobody has checked it on screen yet.** Lovable couldn't sign in as staff.
   - **Austin's 1-minute test after publishing:** customer profile → View as customer, on your phone. Check the banner, the disabled buttons and Exit.
2. **Customer token columns are retired, not dropped.** A constraint forces them empty. Drop them after publishing.
3. **Read-stamp RPCs are refused under View-as**, as intended: `mark_customer_order_read` and `mark_customer_ticket_read`.
4. **`generate-quote-invoice` is on the read allow-list.** To be confirmed in PF-1.
5. **Customer order lists take about 2 s.** That's from the orders RLS policies, not the hook. PF-1 diagnoses it; any fix needs Austin's OK, because it touches orders RLS.

**~05:50: Step 3, PF-1 portal fix pass, sent. Build, no publish.**
- Message `umsg_01m404q19rfksv2r48939p0tq9`. Prompt: `claude/portals/lovable-prompt-PF-1-portal-fix-pass.md`.
- **Fixes:**
  - quote-number links
  - My Files showing all of the customer's files
  - upload-limit copy reading from the UPL-1 contract
  - one reorder path
  - `/review` token safety
  - Team items shown to team members only; Team proofing hidden
  - one Billing button
  - `page_views.user_id`
  - dead code removed
  - VA-1 follow-ups
- **Diagnosis only:** the 2 s orders RLS.
- Consultations is excluded, because CONSULT-1 (`claude/consultations/lovable-prompt-CONSULT-1-portal-recaps.md`, another chat) owns the Consultations page and its recaps.


**~05:50–06:3x: Step 3, PF-1, built.** Commit `d37076c`, 12.8 credits. Not published. All 11 items are done in preview, and I spot-checked the diff.

*What changed:*
- **Quote links:** quote-number URLs resolve. The lookup is scoped by RLS.
- **My Files:** shows quote, order and ticket attachments.
- **Upload limits:** read from the UPL-1 contract (250 MB, 40 files).
- **Reorder:** one path. `ReorderModal` was deleted.
- **Team:** items show for team members only. Team proofing is hidden, and checkout rejects its typed prices.
- **Billing:** one button.
- **`page_views.user_id`:** now recorded, checked on the server, and skipped during View-as.
- **Dead code:** removed.
- **View-as allow-list:** `generate-quote-invoice` confirmed read-only.
- **Write guard:** now also covers the confirm dialogs.

*/review was forgeable, and is now fixed:*
- **Before:** the server trusted the browser's base64 token. Portal reviews also never earned "verified" or the reward.
- **Now:** signed-in customers can review only their own delivered orders, checked on the server. Emailed links use a server-issued token valid for 60 days.

*Deploy note:* four edge functions are changed but **not deployed**: `submit-review`, `send-review-request`, `create-cart-checkout` and `track-event`. They must go live **together with the publish**, or portal reviews break. After Austin publishes, tell Lovable "deploy the PF-1 functions".

*Orders taking ~2 s (diagnosis only):*
- **Cause:** all 7 orders RLS policies run per row, including per-row function calls (an email match and a vendor product-name pattern). `order_items` "own items" re-runs the orders policies, and quotes add an email-match policy.
- **Proposed fix:**
  - make the vendor checks short-circuit for customers
  - evaluate the user once per query (wrap `auth.uid()` / role helpers in `(select …)`)
  - rewrite the `order_items` owner policy to check ownership directly
- **Expected result:** well under 0.5 s.
- **Status:** waiting on Austin's OK, because it touches orders RLS.

*Not done:* nobody has clicked through on screen yet.

**PH-1 drafted, not sent:** `claude/portals/lovable-prompt-PH-1-one-nav-and-home.md`. It covers:
- one nav on desktop and mobile
- Projects with All / Orders / Quotes filters
- one "Start a project" button (Studio, or "I have my files")
- Home with a "needs you now" task card, active orders, open quotes and quick reorder

It was held until Austin published and the on-screen View-as check was done; both happened 3 Oct, and it was sent (see below).

**~22:15: on-screen View-as check done** (Cowork live-chat chat, Austin's admin session in the built-in browser, test account Orders E2E Test / PP-2026-E2E977, 1280 and 1440 wide).
- The banner, read-only mode and Exit all work.
- **4 live bugs found:**
  1. The desktop sidebar renders two icon columns and clips the labels.
  2. The Home "Needs you" card shows raw `<p>` HTML.
  3. Order Details shows raw JSON specs (`{"paper":"Cotton 600gsm"}`).
  4. The order header says "Estimated completion Oct 8" while the thread says "ship Oct 10–14". It should be one range.
- **PH-1 sent** with these as PF-2 on top: `umsg_01m41w91ntexwrtkdxzpbzwdaz`. BUILD, no publish, after PRE-1.
- Orders Autopilot told by inbox note to stop opening with "Good news:".

## Next
1. Verify PF-1. Then Austin publishes; ideally one publish covers VA-1 + PF-1 + whatever else is queued. Then the on-screen View-as check on 3 customers at 1440 / 390, and the screenshot set.
2. **PH-1 harmonisation:**
   - one nav: Home · Projects (All / Orders / Quotes) · Files · Consultations · Support, plus an Account menu
   - Home as "needs you now"
   - Business account as a module

   Coordinate with the business-accounts thread (`claude/kickoff/business-accounts-pk-pilot-kickoff.md`), which owns the Business account module, and with CONSULT-1.
3. One Proof Room viewer and one approval path (with the checkout + Proof Room thread).
4. Vendor and Handy portals.

## Quick fixes that need no build
- **Done 04:40 UTC:** Suzanne Handy's `profiles.vendor_type` is now `'fulfillment'` (it was NULL).
- **Retire the "Handy Test" account.** It has a customer role.
- **Review the team with the spam-looking name** ("-ⒿⓃⒹ---…").
