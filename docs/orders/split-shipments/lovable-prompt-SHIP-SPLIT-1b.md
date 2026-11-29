# SHIP-SPLIT-1b · apply the parked SHIP-SPLIT-1 migration

Written 3 Nov 2026 ~15:00 UTC (Cowork, Austin chat: Francis can't save "Edit shipment" on PP-2026-0851). Window: 06:00–12:00 UTC. Sender: one-shot timer Wed 4 Nov 06:20 UTC (see `00-status.md`). Nobody else sends it.

## Why
SHIP-SPLIT-1's front end (Edit shipment dialog with item picker, "This completes the order → Delivered") is live, but its migration was parked in `.lovable/pending/ship-split-1.sql` and never applied. Every Save parcel / Add shipment now fails with:
`Could not find the function public.order_update_shipment(p_items, p_patch, p_shipment) in the schema cache`.
Checked 3 Nov 14:58 UTC: `shipment_items` table missing; `order_add_shipment`, `order_update_shipment`, `order_parcel_counts`, `order_item_coverage` missing.

## Prompt (send as is)
# SHIP-SPLIT-1b

BUILD only, do not publish, no code changes unless the migration itself fails.

The SHIP-SPLIT-1 admin UI is live, but its migration was parked and never applied, so "Edit shipment → Save parcel" and "Add shipment" fail with "Could not find the function public.order_update_shipment(p_items, p_patch, p_shipment) in the schema cache".

1. Apply `.lovable/pending/ship-split-1.sql` as a migration, unchanged (name it `ship_split_1`). If any statement fails, fix only that statement, keep the rest identical, and say what you changed.
2. After it applies, delete `.lovable/pending/ship-split-1.sql` (or move it into the migrations history) so it isn't applied twice.
3. Confirm with SQL and paste the results:
   - `select to_regclass('public.shipment_items')`
   - the identity arguments of `order_add_shipment`, `order_update_shipment`, `order_parcel_counts`, `order_item_coverage`
   - backfill counts: rows in `shipment_items`; order_items changed to `item_role='fee'` (list order numbers)
   - `select order_number, status from orders where order_number in ('PP-2026-0915','PP-2026-0851')` (0915 must stay `partially_delivered`)
4. Check the front-end call sites (`order_update_shipment`, `order_add_shipment`, `order_parcel_counts`) match the applied signatures exactly; if one doesn't, list it (don't change code).

Reply with: migration name, the SQL results above, anything you changed, and the rollback line from the top of the SQL file.
