# RFQ → Purchase Order → Live order · blueprint + status

Owner chat: "RFQ vendor sheet + purchase order management" (Cowork, Austin, started 18 Nov 2026). This chat owns the RFQ → award → PO → order lifecycle. The "Open Quotes Prioritization Suite" chat owns customer-side quote priority; the Ops Grid lane (`claude/ops-sheet/00-status.md`) owns the grid itself. Long-range vision: `claude/vendor-rfq/bid-board-vision-2026-11-18.md`.

Austin, 18 Nov: "We need a clean way to organize all these quote requests we're sending out to multiple vendors for multiple projects… clean for the vendor, automated, and moving something from a quote into a purchase order or a live confirmed order very clean, organized, and trackable… not dropping things through the cracks, losing opportunities, or stalling projects." The PO idea came from Suzanne (Handy).

## Live data, 18 Nov ~07:00 UTC
- `vendor_quote_requests`: 659 total. 447 pending (open), 148 marked Stale by RFQ-SHEET-1 (migration 0750 applied), 26 responded, 21 cancelled, 16 send_failed, 1 applied. 111 created in the last 7 days.
- **Only 31 of 659 (4.7%) have a vendor answer recorded. 0 have ever been awarded in the system.** Answers live in WhatsApp and email; the sheet doesn't know who won.
- `vendor_rfq_rounds` 64, `vendor_rfq_recipients` 537.
- **No PO tables exist.** No `vendor_rfq_offers` (RFQ-DESK-1 was never sent). The award → vendor handoff (GRID-FINISH-1) is built but disabled.

## The three overlapping builds, and the call
- GRID-3 Quotes tab (built), RFQ-SHEET-1 (built 18 Nov, not published), RFQ-DESK-1 `/admin/rfqs` (written 22 Oct, never sent).
- **Call: one home, the Ops Grid Quotes tab.** RFQ-DESK-1 is retired as a separate page. Its good parts (structured offers table, landed-cost math, compare drawer, decision log) move into the grid as RFQ-BIDS-1.

## The lifecycle (one record, one colour per stage)
**Job** (spec card, linked QR/PP) → **RFQ round** → **Bids** (vendor × tier × freight) → **Award** → **PO** → **Production row** (Ops Grid) → **Received at Hub** → **Invoice matched** → **Closed**.

RFQ states: Draft · Sent · Pinged · Answered (partial / complete) · Compared · Awarded · Not chosen · Customer lost · Stale.
PO states: Draft · Issued · Accepted / Question · In production · Shipped (partial ok) · Received at Hub · Invoiced · Closed. Plus Revised (v2, with change log) and Cancelled.

Rule: **Award ≠ PO.** A bid can be awarded for pricing before the customer pays. A PO only issues when the order is paid (and, by default, the proof approved). Long-lead items can get a "pre-production PO" at payment.

## Anti-crack rules (alarms, $0 AI, SQL timers)
1. RFQ no answer 24 h → auto re-ping (email + WhatsApp share link); 48 h → Francis, with the next matched vendor suggested.
2. Quote paid but no awarded bid → red on the grid + Today item for the owner.
3. **Paid order without an Accepted PO after 1 business day → red** (39% of Hank jobs had no ack, Suzanne data 5 Nov).
4. PO price ≠ awarded bid → flag, owner sees the difference.
5. PO past ship-by with no tracking → amber at day 0, red at +2.
6. Vendor invoice ≠ PO total → hold payment, flag (ties to INVOICE-RECON-1).
7. Customer quote dies → its RFQs close as "Customer lost" automatically (no zombie rows).

## Vendor view (one link, phone first, own language)
Tabs: **Quote requests (N waiting)** · **Purchase orders (N to accept)** · **In production** · **Shipped**. Bulk price entry row by row; one-tap Accept or Question on a PO; PO PDF in their language with the PO number for carton labels. Never: customer, sale price, margin, other bids.

## Staff view
Ops Grid Quotes tab: one row per job, nested vendor bids, cheapest / fastest / best-value badges, sell ÷ landed chip (owner only), Compare drawer, **Award → Create PO** pre-filled. PO drawer per order: PO number, version, vendor ack, ship-by, tracking, invoice match. Hub (Handy) sees every PO inbound to them with the PO number they match cartons to.

## Build sequence
1. **Now:** Austin publishes RFQ-SHEET-1 (and the grid builds it sits on). Verify the four intake doors on real data.
2. **RFQ-BIDS-1:** structured bids table + compare drawer + award + RFQ alarms 1–2 and 7, inside the grid. (Replaces RFQ-DESK-1.)
3. **PO-1:** `purchase_orders`, `purchase_order_lines`, `purchase_order_events`; Award → Create PO; vendor Accept/Question; PO PDF; PO number on hub view and carton label; alarms 3–5. Finishes GRID-FINISH-1's disabled handoff instead of building a second one.
4. **PO-2:** invoice ↔ PO ↔ received match (alarm 6), change orders, partial shipments, reprint POs linked to the original.
5. **Later (vision doc):** auto-RFQ on intake, daily vendor digest, v1/v2 customer quotes, sourcing agent, vendor scorecards.

## Decisions for Austin (pick, and default if silent by Fri 20 Nov 12:00 UTC)
| # | Decision | Pick / default |
|---|---|---|
| D1 | PO number format | Order number + vendor code: `PP-2026-1096-HK` (split jobs `-HK-A/-B`; sample stock `INT-…`). Handy matches cartons on it. |
| D2 | When a PO issues | After payment + proof approval; pre-production PO allowed at payment for long-lead items. |
| D3 | Vendor must click Accept | Yes, within 1 business day; auto re-ping, then Francis. |
| D4 | Who can issue a PO | Any staff for an awarded bid at or above the margin floor with an existing vendor; Austin for new vendors, red margin, or PO cost over $2,000. |
| D5 | What Suzanne meant by PO | Ask her at the next call: does Handy want a PO per vendor shipment or per customer order, and what must be on the carton label? |

## Pending / next step
- Austin: publish RFQ-SHEET-1; answer D1–D4.
- This chat: on his answers (or the default), write RFQ-BIDS-1 and PO-1 Lovable prompts, send in the 06:00 UTC window, log in the send log.
