# EU-KIT-ROUTE-1 · European sample kits ship from Bailey (Lisbon), never from Handy

Server-side, $0 runtime (no AI calls). One small migration. BUILD only, don't publish. Run the full build and fix until it passes.

## Why
Austin, 5 Nov 2026: every sample kit with a European destination is fulfilled by Bailey in Lisbon (Austin as backup), not mailed from the US hub (Handy, Detroit), which costs a fortune. Today this is manual: PP-2026-0916 (Switzerland, 26 Oct) sat unshipped for 10 days and was pushed onto Handy's Sample Kits sheet this morning; PP-2026-1020 (Dresden, paid 5 Nov 07:30 UTC) would have followed. Both were set by hand to `fulfillment_origin='de_eu'` and given Bailey ops_tasks (a48510ef, ecde7c24).

## 1. Region list (editable, no code change needed later)
New table `kit_fulfillment_regions (country_code text primary key, fulfiller text not null default 'eu_office', note text)`, staff read, owner write. Seed: all EU-27 (incl. GR as GR and EL alias), GB, IE, CH, NO, IS, LI, AD, MC, SM, VA, plus Western Balkans AL, BA, ME, MK, RS, XK. Not RU/BY/TR.

Settings row (reuse an existing settings table if one fits, else `kit_fulfillment_settings`): `eu_primary_user_id` = Bailey `96ce2722-1875-4448-a48d-99d632495b2c`, `eu_backup_user_id` = Austin `1577f4c6-99f0-48e0-8e20-91d52406a2da`, `remind_after_business_days` = 1, `escalate_after_business_days` = 3.

## 2. Routing trigger
When an order is a sample-kit-only order (every item is the Studio Sample Kit product, paid or `source='comped'`) and its shipping address country is in `kit_fulfillment_regions`, at the moment it becomes payable-and-addressed (insert, or when shipping_address_id / status changes):
- set `fulfillment_origin='de_eu'` (this already keeps it out of `order_in_handy_pipeline`) and `hub_note` = "EU sample kit: ships from Bailey (Lisbon), not Handy."
- never push it to Handy's `sample_kits` sheet tab. If a `hub_sheet_rows` row already exists, mark it removed and remove the row from the sheet on the next sync.
- create one `ops_tasks` row for the primary (source `manual` or add `kit_router` to the source check), title "Ship EU sample kit PP-… (name, city, country)", why = full address + phone + "post tracking and mark shipped", context = the order, due = +1 business day, priority 1. Dedupe per order.
- send the primary a plain transactional email (existing Resend path, internal template) with the same address block and the admin order link `/admin/orders/<order_number>`. For non-EU destinations (CH, GB, NO, Balkans…) add one line: "Outside the EU: add a customs form (printed samples, no commercial value)."
- covers `order.comp_sample_kit` and checkout kits alike.
Backfill once: open, unshipped EU kit orders (currently 0916 and 1020 are already set; don't duplicate their tasks).

## 3. Push that survives quiet hours (general fix)
Today `_staff_push_enqueue` + the dispatcher mark pushes inside quiet hours as `failed_at` + "quiet hours" and they are never delivered (both kit pushes to Bailey at 07:40 Lisbon were lost this way). Change: a push blocked by quiet hours is **deferred** to the recipient's next work-window start from `team_roster.today_work_windows` (in their timezone), then sent once. Mayday kind keeps its current behaviour. Report how many pushes were dropped this way in the last 30 days.

## 4. "When she opens her portal for the day"
On the first admin page load of the day for a user who has open EU-kit tasks, show a small top banner: "N European sample kits to ship" with links to each order. Dismissable per day. Generic enough to key off `ops_tasks` with an `eu_kit` tag/metadata, not Bailey's id.

## 5. Order page for an EU kit
- Banner on the admin order page: "Ships from the EU office (Bailey). Handy does not ship this." 
- The existing "add tracking + mark shipped" flow must work for `order_processor` (Bailey's role) and accept EU carriers: CTT (PT), DHL, DPD, GLS, Correos, Royal Mail, La Poste, Deutsche Post/DHL Paket, Swiss Post. Build the tracking URL for each so the customer's tracking email links correctly. Marking shipped closes the ops_task.

## 6. Reminders and backup
pg_cron (every 2 h on weekdays, SQL only): an EU kit not shipped after `remind_after_business_days` → one reminder task/push to the primary; after `escalate_after_business_days` → a task for the backup (Austin) in Needs you: "EU kit PP-… unshipped 3 business days: ship it or reassign". No repeat spam: one reminder, one escalation.

## 7. Don't touch
Kit price, currency, VAT logic (note: `_vat_berlin_orders` already reads `fulfillment_origin='de_eu'`; tell me whether Lisbon-shipped kits need a different origin value for VAT and stop there, don't change it). US kits keep going to Handy unchanged.

## 8. Tests and report
Tests: DE, PT, CH, GB, US addresses route correctly; comped and paid kits; mixed carts (kit + cards) do NOT route; dedupe; quiet-hours deferral; reminder/escalation timing. Report: migration name, commit, credits, the 30-day dropped-push count, and a list of every open EU kit order after the backfill.
