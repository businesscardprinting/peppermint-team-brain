# VENDOR-PICKER-FIX-1 · Vendor dropdowns go blank, so staff can't release orders to Hank (or 4over)

BUILD only. Do not publish. Staff admin only; nothing customer-facing changes. **No migration** (it is outside the 06:00–12:00 UTC window, and none should be needed). No new AI, cron or edge function. Read `src/lib/vendors/AGENTS.md` and `src/components/AGENTS.md` first. Small, self-contained job: if HUMAN-FIRST-3 is also queued, this one only touches the files listed below.

## Why (Francis, admin, 29 Oct 2026, with a screenshot of PP-2026-0928)
> "Bug.. no drop down but currently assigned with Hank" · "I can't release some orders to hank please fix"

On the order page card **Production · Vendor Assignment** (`src/components/admin/OrderItemVendorTable.tsx`), the per-item vendor select is **empty** even though the item is assigned to Hank Team (the line under it says "Currently with Hank Team"). The bulk "Pick a vendor…" list is empty too, so Francis can't pick Hank for unassigned orders, and **Save & Notify Vendors** stays greyed out with no explanation. Orders stuck with an approved proof and no vendor today include PP-2026-0922 and RPP-2026-0638.

## Root cause (read the code, confirm it)
VENDOR-ROSTER-1 changed the option list to:
```ts
const newVendors = vendors.filter(v => activeIds.includes(v.id) && vendorLifecycle(undefined, v.id) === "active");
```
`activeIds` comes from the `activeVendorIds` server function (`src/lib/vendors/roster.functions.ts` → `loadRoster`). Three problems:
1. **Any failure or slowness of that call empties every vendor picker.** `.catch(() => setActiveIds([]))` swallows the error, and the initial state is `[]`. Francis is on a slow connection in the Philippines, and the worker had memory trouble on 28 Oct (PERF-SSR incident). DB data for Hank is fine (`profiles` bb14a30f, `is_production_vendor = true`, directory row `hank` active / shortlist / has email), so for Hank to vanish, the call must be failing or not returned yet.
2. **The currently assigned vendor is not guaranteed to be in its own select**, so Radix renders the select blank when the value has no matching item.
3. **`loadRoster` can never return 4over** (its portal profile `f040917b…` is `is_production_vendor = false` with an `@internal.printpeppermint.com` email, so it gets no `portal_id`), even though 4over is one of our two main routes. The same goes for any other no-login vendor.
`BulkAssignDialog.tsx` has the same dependency (`loadActive()` → empty list on error).

## Fix
1. **The option list must never depend on a network call succeeding.** Build the eligible list from data the page already has: the `vendors` prop (vendor-role profiles from `get_order_detail_admin`). Use one shared pure helper, e.g. `eligibleProductionVendors(vendors, companies, { currentIds, isOwner })` in `src/lib/vendors/roster.ts`, used by OrderItemVendorTable, BulkAssignDialog and ReassignControl:
   - Include: vendor-role profiles whose `vendor_companies.kind = 'production'`, including no-login internal vendors (4over).
   - Exclude from new work: `vendorLifecycle(...) !== 'active'` (CLF stays finish-only through the existing helper; the `lifecycle` column migration is still parked), test accounts (`vendor_companies.is_test_account`, `qa+` emails, "Peppermint Test …"; owner may still see test vendors), and fulfillment companies (Handy; kind `fulfillment`, which has its own hub flow).
   - Read `vendor_companies` (id, name, kind, is_test_account) with one small staff-readable query, or reuse an existing loader. No migration.
   - Label options with the company name when there is one ("Shenzhen DT Print (Hank)", "4over") rather than "4OVER (Internal — No Login)".
2. **Always include each item's current vendor in that item's select** (and in the bulk select when every item shares it), even if it is finish-only or missing from the eligible list. Mark it "(current)", plus the existing lifecycle chip when it isn't active. A select whose value is set must never render blank.
3. `activeVendorIds` / the roster becomes **optional ranking only** (e.g. order "Suggested" first). It runs in the background; if it fails, log through the existing diagnostics path and keep the list as built in 1. Never filter by it.
4. **Say why Save is disabled.** Under "Save & Notify Vendors", show one muted line when it's disabled: "Pick a vendor or change something above to save." When a save is refused (address gate, production-plan guard, payment gate, override reason, open STOP notice, lifecycle guard), show the reason **inline in the card** as well as the toast, so a slow toast can't hide it.
5. Same treatment in `BulkAssignDialog.tsx` (list from the shared helper, never empty because a call failed; show "Couldn't load vendors, retry" only if the profile read itself fails) and in `ReassignControl` (use the eligible list, not the raw `vendors` prop, so CLF and test accounts stop showing up there).
6. The server-side guard (`assertNewVendorWork`) stays exactly as is.

## Tests
- Pure helper: Hank + 4over + Vigor in; CLF out for new work but in as "(current)" on an item already assigned to CLF; Handy and test vendors out; owner sees test vendors.
- OrderItemVendorTable with `activeVendorIds` rejecting: the select shows Hank on an item assigned to Hank, and both selects list Hank and 4over.
- Disabled-reason line renders; a refused save shows the reason inline.
- Run the full build and fix until it passes.

## Reply with
Files changed, the root cause you confirmed (did `activeVendorIds` fail, and why, if you can tell from logs), and a screenshot of the card on PP-2026-0928 in preview showing Hank selected. Read-only check: list which staff-visible vendors the helper returns from live data.
