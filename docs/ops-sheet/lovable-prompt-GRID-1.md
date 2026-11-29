This message is one job: finish it in this turn and don't pick up other queued work.

# Lovable Prompt: GRID-1 · Ops Grid, a role-based shared order sheet for Handy and our vendors

> **Context.** Handy Bindery (our Detroit fulfillment hub) and Hank (our main China press) both prefer a shared spreadsheet over the portal. Today Handy works in a two-way-synced Google Sheet. It is hard to read, anyone can delete or overwrite a cell, and receiving data never reaches our database: on 12 Nov, 26 Hank orders sat in DHL boxes past their hub ETA with none marked received in our DB. Austin (12 Nov): build our own Airtable-style grid on the same database, one grid with role views. Handy and Hank go live in parallel, then Romania (Luxury Cards), then other vendors. **The portal stays.** The grid is another way into the same records. The Google Sheet sync keeps running during the pilot and is retired later.
>
> Approved prototype (example of the target UX, live data, not code to copy): https://claude.ai/artifact/LcSa1BP2kVsJ3dcSBc8cNV

**Design quality directive:** Airtable/Linear calm. A real spreadsheet feel (sticky header and first column, keyboard navigation, paste), soft 16 px radii, Inter, black primary buttons, tokens only (no hex). Editable cells get a faint warm fill. Locked cells are plain and show who owns them on hover. Fast on slow internet: virtualise rows, no heavy dashboards. Usable on a phone on the packing floor (card layout under 760 px).

BUILD only, do NOT publish. **Database window:** migrations run 06:00–12:00 UTC. It's outside the window now, so write the migration to `.lovable/pending/grid-1.sql`, build the UI and server code against typed shapes + fixtures, and tell me. I'll send "apply GRID-1 migration" inside the window tomorrow. No AI calls, no new cron, $0 run cost.

**Outage guard (lesson from HOTFIX-QUOTE-404, 12 Nov):** edge functions and server routes deploy at build time, but the migration is parked. So **nothing that already exists may read a new column or RPC**. All new code sits behind the new `/ops-grid` and `/admin/ops-grid` routes only. Those routes show "Grid is being set up" until the RPCs exist; detect this with a safe probe and never crash. Don't modify any existing function, trigger or email path in this job until the migration is applied.

---

## Part 0 — Verify first, report, then build

Read and report before writing anything:
1. The Handy fulfillment portal (`/vendor/inbound`), the vendor portal (`/vendor/order/PP-…`, `/vendor/shipping-list`), `/admin/vendor-shipments`, and HUB-TRACK-1 (`vendor_shipments`, `vendor_shipment_orders`, `vendor_shipment_cartons`, `handy_receive_shipment`, `order_hub_eta`, `hub_shipment_sweep`).
2. The existing Google Sheet bridges: Hank's `/api/public/hooks/vendor-sheet-sync` and the Handy two-way sheet sync. **Both keep running unchanged.** Grid edits must flow to the sheet exactly as admin edits do today.
3. How a user maps to a vendor company today: `vendor_assignments.vendor_id` is a profile/auth user id (Hank Team `bb14a30f…`, Handy: Nichole `2c8859d2…` and Suzanne `fb705d73…`, CLF `c1624a73…`, Vigor `26e5652b…`), plus `vendor_companies` (incl. `lifecycle`, `ships_direct`, `blind_ship`). Tell me the cleanest existing link from an auth user to a `vendor_companies` row. Reuse it. Only add a `vendor_company_members` table if no link exists.
4. Existing role helpers (`public.is_staff`, `public.has_role`, any vendor/fulfillment role helper). Reuse them.
5. Where outbound tracking lives (`orders.tracking_number` vs `shipments`), and how the customer tracking email fires today. The grid must trigger the same email path, not a new one.

**Reuse, don't duplicate.** No new parallel tables for boxes, shipments or tracking.

---

## Part 1 — One grid, three role views

Routes:
- `/ops-grid` for **Hub** (Handy users) and **Press** (vendor users). Each user lands on their own view; there is no role switcher for externals.
- `/admin/ops-grid` for **Peppermint** staff, with a "See it as Handy / See it as <vendor>" preview (read-only).
- Add a link to the grid from the existing Handy and vendor portal navs ("Grid view"). Leave the portal pages as they are.

### Hub view (Handy)
Rows: orders routed through the hub (Hank orders, any order with an inbound box to the hub, any order assigned to a Handy user). Never blind-shipped trade-printer jobs (`ships_direct` / 4over / Axiom).
Tabs with counts: **Should be here** (box ETA passed, not received; the tab count shows red when > 0) · **On the way** · **Ready to ship** (received, not shipped) · **Shipped · last 4 days** · **Still at the press**.
Inbound tabs are grouped by box waybill. The group header has a **Mark whole box received** button (calls the existing `handy_receive_shipment` RPC).
Columns: Order · Proof (thumbnail → full-screen zoomable lightbox of the approved proof, front/back, next order) · Product · Inbound box (waybill link, carrier, case/part, sent date) · Due at hub · **Received** ✓ · **Cartons** · Ship out by · Service (Ground / 2nd Day / Next Day; non-Ground highlighted) · Ship to (name + address, needed to ship) · Customs value (**international rows only**; domestic shows "—") · **Outbound tracking** · **Postage $** · **Hub notes** · ⋯
Bold = Handy may edit. Everything else is read-only for them.

### Press view (each vendor sees only its own jobs)
Rows: orders where `vendor_assignments` points at this vendor company. Tabs: **To make** · **In a box** · **Shipped** · **All**.
Columns: Order · Proof · Product + spec summary · **Accepted** (button; stamps `vendor_assignments.acknowledged_at`, `acknowledged_source = 'grid'`) · **Ship date** (`estimated_ship_date`) · **Box waybill** · **Carton / part** · **Need from Peppermint** (text; creates a staff-visible alert) · **Your notes** · ⋯
Files: the existing signed print-ready package link, same as the vendor portal.

### Peppermint view (staff)
All rows, every column above, plus Vendor and Accepted. Tabs: **No acceptance** (first) · At the press · In transit · At hub · Shipped · All. Staff still change specs, service, dates and customs value **in the admin**. In the grid those cells are read-only for staff too, except Archive (below).

---

## Part 2 — Firewall and least privilege (server-side, not just hidden in the UI)

- Hub never sees: sale price, totals, costs, margins, vendor names or vendor prices, customer email or phone. (Ship-to name and address are fine.)
- Press never sees: customer name, address, email or phone, sale price, other vendors' rows, Handy's postage. The press may see **its own** price per job if it is already on `vendor_assignments.production_cost`; nothing else about money.
- Customs value: shown to the hub only when the ship-to country ≠ US.
- Implement as **SECURITY DEFINER read RPCs per role** (`ops_grid_hub_rows()`, `ops_grid_press_rows()`, `ops_grid_staff_rows()`), each returning only the allowed columns. Clients never select base tables for this page. Writes go through narrow RPCs (Part 3). RLS via helpers only, never inline `EXISTS`.
- Externals only ever get rows tied to their own company. Add a test per role proving another company's row and every forbidden column are absent from the RPC output.

---

## Part 3 — Edits with guardrails (for everyone, staff included)

- **No delete anywhere.** The row menu shows "Delete isn't available". Staff get **Archive row** (soft, restorable); externals don't.
- **Cell ownership is enforced in the write RPC.** `ops_grid_set(order_id, field, value, expected_updated_at)` only accepts fields that role owns. Anything else is refused with "This column belongs to <owner>".
- **Audit log** for every grid write: who, role, order, field, old → new, at, source `'grid'`. Reuse an existing order-activity/audit table if one fits (tell me which); otherwise create `ops_grid_edits` (no FKs, house rule). The row's **Changes** drawer shows that history; staff can **Restore** any old value.
- **Undo:** an Undo button, Ctrl/Cmd+Z, and an Undo on each save toast (reverts via the same RPC and logs it).
- **Conflict guard:** if the row changed since the user loaded it (`expected_updated_at` mismatch), show "Someone just changed this: here's the new value" and don't overwrite.
- **Outbound tracking opens only after Received is ticked.**
- **Tracking validation** on paste/type: detect the carrier from the format (UPS `1Z` + 16; USPS 20–26 digits starting 92–95; FedEx 12 or 15 digits; DHL Express 10 digits). Normalise (strip spaces), refuse anything unrecognised with "Doesn't look like UPS, USPS, FedEx or DHL", refuse a duplicate already on another order, and render it as a clickable carrier tracking link. Saving outbound tracking writes it where the customer tracking email expects it (Part 0.5), so the customer email fires exactly as it does today.
- Postage $: numbers only, 2 decimals.
- "Changed since you looked" dot on rows edited by someone else since this user's last visit.
- **Pin a note / Report a problem** in the row menu. The note is visible to staff, and "Report a problem" (text + optional photo to the existing attachments bucket) raises a staff alert through the existing `admin_notifications` path and sets `hub_hold_reason`.

**Copy/paste friendly:** Handy will paste tracking from their shipping software for now. Support pasting a single value into the focused cell, and a column paste (several lines down consecutive rows) with a preview and confirm before saving.

---

## Part 4 — Languages (UI translated per user)

Austin wants each vendor to see the grid in its own language.
- Add a language picker in the grid header, remembered per user (reuse `profiles.locale` / `orders.locale`-style column if one exists for users; otherwise add `profiles.ui_locale text`).
- Ship **English, 中文 (Simplified Chinese), Română, 한국어** now, plus **Español** and **Deutsch** (we buy from Germany and may add Spanish-speaking shops).
- Translate all UI strings: column headers, tabs, buttons, empty states, errors, help cards, and fixed values (product types, services, statuses) via a static dictionary file per language. Free-text fields (spec notes, hub notes) stay as typed in V1.
- Default: Hank Team → zh, Luxury Cards → ro, everyone else → en. Staff can set a vendor's default in admin.

---

## Part 5 — Help built in (the start of Handy's training pack)

A **How to** button opens a side panel of short role cards (translated per Part 4):
- Hub: receive a box; check a job against the proof; ship an order (paste tracking + postage); international orders (customs value, don't ship without it); "you can't break it" (no delete, undo, history, locked cells).
- Press: new job (open proof + files, Accept the same day, use "Need from Peppermint"); ship date; boxing (waybill on every order in the box, carton case number, sample taped outside each carton, ship rush orders alone); privacy.
Each card has a Print button (one-page printable).

---

## Part 6 — Vendor first-login onboarding

On a vendor or hub user's first visit to `/ops-grid`, a short 3-step flow runs before rows load:
1. Company details: legal company name, owner's full name, main contact email, registered address, country, tax/registration number.
2. Payment details: bank name, account holder, account/IBAN/SWIFT, currency, payment terms. Visible to the owner role only.
3. Agreement: a summary of Peppermint's confidentiality + non-circumvention terms, a link to the full PDF for their region (ZH-EN for China, EN, EU version for Romania; the PDFs are uploaded by staff later), typed name + "I have authority to sign" checkbox → stores signer name, timestamp and IP.
- Store on the existing `vendor_companies` / `vendor_directory` record if suitable fields exist (tell me). Otherwise add `vendor_onboarding` (vendor_company_id, profile json, bank json, agreement_version, signed_name, signed_at, signed_ip). No FKs.
- **Handy is exempt from step 3** (their agreement is handled separately); give staff a per-company "skip agreement step" toggle. Staff can see completion status per vendor in `/admin/vendors`.

---

## Edge cases
1. Partial orders across two boxes (`is_partial`, `part_label`): one row per order showing both boxes; Received only ticks fully when every part is in.
2. Non-order items in a box (sample stock, `Ppermint#27`-style labels): show them as rows labelled "Stock / non-order" and let them be ticked received; they never create customer emails.
3. Reprints (`is_reprint`, `RPP-`): normal rows with a "Reprint" pill.
4. Orders whose service changes after the hub has seen them: flash the Service cell and pin "Service changed to Next Day Air by <staff>".
5. International rows with no customs value: hub sees "Needs value" and can't paste tracking until staff fills it.
6. Vendor with `lifecycle = 'finish_only'` (CLF): sees its open jobs only; no new rows appear.
7. A user belonging to two companies: picker at top; default to the first.
8. Slow connections: initial load < 200 KB of JSON for 150 rows; paginate/virtualise beyond that.
9. Timezones: dates shown as dates (no times) in the viewer's zone; "today" uses the viewer's zone.
10. Google Sheet sync: a grid edit and a sheet edit to the same field within a minute resolve last-write-wins and both appear in the Changes log.

## Build sequence
1. Part 0 report.
2. Migration (parked to `.lovable/pending/grid-1.sql` now): only what Part 0 shows is missing (company link if needed, audit table if needed, `ui_locale`, onboarding fields). RPCs: three read RPCs, `ops_grid_set`, undo/restore, archive, mark-box-received wrapper.
3. Server write paths reuse the existing tracking-email and notification paths.
4. UI: the grid component (virtualised), the three views, tabs, grouping, lightbox, Changes drawer, help panel, onboarding flow, language dictionaries.
5. Admin: `/admin/ops-grid`, the "See it as…" preview, vendor onboarding status + default-language setting in `/admin/vendors`.
6. Tests: column/row isolation per role (no forbidden keys in any RPC output); write refusal for non-owned fields; tracking validation (valid/invalid/duplicate per carrier); conflict guard; undo; no delete path exists; customs hidden on domestic rows; Received-before-tracking rule; customer tracking email fires once. Run `bun run build` until it exits 0.
7. `/desk-preview` frames: hub view as Nichole (desktop + phone), press view as Hank Team in 中文, staff view as Francis.
8. Reply with: commit, files, Part 0 findings, what's parked for the migration window, each RPC and the columns it returns per role, test results, and a one-line rollback.

## Do NOT change
- The existing vendor portal and Handy portal pages (only add the "Grid view" nav link).
- Hank's sheet bridge and the Handy Google Sheet sync (they keep running).
- Customer portal, storefront, Stripe, pricing, quote pages.
- How staff edit orders in the admin (specs, service, dates, customs value stay admin-only).
- `today_board_*`, My queue, Needs-you, Bob.

## Future (NOT building now)
- ShipStation API pull for Handy's tracking and label cost (Austin and Suzanne are still deciding).
- Carrier API verification that a tracking number is live (V1 checks format only).
- Purchase orders with Accept/Question per job (VENDOR-1).
- Machine translation of free-text notes.
- Retiring the Google Sheet sync after the pilot.
