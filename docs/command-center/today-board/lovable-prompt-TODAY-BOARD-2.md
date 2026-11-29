# TODAY-BOARD-2 · Fix the scoring bugs, group vendor chases, and finish TODAY-BOARD-1

BUILD only, do not publish. Migrations allowed (we are inside the 06:00–12:00 UTC window). No AI, no emails. This finishes TODAY-BOARD-1; reconcile `docs/today-board-1/schema.sql` into real migrations or delete the draft, so there is one source of truth.

## Why
Monday's board came out as 130 items, every one "Top client" and priority 1 (Francis: 92 items, 60 of them vendor chases). A list where everything is urgent is useless to the team. Cowork checked the data:

1. **Money is already in cents.** `orders.total_amount` / `total_amount_usd` are cents (PP-2026-0922 = 44500 = $445). `today_client_weight` and the builder multiply by 100 again, so lifetime totals and `amount_cents` are 100× too big (BTaktik shows $59,500). Fix every place in the today_* functions that does `*100` on order or quote totals. Check the quote amount column the same way before using it.
2. **`relationship_flag = 'none'` on all 10,886 profiles.** The tier rule treats any non-empty flag as top. Treat `null`, `''` and `'none'` (case-insensitive) as "no flag".
3. **Vendor chases are one row per order.** The spec said one per vendor per day. Group `vendor_readback` and `vendor_ack` into **one item per vendor**:
   - `item_key vendor_chase:<vendor_id>`
   - title "Chase <vendor> for read-backs: N orders"
   - `refs` = all the orders
   - `why` = the order numbers, oldest first (max 8, then "+N more")
   - score = the highest order score in the group plus 5 per extra order, capped at +25.
   Vendor names are fine on this staff-only page. Push text stays lock-screen safe (no vendor names).
4. **Small fixes:**
   - a consultation title showed "Andres Andres Toro": don't join first name + full name;
   - an empty `customer_label` (vendor_assign rows) falls back to profile full name, then company, then email local part, then the order number.

## Priority that means something
Keep the score formula, but set priority **by rank within each lane** after scoring:
- **Now (1):** the top 5 in the lane with score ≥ 70, plus any MAYDAY on a top-tier client (max 8 total).
- **Today (2):** the next 10.
- **If time (3):** the rest.
- Put the cut-offs (5 / 10 / 8) in `today_board_settings.weights` so Austin can tune them.
- Re-check that `top` is now rare (expected: a handful of customers, e.g. the 6 `vip_manual` profiles, ≥$5k lifetime and the top 5 by 3-year spend) and `big` = order ≥ $1,500 / quote ≥ $1,000.

## Stale signals
Exclude orders that are shipped, delivered, completed, cancelled, refunded or test, and orders with no activity in 60 days (count them in `stats.skipped_stale` so we can see them). Report how many each rule dropped.

## Finish the unfinished parts of TODAY-BOARD-1 (same spec, attached in the earlier message)
- **Quote candidates:** quote ≥ $1,000 or top client:
  - customer wrote last and waits > 2 h → "Answer <name>";
  - engaged then silent business day 3 → Text;
  - day 5+ → Call.
- **Vendor lane:** "Waiting: <reason>" items for vendor waits under mayday, grouped per vendor, `agent_mode auto`.
- **Agents lane:** one row per live autopilot that has work queued today (Quote Autopilot, Orders Autopilot, Reply Responder, Taskmaster), if a status source exists. Skip it if there's no clean source and say so.
- **`today_board_upsert_items(p_date, p_items jsonb, p_day jsonb)`** for the Taskmaster: service role only, enriches words, sets `enriched_at`, never reopens a ticked row, and `p_day` sets `next_best_action` / `away_note` / `notes`.
- **pg_cron:**
  - `today-board-build-daily` at `40 20 * * *` → build Berlin date + 1;
  - `today-board-refresh-30min` at `8,38 * * * *` → `today_board_refresh()`.
- **Pop-ups (Part 3b):** use the existing `notifyStaff()` / Desk push path with:
  - working hours from the roster;
  - one push per item per day;
  - at most 6 per person per day;
  - MAYDAY ignores the cap;
  - lock-screen-safe text;
  - and the "Turn on alerts" banner on `/admin/today` for people with no registered device.

## Reset Monday cleanly
The 1 Nov board was a test build, so every Monday item shows "Carried · 1 day". After the fixes:
- delete the 2026-11-01 and 2026-11-02 rows (days and items);
- build 2026-11-02 fresh, so `days_carried = 0` on Monday;
- then build it a second time to prove it's idempotent.

## Tests (run them and paste results)
- **SQL:**
  - idempotent build;
  - carry-over increments `days_carried` and keeps enriched words;
  - a cleared condition becomes `auto_done`;
  - a ticked item is never reopened by build, refresh or upsert;
  - tier rules: `'none'` flag is not top, cents are not ×100, vip_manual is top;
  - vendor grouping gives one row per vendor;
  - priority caps hold;
  - RLS: customer, vendor and anon see nothing; a designer can tick via the RPC.
- **UI** (staff session if you can sign one in, otherwise say so):
  - tick → done line appears; untick reverts;
  - 390 px has no horizontal scroll.

## Report
- For Monday 2026-11-02:
  - per lane, items by priority;
  - tier counts (top / big / standard);
  - `stats.skipped_stale`;
  - the top 10 (lane, score, tier, title, customer);
  - every Austin-lane item.
- `select jobname, schedule from cron.job where jobname like 'today-board%'`.
- Migration names, files changed, and anything still not done.
