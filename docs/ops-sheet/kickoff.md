# Kickoff · Peppermint Ops Sheet (our own role-based order spreadsheet)

**Owner:** Austin · **Opened:** Thu 5 Nov 2026 (daily-board chat) · **Hand-off to:** Handy merger chat
**Ask:** wireframes → UX flows → UI for a spreadsheet-style order grid inside our admin, where each role sees only its own columns. Design first; no Lovable build until Austin picks a direction.

---

## 1. Why
- We're about to share a Google Sheet with Handy (and maybe Hank) for order processing. Google Sheets shows every column to everyone and is a copy of our data that has to be synced and can drift.
- The real data already lives in our database (Lovable/Supabase). An admin-native grid reads the live orders, and each role sees only what it should.
- Plan: run the Google Sheet with Handy for 1–2 weeks, watch which columns they actually fill and what they ask for, then build ours to match and retire the Google Sheet.

## 2. Who uses it (personas)
| Role | Who | Needs | Must never see |
|---|---|---|---|
| Founder / staff | Austin, Francis, Bailey, designers | Everything; fast filtering by status, vendor, due date; bulk edits | — |
| Fulfillment hub | Handy Bindery (Nicole, Teresa, Suzanne's team) | Orders arriving at the hub, what to ship, how, by when; enter received / shipped / tracking | Prices, costs, margins, vendor names, customer contact beyond the ship-to |
| Press vendor | Hank (China) and later other vendors | Their jobs only: spec summary, files link, "leaves press" and "arrives at hub" dates; enter ship date + inbound tracking | Customer names, emails, prices, other vendors, customer dates |
| Agents | Orders Autopilot, Concierge, etc. | Same grid via API; every edit logged | — |

## 3. Columns (first draft; refine after the Google Sheet trial)
Group by leg, labels exactly as DATE-LABELS-1 (sent to Lovable 5 Nov):
- **Order:** order #, product, qty, sets/names, priority/rush flag, reorder flag.
- **Press:** vendor, files link (signed), "Leaves the press" (est/actual), inbound tracking.
- **Hub:** "Arrives at hub" (est/actual), received ✓ + count check, condition notes/photo.
- **Outbound:** "Ship out by", service (UPS Ground / 2nd Day / Next Day Air, with "comped" badge), blind-ship / white-label flag, ship-to (hub view only), outbound tracking, "Delivers to customer" (est), customer event date.
- **Staff-only:** customer name, price, vendor cost, margin, notes, owner, Needs-you status.
- Every date shows a confidence chip (high/med/low) and turns red when it's after the event date.

## 4. Must-haves
- Per-role column visibility enforced server-side (row-level + column-level), not just hidden in the UI. Least-privilege: external partners only see orders assigned to them.
- Inline editing of only that role's own columns; everything else read-only. Each edit is logged (who, when, old → new) and visible on the order page.
- Saved views/tabs per role: "Arriving this week", "Ship today", "Late vs event date", "Rush / Next Day Air".
- Filters, sort, search by order #; keyboard-friendly like a spreadsheet (arrow keys, tab, paste a tracking number).
- Export to CSV/XLSX for Hank (Google is blocked in mainland China without a VPN; an emailed Excel or our portal is the reliable route for him).
- Fast on slow internet and older laptops: paginate/virtualise rows, no heavy dashboards.
- Mobile-usable for Handy on the floor (scan or paste tracking, tick received).
- Bilingual labels for vendor view (EN + 中文).

## 5. Data that already exists (don't reinvent)
- Tables: `orders` (shipping_service, shipping_service_source), `order_items`, `vendor_assignments`, `vendor_shipments` + `vendor_shipment_orders` (inbound boxes), `shipments` (outbound), `comped_shipping`, `production_packages`, `proofs`.
- Functions: `order_hub_eta(order_id)` → eta_hub / eta_handy_dispatch / eta_customer + confidence; `shipping_upgrade_advice`; `agent_set_shipping_service` / `ship_service_change` (service changes with audit).
- Existing surfaces to extend rather than duplicate: the Handy fulfillment portal and the vendor portal (`/vendor/order/PP-…`).
- Related builds in flight (5 Nov): DATE-LABELS-1 (date labels by leg), SHIP-SERVICE-AGENT-1 (agents change service), ORDER-CALM-1 (calmer order page).

## 6. Design direction (Austin's standing preferences)
- Admin vibe: soft, rounded, "bubblier Google AI" balanced with Claude/Anthropic tightness where space matters; intuitive for a first-day hire; non-essential info collapsed, not removed.
- Top-tier product polish: consistent control shapes, even spacing, balanced rows, readable dark mode with accessible contrast, alerts only as loud as the real urgency.
- Every screen answers: what happened, what's next, which button moves it forward.
- Firewall in every external view: no vendor names, costs, margins, production location or freight routes outside staff.

## 7. Deliverables for this phase
1. One-page IA: roles × views × columns matrix.
2. Low-fi wireframes: staff grid, Handy grid (desktop + phone), vendor grid, edit history drawer, saved-view switcher.
3. Key UX flows: Handy receives a box → ticks received → enters outbound tracking; Hank enters inbound tracking; staff changes service to Next Day Air comped; a late-vs-event alert.
4. Hi-fi UI for the staff grid and the Handy grid (light + dark).
5. A short build spec Lovable can take as-is (data, permissions, components, tests) — held until Austin approves.

## 8. Not in scope (yet)
- Replacing the order page or the Today board.
- Customer-facing views (customers keep "Ships" + "Delivers" in their portal).
- Two-way sync with Google Sheets (we're replacing it, not syncing it).

## 9. Open questions for Austin
- Does Hank get a login to our vendor portal, or an emailed Excel each day?
- Should Handy see the customer's event date, or only "Must deliver by"?
- Who can mark an order "shipped": Handy only, or staff too?
- Any Handy pricing/invoicing columns (per-box fees) once the money talk happens next week?

## 10. Rules to respect
- Project instructions: one voice per customer, firewall, log side ideas in `claude/command-center/IDEAS-INBOX.md`, log Lovable sends in the day's send log, close with a `00-status.md`.
- AI cost: this is a one-off build, no recurring AI. Anything scheduled needs Austin's OK with a cost estimate first.
- Lovable publish is Austin-only.
