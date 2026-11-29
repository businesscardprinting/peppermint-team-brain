# Vendor Desk (admin): status

Started 2026-10-02 at Austin's request. Mockup: https://claude.ai/artifact/JWEznYoS7HQBPueaKw7NmR

## Log
- 2026-10-02 21:10 UTC: **QR-2026-1250 (CARDMAKER reply) closed + archived** at Austin's request ("vendor quotes don't belong in the client quote list"), reason "Routed to support ticket", note added. Vendor Desk is not built yet, so the vendor thread stays in Support: ST-261002-078 (steel live-order reply) and ST-261002-081 (general RFQ reply) are both tagged `triage_class = vendor`, solved (answered by Austin's 17:49 UTC email with the design pack). Also retagged `vendor`: ST-261001-011 (Tianjun) and ST-261001-021 (Vigor), which the classifier had as `customer`.
- Why it happened: the ticket was classified `customer` on `weak:reply_subject` and auto-converted at 0.95 confidence. The routing rule below (vendor domain or reply to our RFQ subject → never a quote) is the fix; until it's built, any vendor reply on an RFQ thread can become a quote again.
- Not touched: QR-2026-1101 (suzanne@handybindery.com, "Custom Labels", quoted). Handy is our fulfillment partner; Austin to say whether that is a real job for them or vendor talk.

## Why
- Vendor email lands in Support and sometimes becomes a quote (Cardmaker's RFQ reply became QR-2026-1250). 9 tickets were triaged `vendor` in the last 30 days and nothing routes them anywhere.
- Most vendor talk happens on WhatsApp, so prices get keyed in by hand or never. Example: Hank's final QR-2026-1212 folder price came by WhatsApp and superseded his email price an hour earlier.
- Cost capture on vendor jobs (`order_item_vendor_assignments.production_cost`): Apr–Jun 128 of 271 (47%), Jul–Sep 0 of 247, Oct so far 0 of 8. Without it there is no per-job margin and no trend.
- `vendor_quote_requests` exists (Request Vendor Quote button, vendor portal response): 13 all-time, 9 with an answer, 4 pending since spring. VQR-2026-0012 stored quantities 100/250/500 as one number, 4100250500.

## Design (three tabs)
1. **Threads.** Vendors on the left, grouped (production partners / sourcing by category). Center: one thread per vendor across email, WhatsApp (logged or pasted) and portal notes, each message tagged to a VQR/QR/PP. When a message contains a price, the agent reads it into a structured bid and a human confirms. Open questions are tracked. Right: vendor card with capabilities, job counts and cost-capture rate.
2. **Price requests.** One RFQ goes to several vendors, and the bids line up per quantity. Versions stay visible (the old price crossed out). The panel shows what the bid does to the quote: landed cost, GM, markup against the 2.5× floor. "Lock as job cost" carries it to the order assignment.
3. **Margins.** Cost-capture KPIs, per job price / landed / margin / cost source, guess vs vendor-confirmed, and a trend chart that stays empty until most jobs have a confirmed cost.

## Routing rules
- Sender is a vendor profile or vendor company domain, or the mail replies to one of our RFQ subjects/threads → Vendor Desk, never a quote.
- Any ticket or quote gets "Move to Vendor Desk".
- Vendor messages carry specs only; customers never see vendor names.

## Data rules
- No move to production without a cost (portal, confirmed message, or benchmark marked as one).
- Quantity tiers are separate fields.
- Price changes are versioned with source and author.
- The vendor invoice is matched to the job cost; gaps over 5% are flagged.

## Open with Austin
- Approve the direction, then write the Lovable discovery prompt (existing vendor tables, portal routes, triage classifier) before the build prompt.
- WhatsApp: start with "paste chat / screenshot → read prices". A WhatsApp Business API link comes later with the comms hub.
- Related: `claude/kickoff/vendor-fulfillment-portal-refresh-kickoff.md` (vendor side) and B1 Part 4 (vendor companies).
