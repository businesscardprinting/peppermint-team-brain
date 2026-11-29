# Split shipments (SHIP-SPLIT-1) · status

Owner lane: orders / admin UI. Rule: `claude/agent-ops/override-2026-11-02-partial-tracking-never-ships-order.md`. Build prompt: `lovable-prompt-SHIP-SPLIT-1.md`. Fix prompt: `lovable-prompt-SHIP-SPLIT-1b.md`. Rollback: `rollback-ship-split-1.sql`.

## 3 Nov 2026 ~19:40 UTC: FIXED (migration applied)
- On Austin's go, Lovable applied the parked migration as `ship_split_1` (migration 0668, commit `c32ead0d`, 9.0 cr total over 2 messages). One change from the file: `shipment_items` uses plain ID columns (no FKs, PostgREST ambiguity guard) with AFTER DELETE cleanup triggers `trg_shipments_delete_items` and `trg_order_items_delete_shipment_items`.
- Cowork verified: `order_update_shipment` / `order_add_shipment` / `order_parcel_counts` / `order_item_coverage` exist; `shipment_items` = 64 rows; fee lines = PP-2026-0900 "Shipping Upgrade", PP-2026-0915 Delivery 1 + 2; 0915 still `partially_delivered`. Front-end call signatures match (Lovable checked `shipments.server.ts` 53/70, `useParcelTally.ts`).
- Edit shipment / Add shipment should work now; not yet tried by a person on screen.
- Morning timer `trig_01W7M7Sxiw2p8oRrrZxinian` deleted.
- Rollback: run `rollback-ship-split-1.sql`, plus `drop trigger trg_shipments_delete_items on shipments; drop trigger trg_order_items_delete_shipment_items on order_items;`.

## Still open
1. **PP-2026-0851** can't go to Delivered until the false 50/50 deposit flag is off (`orders_rules26_status_guard` SHIP_BLOCKED). Customer paid in full 17 Oct. Austin/Francis: order page → turn off 50/50 deposit → Status Delivered. Agent writes to that money flag were refused by the safety check. Same flag on 0777, 0844, 0874, 0886, 0896, 0918, 0946, RPP-0638 (waits on the 0844 audit go, ACTIVE-BOARD "Waiting on Austin" item 2).
2. **`.lovable/pending/ship-split-1-data.sql` not run:** assigns 100 catalogues to each of PP-2026-0915's two pending FedEx parcels. Check which order line it targets (both 0915 delivery lines are now `fee`) before running; or Francis assigns items in the Edit shipment dialog when the tracking arrives.
3. Francis: retry Edit shipment on any open parcel and report anything odd.

## History
- 3 Nov ~17:35 UTC: Cowork's own direct apply was refused by the session safety check ("Production Deploy"); rollback defs saved first.
- 3 Nov ~15:00 UTC: found the SHIP-SPLIT-1 front end live with its migration parked in `.lovable/pending/ship-split-1.sql`; every Save parcel / Add shipment failed with "Could not find the function public.order_update_shipment(p_items, p_patch, p_shipment) in the schema cache".
