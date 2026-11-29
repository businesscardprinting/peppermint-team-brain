# QUOTE-BRIDGE · paid custom quotes → 4over by API (opened Fri 13 Nov 2026)

**Owner:** Cowork, Austin chat "4over API — finalize + test so Francis stops keying". Parent lane: `claude/vendor-api/00-status.md`. E2E plan: `claude/vendor-api/e2e-order-test/00-status.md`.

## Where things stand (live DB check, 13 Nov ~08:00 UTC)
- 4over-assigned orders, last 30 days: **71** (34 from paid quotes, 37 site/holdover/reorder). **All keyed by Francis by hand.**
- `vendor_api_jobs` = **0 rows ever**. The bridge has never placed a real order. E2E-ORDER-1 never ran.
- Live server ↔ 4over works: price calls today 07:15, poll every 2 h, weekly full sync ok (8 Nov).
- Code is live: admin "Send to production partner" panel on every order (`ProductionBridgePanel`), agent ops `vendor_job.draft/quote/upload/submit/status`, address guard, caps.
- `vendor_api_settings`: auto_submit **off**, agent cap $50/job, staff cap $300/job, $500/day, test_mode off.
- `vendor_product_map`: 28 rows, all Quick Ship / Majestic slugs. **Missing the bread-and-butter quote recipes:** plain 20pt soft touch 4/4 (vendor 16pt suede), 16pt matte, 16pt silk, 18pt kraft BC, 18pt natural BC, 9×12 folders.

## The gap (why quote orders can't flow today)
Self-serve orders carry a product slug → `vendor_product_map` → UUIDs. Paid quotes carry free-text `final_specs` (build-sheet). The panel asks staff for raw Product / Runsize / Colorspec / Turnaround UUIDs and comma-separated option UUIDs. Nobody can use that, so Francis keys at 4over.com instead.

## Proposed flow (to agree with Austin)
1. Quote paid → order (exists).
2. Vendor = 4over assigned, `final_specs` written (exists, Orders Autopilot).
3. Proof approved → package published (exists).
4. **NEW recipe match:** server-side rules (no AI tokens) read `final_specs` (stock, size, print, finish, qty, names) and pick one of ~12 named house recipes; fill product/runsize/colorspec/turnaround/options. No confident match → Needs-you "pick a recipe" with plain-English names.
5. **NEW auto-draft** on package publish: files mapped by plate name (FRONT_1-CMYK → front, BACK_1 → back, RAISED-UV / FOIL masks → the vendor's mask slots from `/requirements`; multi-name → set_001…N), ship-to and service from the order.
6. Live quote + **margin check** (vendor total vs customer paid; hold if under the floor).
7. Submit: phase 1 = Francis/Austin clicks one button; phase 2 = `auto_submit` for matched recipes under the cap.
8. Job # → `orders.vendor_job_number` → ship window → customer note (existing vendor-release policy §6).
9. Poll → tracking → shipped email (exists).

## Next
1. Austin: OK the shape + the recipe list.
2. Write + send `lovable-prompt-RECIPE-BOOK-1.md` (recipe table, resolver, plain-name dropdown, auto-draft, file auto-map, margin check).
3. First real job through the panel on the next simple 4over quote order (Francis watches instead of keying).
4. Then switch on auto-submit per recipe.
