# RFQ-DESK-1 · RFQ Desk: every vendor round in one place, offers side by side, one-tap decisions

BUILD only, do not publish. One additive migration (new tables + nullable columns, below). No new edge function, no new AI route, no cron, no sends to vendors or customers. Staff-only (owner/admin/order_processor via the existing `vendor_hub_staff()`).

Builds on VENDOR-HUB-1 (`/admin/vendors`, `src/lib/vendors/hub.server.ts`, `vendor_rfq_rounds`, `vendor_rfq_recipients`, `vendor_directory`, Ops actions `vendor.rfq_round_upsert` / `vendor.rfq_log`) and VRFQ-1 (`src/lib/ops/vendorRfq.ts`: `buildSpecPack`, `vendorFirewall`, `normaliseCost`, `priceCheck`, `priceFloorReason`, `PriceSettings`; `recordedLandedTiers` in `src/lib/ops/vendor.server.ts`). Read `src/lib/vendors/AGENTS.md` first and follow it (no FKs on new `vendor_*` hub tables, RFQ rows hold QR/PP numbers only, internal-only imports).

**Build state first:** STAFF-ASSIST-10 ended with typecheck errors in `src/lib/staff-assist/closing.server.ts`. If those still break the build, fix only those errors with no behaviour change, list them in your reply, and do not continue or extend STAFF-ASSIST-10.

**Database window:** follow the standing 06:00–12:00 UTC database window. If you are outside it, do not apply the migration: write it to `.lovable/pending/rfq-desk-1.sql`, build and test all code against the typed shapes plus fixtures, and say so in your reply. I will send "apply RFQ-DESK-1 migration" inside the next window.

---

## Why (Austin, 22 Oct)

> "Create a request for quote section or object in our Lovable site to start managing our open vendor requests. They're going to get bigger and bigger and scale, and we're going to start having eight vendors replying to one project. We then have to analyze their offers, see which is the best, and choose. That can probably be built into our interface in a very cool and very useful way that empowers us, the humans, to make executive, very quick, and effective decisions on which vendor is most appropriate for a particular project."

Today: 20 rounds, 425 recipients (one round has 85). Replies come back by email as free text (`price_summary`) and only 4 recipients have a landed number. Nobody can see "who is cheapest landed, who is fastest, what does that do to our margin" without reading every thread. The existing RFQs tab in /admin/vendors is a collapsible list, not a decision surface.

**Live example to design around:** round `PP-CCB-2026-10`: 450 printed E-flute zipper mailer boxes plus die-cut inner cards for a customer quote. Out today to about 10 China packaging factories (Chinese first, English below) and about 5 North American makers. Each will reply by email with tiers (450 / 500 / 1,000), sea vs air freight, DDP or not, tooling/plates, sample cost, lead time. Agents will insert the round and recipients; the Desk must make that round decidable in under a minute.

**Design quality directive:** build this with the precision of Linear (speed, keyboard, no clutter) and the number discipline of Ramp/Stripe (tabular numerals, right-aligned money, every number traceable to its source). One decision per tap. It must work well on Austin's phone.

---

## 1. Data (one additive migration, `rfq-desk-1`)

Verify first: re-read the live columns of `vendor_rfq_rounds`, `vendor_rfq_recipients`, `vendor_directory`, `cost_observations`, `quote_requests`, `agent_commands`, `currency_rates`. Extend, don't duplicate. Plain uuid columns, **no foreign keys** (AGENTS.md rule). Status fields are TEXT + CHECK, documented in comments.

### 1a. `vendor_rfq_rounds`: add nullable columns
- `status text not null default 'open'` CHECK in (`draft`, `open`, `comparing`, `awarded`, `closed`, `cancelled`). Backfill: rounds with any `replied-price` recipient → `comparing`, else `open`.
- `quote_id uuid` (resolved from `quote_ref` when it is a QR number; backfill by matching `quote_requests.quote_number`).
- `spec jsonb` (the firewall-clean spec pack from `buildSpecPack`, no customer identity), `tiers int[]` (quantities asked, e.g. `{450,500,1000}`), `languages text[]` (e.g. `{zh,en}`), `ship_to text` (city/postcode/country only).
- Award: `awarded_recipient_id uuid`, `awarded_offer_id uuid`, `awarded_at timestamptz`, `awarded_by text`, `award_reason text`.
- `created_by text`, `updated_at timestamptz default now()`.

### 1b. `vendor_rfq_recipients`: add nullable columns
- `declined_reason text`, `follow_up_at timestamptz`, `best_offer_id uuid` (maintained by `rfq.record_offer`).
- Keep `price_summary` (raw note), `landed_total_cents` and `lead_time` for back-compat: `rfq.record_offer` keeps them in sync (best landed total, "N prod + M transit days").

### 1c. New `vendor_rfq_offers` (one row per vendor × option × quantity × freight choice)
```
id uuid pk default gen_random_uuid()
round_id uuid not null, recipient_id uuid not null
option_label text not null default 'A'      -- spec variant if the round asked for A/B
qty int not null check (qty > 0)
currency text not null default 'USD'        -- ISO 4217, any currency (CNY, HKD, MXN, EUR…)
fx_per_usd numeric not null default 1       -- units of `currency` per 1 USD at entry (snapshot)
unit_minor int                              -- per-piece price in minor units of `currency`
subtotal_minor int                          -- use when the vendor quotes a lot price instead of unit
setup_minor int default 0                   -- setup / plates / tooling / die
freight_method text CHECK in ('sea','air','express','truck','ground','pickup','included','unknown')
freight_minor int                           -- null = not quoted yet
incoterm text CHECK in ('DDP','DAP','EXW','FOB','CIF','CFR','other','unknown') default 'unknown'
duty_minor_est int                          -- null when DDP or unknown
other_minor int default 0                   -- bank fees, inspection, etc.
sample_minor int, moq int
production_days int, transit_days int
payment_terms text, valid_until date
notes text, raw_text text                   -- raw_text = the vendor's words (any language)
attachment_paths text[]                     -- existing private bucket, same rules as VRFQ attachments
entered_by text not null, entered_via text not null CHECK in ('form','agent','import')
superseded_by uuid                          -- a revised offer replaces, never overwrites
created_at timestamptz default now()
```
Indexes: `(round_id)`, `(recipient_id)`, `(round_id, qty)`.

### 1d. New `vendor_rfq_events` (decision + audit log)
`id, round_id, recipient_id, offer_id, kind text CHECK in ('round_created','offer_recorded','shortlist','unshortlist','award','unaward','decline','follow_up','status','note'), reason text, actor text not null, payload jsonb, created_at`. Every write in this job appends one row (who / when / why).

### 1e. Computed view `vendor_rfq_offer_landed_v` (security_invoker)
Per live offer (`superseded_by is null`), in USD cents:
- `production_usd_cents = round((coalesce(unit_minor*qty, subtotal_minor) + setup_minor) / fx_per_usd)`
- `freight_usd_cents`, `duty_usd_cents` (0 when incoterm = DDP), `other_usd_cents`
- `landed_usd_cents` = production + freight + duty + other + `agent_settings.landed_handling_cents` — **the same formula as `normaliseCost`**, so the Desk's multiple equals the quote page's price check. Put the formula in one TS function too (`src/lib/rfq/landed.ts`) and test that both agree.
- `landed_unit_usd_cents`, `in_hand_days = production_days + transit_days`, flags: `freight_missing`, `duty_unknown` (non-DDP and no estimate), `fx_missing` (non-USD with fx 1).

### 1f. FX
`currency_rates` is the customer currency table (with buffer); do not add vendor currencies to it or to `CURRENCIES`. The offer form prefills `fx_per_usd` from `currency_rates.ecb_per_usd` when the code exists there; otherwise the field is required (agents pass it). Show the rate and its date next to every converted number.

### 1g. RLS (all four tables/views)
Enable RLS; explicit SELECT / INSERT / UPDATE / DELETE policies using the existing `vendor_hub_staff()` helper only. No inline EXISTS. DELETE on offers/events: none (superseded, not deleted). Vendor portal logins, designers and customers get nothing. Server actions run with the service role as today.

---

## 2. `/admin/rfqs`: the list

New route `src/routes/admin/rfqs/index.tsx` + sidebar entry "RFQ Desk" right under Vendors in `AdminSidebar.tsx` (same `vendorHub: true` gating, badge = rounds needing a decision). One-line change to the sidebar only; don't restructure navigation (ADMIN-NAV-2 owns that).

Each round is one row (card on phone):
- **Code · title**, capability chip, linked **QR/PP** (link to the quote/order) and the customer as **"First name @ Company"**, read live from `quote_requests` at render time (never stored on RFQ rows).
- Funnel: **sent · replied · priced · declined · waiting** (counts, with a thin stacked bar).
- **Best landed so far** (lowest `landed_usd_cents` at the round's main tier, with its multiple chip, see section 3) and **fastest in-hand date**.
- **Reply-by countdown** ("2 days left", "overdue 3 days"), and status pill (`open / comparing / awarded / closed`).
- Filters as tabs + URL params (reuse `src/lib/admin/listUrlState.ts`): **Needs decision** (default: any priced offer and not awarded, or reply-by passed), Open, Awarded, Closed, All; capability select; search by code/QR/vendor.
- Sort: needs decision first, then reply-by soonest.
- The VendorHub "RFQs" tab keeps working but gains an "Open in RFQ Desk" link per round and a header link to /admin/rfqs. Vendor page RFQ history rows link to the round.

Use `Shell` / `FormMeasure` / `AdminPageHeader` (squeeze law), `chunkedIn()` for every `.in()`, tabular numerals, design tokens only.

---

## 3. `/admin/rfqs/$code`: the comparison board

Header: code, title, status, linked quote ("First name @ Company", QR link), tiers asked, ship-to, reply-by, languages, and the spec pack (collapsed, copyable) with raster thumbnails of the art sent (rasters only).

**Tier switcher** (450 / 500 / 1,000 …) and **freight switcher** (cheapest / sea / air / express). The board shows one row per vendor for the chosen tier + freight:

| Vendor (country flag, directory status, grade) | Unit | Setup/tooling | Freight (method) | Duty / incoterm | **Landed total** | **Landed / unit** | Prod + transit → **In hand** | MOQ | Sample | Terms | **Our price → multiple** | Thread / files |

- Vendor name links to `/admin/vendors/$slug`. Thread link: `https://mail.google.com/mail/u/0/#all/<thread_ref>` when `thread_ref` is set. Attachments open in the existing file preview.
- Original currency on hover/tap (e.g. "¥3.80 × 450 at 7.12/USD"), USD in the cell.
- Highlights: **Cheapest landed**, **Fastest in hand**, **Best value** (lowest landed among vendors whose in-hand date meets the quote's need-by date when the quote has one, else lowest landed × in-hand rank). One badge each, never colour alone.
- Warnings inline: freight not quoted, duty unknown (not DDP), FX missing, offer older than `valid_until`, vendor `viability = no` or status `dropped/paused`, vendor is a `prospect` (first job = new vendor).
- Rows with no offer yet are grouped below a divider ("Waiting: 7 · Declined: 2 · Bounced: 1"), collapsed by default.
- Sort by any numeric column; default sort = landed total.

**Our price → multiple:** read the linked quote's option tiers (same parsing the quote page / `priceCheck` uses). For the matching qty show our sell price and `sell ÷ landed` as a chip:
- green ≥ 2.5×, amber 2.0–2.5× ("below normal"), red < 2.0× ("below floor");
- when the quote's `pricing_category` has its own floor in `agent_settings.markup_floors` (e.g. `packaging_volume` 1.4×), red uses that floor and the chip tooltip says so. Read thresholds from settings with 2.5 / 2.0 defaults; never write pricing settings.
- No matching tier: show the nearest with "≈". No linked quote: hide the column and show "Link a quote" (search by QR).
- Also show "price to hit 2.5×" for the cheapest landed so a human sees the room instantly.

**Compare 2–4:** tick vendors → "Compare" opens a side-by-side panel (columns = vendors, rows = every field above for all tiers and freight options, differences highlighted, raw_text excerpts at the bottom).

**Phone:** one card per vendor (landed total, per unit, in-hand date, multiple chip, badges), sticky top bar with tier/freight switchers, swipe-free; Compare becomes stacked sections. Keep it readable on a 1280×600 laptop window and at 390 px.

---

## 4. Quick decisions (one tap, all logged in `vendor_rfq_events`)

Per vendor row (and in Compare):
- **Shortlist / Unshortlist**: sets `vendor_rfq_recipients.shortlisted`.
- **Award** (choose tier + freight from the row's offers, optional reason): sets round `status='awarded'`, `awarded_*` fields, the recipient's `best_offer_id`; writes one `cost_observations` row (`source='rfq_award'`, `vendor_company_id` from `vendor_directory.vendor_company_id` when set, else null with `spec.directory_slug`; production / inbound freight cents in USD; quantity; `spec` = round spec pack + round code + offer id); if the quote has no `pricing_source_vqr_id`, the quote page's existing price check can now read this award (see section 6). **Gate:** if the vendor's directory status is `prospect` (a new vendor) or the multiple is red, a non-owner's Award creates a Needs you card for Austin via the existing Needs you path (first name @ company, the project in plain words, raster thumbnail, the pick, the default if silent and a deadline = reply-by + 1 day) instead of awarding. Owner can award directly.
- **Un-award** (owner/admin): reverts status to `comparing`, logs it, marks the cost observation row `source='rfq_award_reverted'` (no delete).
- **Decline** with reason chips (`too expensive`, `too slow`, `can't do spec`, `no DDP`, `MOQ too high`, `bad comms`, `other`) + optional note: status `declined` (we declined them; keep vendor's own declines as is), `declined_reason`.
- **Ask a follow-up**: opens a sheet with template chips ("Confirm DDP to ___", "Price for ___ pcs", "Sea vs air?", "Sample cost?", "Earliest ship date?", "Tooling one-off?") that build an English draft; Copy button + "Open Gmail thread". **Nothing is sent from the platform.** It logs a `follow_up` event and writes an `agent_inbox_notes` row (`to_agent='vendor-rfq'`, round code, vendor slug, draft text, vendor language) so the RFQ agents translate (Chinese first, English below, as today) and send from info@. Sets `follow_up_at`.
- **Close round** (no award) with reason; **Reopen**.
- Keyboard on desktop: `j/k` move, `s` shortlist, `c` compare, `a` award, `d` decline, `f` follow-up, `1–4` tiers.

Every decision shows who/when/why in a round **Activity** panel.

---

## 5. Structured price entry (humans and agents)

### 5a. Form ("Record offer" on any vendor row, and "Paste reply")
- Fast grid: one line per qty (prefilled from `tiers`), columns unit / setup / freight method / freight / incoterm / duty est / prod days / transit days, plus currency + fx, MOQ, sample, terms, valid until, notes, raw text, attachments. Add another freight line for the same qty (sea and air side by side).
- "Paste reply": paste the vendor's email text; reuse `parsePastedCost` where it fits to prefill qty / price lines (no AI). The pasted text is stored as `raw_text`.
- Saving a revision supersedes the vendor's previous offers for that qty+freight (history kept, visible under "Earlier offers").

### 5b. Ops Bus actions (agents), registered like the VENDOR-HUB-1 actions, with labels in `src/lib/ops/labels.ts` and on the manual-staff allowlist
- `rfq.round_create` `{ code, title, capability, quote_ref?, tiers[], languages[], ship_to?, reply_by?, spec?, vendor_slugs[] }`: upsert by code, creates recipients (status `unknown`, `sent_at` null until the agent logs the send with `vendor.rfq_log`). Idempotent.
- `rfq.record_offer` `{ code, slug, offers: [{ option_label?, qty, currency, fx_per_usd?, unit_minor?|subtotal_minor?, setup_minor?, freight_method, freight_minor?, incoterm?, duty_minor_est?, other_minor?, sample_minor?, moq?, production_days?, transit_days?, payment_terms?, valid_until?, notes? }], raw_text?, thread_ref?, attachment_paths? }`: validates with zod, refuses non-USD without `fx_per_usd` unless `currency_rates` has it, supersedes same qty+freight, updates the recipient (`status='replied-price'`, `replied_at`, `best_offer_id`, `landed_total_cents`, `lead_time`, `price_summary` keeps the raw note), moves the round `open → comparing`, logs `offer_recorded`. Idempotency key = code + slug + hash(offers).
- `rfq.shortlist`, `rfq.decline`, `rfq.follow_up_logged` (agents log what they actually sent), `rfq.award` (same gates as the button; agents can only **propose** an award: it always becomes a Needs you card, never a direct award).
- `rfq.get_round` (read): returns the board JSON from section 6.

`vendor.rfq_round_upsert` / `vendor.rfq_log` keep working unchanged.

---

## 6. Agent read API + quote link

- SECURITY DEFINER function `rfq_board(p_code text) returns jsonb` (EXECUTE granted to `service_role` and to authenticated callers that pass `vendor_hub_staff()`; check inside the function): round, recipients with directory name/slug/country/language/status, live offers with landed USD numbers and flags, the quote link (QR only, no customer identity), award, last 20 events. `rfq.get_round` wraps it.
- `recordedLandedTiers(admin, quoteId)` gets a read-only fallback: when the quote has no `pricing_source_vqr_id`, use the awarded offer of the round linked to that quote (all tiers of that vendor + freight choice) so the existing quote-page price check and the quote agents price from real offers. No change to pricing rules, floors, or how VQR cost is read when it exists.
- On the admin quote page, next to the existing vendor pricing card: a compact **RFQ** chip/card when a round is linked ("PP-CCB-2026-10 · 8 priced · best $1,284 landed · 3.1×  → Open"), and a **New RFQ round** button (section 7).

---

## 7. New round from a quote (staff)

Button on the admin quote page and "New round" on /admin/rfqs:
1. Prefill from the quote: code suggestion (`PP-<CAP>-YYYY-MM`, editable, unique), title from the spec (no customer name), tiers from the quote options, ship-to city/country, reply-by (default +3 days), spec pack via `buildSpecPack` + `vendorFirewall` (show any redactions; block on `blocked`).
2. Pick vendors from `vendor_directory`: filters capability (`vendor_capabilities` + `can` array), country, viability, status, language; sort by capability rank then grade; select-all-in-filter; show count; warn on `dropped/paused/viability=no`.
3. Attach art: choose existing quote files; rasters only (PNG/JPG/PDF-preview), never source files.
4. Languages per vendor default from `vendor_directory.language` (zh → "Chinese first, English below").
5. Create = `rfq.round_create` (status `open`). It does **not** email anyone. It writes an `agent_inbox_notes` row (`to_agent='vendor-rfq'`) with the round code so the RFQ agents send from info@ and log each send with `vendor.rfq_log` (thread id). The round page shows "Not sent yet: agents notified" until sends are logged. (The Supplier Desk platform-send / reply-to token / ZH-EN translation is a later job; do not build it here.)

---

## 8. Firewall

- Everything here is internal. Extend `vendor-hub.test.ts` (or a new `rfq-desk.test.ts`) so nothing under `src/lib/rfq`, `src/components/rfq`, `/admin/rfqs*` or the new actions is imported by customer, portal, `/vendor`, public routes, emails or PDFs.
- Vendor names, costs, margins, multiples, production location and freight routes never appear on any customer-facing page, email or PDF. Customer names/emails never stored on RFQ rows (render-time lookup only) and never put in the spec pack, follow-up drafts or agent notes.
- Vendor portal logins can read none of the new tables (RLS test).

---

## 9. Fixture preview + tests

- Fixture-only view at `/desk-preview?view=rfq` (existing `deskPreviewAllowed` guard: preview host only, 404 on prod), rendering the list and the `PP-CCB-2026-10` board from fixtures: 15 vendors with fixture names ("Fixture Box Co 1…"), 10 CN (CNY, mixed DDP/FOB, sea and air), 5 NA (USD/CAD/MXN), 8 priced, 2 declined, 1 bounced, 4 waiting; a linked fixture quote with 450/500/1,000 sell prices so the multiple chips show green, amber and red; one prospect vendor to show the award gate. Light and dark.
- Screenshots in your reply: list and board at 1440 and 390 px, Compare with 3 vendors, the Record offer form, the Award sheet.
- Tests: landed formula (TS and view agree; DDP zeroes duty; FX conversion; subtotal vs unit; handling added); best/fastest/value badges; multiple bands incl. the `packaging_volume` floor; `rfq.record_offer` validation, supersede and recipient sync; idempotency; award writes the event + cost observation and is gated for prospects / red / agents; un-award; decline; `rfq_board` shape and staff-only access; RLS (staff yes, vendor/customer/designer no); firewall import test; `recordedLandedTiers` fallback only when no VQR basis.
- Smoke (read-only, real data): open `/admin/rfqs` data for the 20 existing rounds through the server function and report counts per status after backfill; run `rfq_board('PP-WSHBOX-2026-10')` and report its priced rows. Do not create, award or decline anything on real rounds.

---

## Edge cases

1. Vendor quotes a lot price, not unit: `subtotal_minor`; per-unit is derived.
2. Vendor quotes 500 and 1,000 but we asked 450: offers store their real qty; the board's 450 view shows the nearest qty with "≈ 500".
3. Same vendor, sea and air for the same qty: two offers; freight switcher picks.
4. Vendor revises price: new offer supersedes; history kept.
5. CNY without rate: refused for agents, required field in the form.
6. Round without a quote (sourcing/benchmark rounds like `FD-2026-10`, `EU-NET-R1`): no multiple column, everything else works.
7. `quote_ref` is a PP order number: link to the order; sell price from the order line if a single matching line, else hidden.
8. 85-recipient rounds: list stays fast (aggregate counts server-side, paginate the waiting group).
9. Two staff act at once: last write wins per field, both events logged; award is guarded so a round can only have one live award.
10. Directory vendor merged or renamed: rows key on `directory_id`, names read live.

---

## Build sequence
1. Migration (or pending file if outside the window) + backfill + RLS + view + `rfq_board`.
2. `src/lib/rfq/` (landed, badges, bands, zod schemas) + server functions + Ops actions + labels/allowlist.
3. `/admin/rfqs` list, then `/admin/rfqs/$code` board, Compare, decisions, Record offer form.
4. Quote page RFQ card + New round flow; VendorHub/VendorPage links; sidebar entry.
5. `recordedLandedTiers` fallback.
6. Fixture preview, tests, screenshots, smoke.

## Do NOT change
Pricing rules, ladders, `agent_settings` pricing values, Stripe, publish, customer/portal/vendor-portal pages, `vendor_quote_requests` behaviour and the VRFQ-1 portal flow, `notify-vendor-quote`, `vendor.request_quote`, routing (`vendor_routing_rules`, `/admin/production/routing`), email infrastructure, `currency_rates` / `CURRENCIES`, STAFF-ASSIST code (except the minimal typecheck fix above), sidebar structure beyond the one entry.

## Not building now
Platform sending of RFQ emails, reply-to tokens and ZH/EN translation (Supplier Desk); vendor self-entry of offers through the portal; automatic parsing of vendor emails with AI; auto-award rules.

Reply with: commit, files, migration name (applied or pending), tests, screenshots, smoke results, credits used, and a one-line rollback.

Run the full build and fix until it passes. BUILD only, do not publish.
