# Vendor Bid Board + Opportunity Desk · vision and phased plan (Austin, 18 Nov 2026)

Austin, 18 Nov (quote sweep chat), the asks:
- one link a vendor (or many vendors) can scroll and bid on in bulk;
- structured prices that pipe back so agents auto-calculate the end-client price;
- auto-RFQ the moment a project lands, whatever the channel;
- a preliminary v1 quote now, a confirmed v2 after bids or a call;
- a sourcing agent (Firecrawl / Alibaba) when we have no capable vendor;
- an invited, not public, procurement-style job board;
- leads split across Austin, Francis, Bailey, Aurora and Tom so customers feel a human.

## Principles
1. **One spec, many vendors.** Every quote option becomes a normalized *spec card*: product type, size, stock, print, finishes, quantities, ship-to, need-by. Every vendor bids on the same card, so bids are comparable row for row.
2. **Pull, not push.** Vendors get one standing link to *their* board and one digest per day. No email per job. Nobody gets bombed.
3. **Only matched jobs.** A vendor sees a job only if its capability tags (`vendor_directory.can`, MOQ, regions) match the spec card. Vendors can mute categories.
4. **Firewall by construction.** The board shows spec, quantities, ship region and due date only. Never the customer, their contact, our selling price, or other vendors' bids (sealed bids).
5. **Two quote states for the customer.** *Preliminary* (v1: instant, cost-book based, with a render and a 2D proof) and *Confirmed* (v2: real bid + our multiplier, or set after a call). Typical specs can check out at v1 (we hold the price). Wild specs and $2k+ go call-first.

## Flows
**Customer:** request (form, Studio, ticket, email) → v1 quote + render + proof within minutes, with the line "Confirmed price from our estimators within 24–48 h, or on a 10-minute call" → v2 lands, or the call locks it → pay → proof → production.

**Vendor:** daily digest "N new jobs match you" → magic link to their board (phone-first; EN/中文/RO) → filter by category or due date → per row: price per tier, setup, freight, lead time, can/can't, question, file → "Submit all" (bulk) or paste a CSV → they see their own open, won and lost bids plus a response-time score.

**Peppermint staff:** an Opportunity Desk with one row per deal: stage (New → v1 sent → Bids in → v2/call → Paid), owner, value, need-by, close score, next action. Comparison drawer per job: bids side by side, landed, our price at the category multiplier, margin flag, "Award" → PO to the vendor.

**Agents:** auto-RFQ on intake to the top 3–5 matched vendors. When fewer than 2 capable vendors exist, a sourcing agent searches Firecrawl / Alibaba and proposes new vendors for Austin's one-tap OK (new vendors stay Austin-only). Bids land → recompute v2 → Closer sends "confirmed price" or books the call.

## Assigning deals to humans (proposal)
Score = value × close-likelihood (replies, call booked, sample sent) × urgency (need-by) × staleness. Routing:
- **Austin:** $2k+, packaging/boxes, strategic accounts, price escalations.
- **Bailey:** calls, proofs, frosted/plastic, US mornings.
- **Francis:** vendor chasing, order handoff, PH-hours follow-ups.
- **Aurora / Tom:** design-heavy quotes, rebuilds, file questions.

Each person gets "My deals" on the Today board (existing `today_board_items` lanes). Human-touch triggers move a deal to a person: the customer asks for a human, a price objection on $750+, proof v3+, a "feels like a bot" signal.

## Phases
- **0 (this week, no build):** a shared Google Sheet "Open RFQs", one tab per vendor group, one row per spec card, price columns. Vendors get the link plus a WhatsApp ping. An agent reads it twice a day into `vendor_quote_requests` ($0 AI, plain read).
- **1:** publish RFQ-SHEET-1 (Ops Grid Quotes tab, one intake, ping vendor, paste answers) → then VENDOR-BID-1: tokenized vendor board link, bulk bid entry, CSV, sealed bids, daily digest.
- **2:** spec cards on every quote option; auto-RFQ on intake; v1/v2 quote states on the customer page; the pricing engine recomputes v2 from bids.
- **3:** sourcing agent; vendor scorecards (speed, win rate, quality issues); suggested award; the Opportunity Desk with owners and scoring.
