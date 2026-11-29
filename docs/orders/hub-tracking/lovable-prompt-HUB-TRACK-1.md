# HUB-TRACK-1 · Group-box tracking: vendor Shipping List in the portal, sheet bridge, order ETA

BUILD only. Do not publish. No AI/model calls anywhere in this job. One additive migration (apply 06:00–12:00 UTC; if you start after 11:30 UTC park it in `.lovable/pending/hub-track-1.sql` and tell me).

## Why
Our China vendor (Hank, vendor_id `bb14a30f-c19a-4756-ad3b-d83be42b3b06`) ships finished jobs to Handy Bindery (Clinton Twp, MI) in group boxes: one DHL waybill, several cartons, 5–15 orders. When a customer asks "where is my order?" near the end of the wait, we need to answer in one query: is it still at the vendor, in a box on its way to Handy, at Handy, or shipped to the customer, and when it will land.

The portal already has this: `vendor_shipments` + `vendor_shipment_orders`. Hank used it from March to 9 June 2026, then went back to a Google Sheet ("Shipping List", tab 工作表1). **Before building, find the existing vendor-portal shipment UI, work out why it is slower than his sheet, and tell me in your reply.** Likely causes: one order at a time, English only, no cartons/weights, picking orders from a long list.

His sheet columns (row per order; date/carrier/waybill/total weight and carton cells are merged across rows):
`DATE | EXPRESS COMPANY | TRACK NO. | TOTAL WEIGHT | CASE No. (①②③ or A/B/C) | SIZE (55*43*39CM) | WEIGHT(KG) per carton | ORDER NO. (PP626, RPP539, PP303（part）, PP678-1/2(thank you card）) | (amount, e.g. $25, meaning unconfirmed) | | note (e.g. 写成753 = "written as 753", a mislabel)`

I backfilled 13–28 Oct from that sheet today (6 boxes, 58 order links, notes in `vendor_shipments.notes`). Keep those rows; migrate their carton and order details into the new structure where you can parse them from the notes. Don't touch the March–June rows except to set `source='portal'`.

## 1. Schema (additive)
- `vendor_shipment_cartons`: id, vendor_shipment_id (FK cascade), case_label text, size_cm text, weight_kg numeric, created_at.
- `vendor_shipment_orders` add: carton_id (FK nullable), is_partial bool default false, part_label text (e.g. "1/2", "part"), label_alias text (what the physical label says when it's wrong, e.g. "753"), vendor_note text, vendor_amount_usd numeric (keep it; meaning to be confirmed with the vendor, never shown to customers), source text default 'portal'.
- `vendor_shipments` add: source text default 'portal' ('portal' | 'sheet_sync' | 'admin' | 'backfill'), eta_hub date, tracking_last_status text, tracking_last_at timestamptz, exception text, received_by text.
- RLS: vendor sees and edits only their own shipments (`vendor_id = auth.uid()`), and edits only within 72 h of creation. Handy role can read shipments to Handy and set `actual_arrival` / `received_by` / `exception`. Admin: full.

## 2. Vendor portal: "发货清单 Shipping List" (Chinese first, English beneath, like the rest of the vendor portal)
- List of the vendor's boxes, newest first: date, waybill, cartons, order count, status (in transit / received at Handy / exception).
- **New box form, as fast as the sheet:** date (default today), carrier (default DHL), waybill no., total weight. Then cartons (add carton → label, size, weight). Each carton gets orders via a type-ahead over **this vendor's open assignments only**: typing `626` matches PP-2026-0626, `rpp539` matches RPP-2026-0539. Per order line: part toggle + part label, optional note, optional "label says" alias.
- **Paste from sheet:** a textarea where Hank pastes rows straight from his Google Sheet (tab-separated). Fill merged cells down, parse ①②③/A/B/C, strip `（part）` / `-1/2` / `(thank you card)` into part fields, match order numbers. Show a preview table (unmatched orders in red with "not one of your open orders"). Confirm saves.
- Guards: the same waybill can't be entered twice (offer "add to existing box"). Warn when an order is already in another box (partials allowed).
- Saving inserts `vendor_shipment_orders`, so the existing `ops_order_event_emit` trigger fires `shipped_to_hub`. Keep that.

## 3. Sheet bridge (so nothing depends on Hank changing habits on day one)
- Edge function `vendor-sheet-sync`, pg_cron every 2 hours: fetch `https://docs.google.com/spreadsheets/d/1LRaNTlnkW88LFWMVygq5BqiHggWxOBSao-O8UuOoCd0/export?format=csv&gid=0`, run the same parser as the paste box, upsert by (waybill, order). `source='sheet_sync'`. Never delete, never overwrite a portal-entered row.
- If the fetch fails or the sheet isn't link-readable, write one `ops_events` row `vendor_sheet_sync.failed` per day (not per run) and stop. No AI, no retries loop.
- Admin setting to turn it off once Hank uses the portal.

## 4. Order ETA (deterministic SQL function, no AI)
`order_hub_eta(p_order_id uuid)` returns jsonb:
- `stage`: at_vendor | in_transit_to_hub | at_hub | shipped_to_customer | delivered (from vendor_shipment_orders / vendor_shipments.actual_arrival / orders.shipped_at / delivered_at).
- `box`: waybill, carrier, tracking_url, shipped_at, cartons, partial flags, other orders in the box.
- `eta_hub`: actual_arrival if set; else shipped_at + 2 business days (observed Oct 2026: 13→15 Oct, 19→21 Oct). Keep that "2" in a settings row.
- `eta_handy_dispatch`: hub date + 1 business day.
- `eta_customer`: a date **range** per the order's shipping service from Clinton Twp, MI: UPS Ground by destination (use any transit-zone logic we already have; otherwise 1–2 business days MI/neighbouring states, 3–4 central, 4–5 coasts/West), 2nd Day +2, Next Day +1. If stage = at_vendor: use `vendor_assignments.estimated_ship_date` (or today if past) + next likely box date + the chain above, and set `confidence: low`.
- `late_at_vendor`: true when stage = at_vendor and estimated_ship_date < today.
- `customer_line`: one customer-safe sentence. **Firewall: never mention the vendor, China, DHL, waybills, boxes, cartons or Handy by name.** Use "finishing in the pressroom", "on its way to our shipping department", "at our shipping department, being packed for UPS", "with UPS, tracking …". Ranges only, never one promised day.

## 5. Handy portal: inbound boxes
- "Inbound" tab: boxes headed to Handy, with orders and cartons. **Received** button sets `actual_arrival = today` and `received_by`; the existing trigger then emits `hub_received` for every order in it. **Problem** button sets `exception` (e.g. "DHL attempted, we were closed").
- Show label_alias warnings in red: "Pack labelled 753 = PP-2026-0723."
- No prices or costs on this tab.

## 6. Admin
- `/admin/vendor-shipments`: all boxes, filters (in transit / at Handy / exception / vendor), expand to orders. Admin can add/edit boxes too (`source='admin'`).
- Order page: a compact "Box" fact in the facts column (HUMAN-FIRST-3 is building that column, so put it there and don't build a second one): stage chip + waybill link + ETA hub + customer ETA range. Show `customer_line` with a copy button.
- **Late at vendor** list (also a Needs-you rule, SQL only): Hank orders with estimated_ship_date < today and in no box. Today that is 12 orders, PP-2026-0659 among them.
- Exception rule: a box with `exception` set, or in transit longer than eta_hub + 2 business days → Needs-you card for Francis the same day.
- Expose `order_hub_eta` to the agents: add it to `agent_quote_context`/order context and as a Bob tool `order.hub_eta` (read-only), so the Orders Autopilot, live chat concierge and Bob all answer "where is my order" from the same function.

## 7. Carrier tracking (optional, only if a key exists)
If a `DHL_API_KEY` secret already exists, add a poller (every 4 h, in-transit boxes only) that fills tracking_last_status/at and sets `exception` on "delivery attempted / premises closed / held at customs". If no key exists, build it disabled and tell me. Do not sign up for any paid API.

## Don'ts
- Don't write `orders.status`, `orders.shipped_at`, `orders.tracking_number` or `shipments` rows: those trigger customer emails.
- No customer-facing message is sent by anything in this job.
- No vendor names, costs or vendor_amount_usd anywhere customer-facing or in the Handy portal.
- Don't change the March–June `vendor_shipments` data.

## Reply with
Why the old portal form lost to the sheet; files touched; the migration; screenshots of the vendor Shipping List (ZH), the paste preview with a pasted sample of his sheet, the Handy Inbound tab, the order-page Box fact on PP-2026-0659 (at_vendor, late) and PP-2026-0657 (in a box, exception); `select order_hub_eta(id) from orders where order_number in ('PP-2026-0659','PP-2026-0657','PP-2026-0821')`; whether the sheet CSV export was readable.
