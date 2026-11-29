# Today freshness rule (Austin, 16 Nov 2026)

Austin: "The Today list needs to be fresh information always, and when I request one manually it should be as fresh as possible. If the robots are unsure, leave notes so I can double-check." Applies to every list for Austin or the team: Taskmaster plans, Team Desks, the admin Today board, and any Cowork "daily list" chat. Wins over older playbooks.

## Before anything goes on a list, check it is still open
For each candidate item (ask, board row, order, quote):
1. **Server first.** Run the Ops Bus `today.freshness_check` (or `select today_freshness_check(<Berlin date>, false)`) once at the start, when it exists (TODAY-FRESH-1, built 16 Nov, needs Austin's publish). It auto-ticks clearly finished items with a reason and flags "🔎 Looks resolved?" ones.
2. **Order / quote.** Status, shipped_at, tracking, refunds, amendments, RPP/RRPP created, quote converted/paid/archived, after the item was created.
3. **Thread.** Last customer-facing post and last human internal note on the order/quote thread after the item was created (ignore stall-watchdog and automation rows). A decision from Austin in an internal note counts.
4. **info@ Gmail.** Search the order/quote number and customer email for the last 14 days (Composio GMAIL_FETCH_EMAILS, account gmail_havel-katik): customer replies, vendor answers (Hank 45948664@qq.com, 4over, CLF, Luxury Cards), shipping notices.
5. **Today board.** Is it already ticked in any lane today or yesterday (done_at / done note)?
6. **Hub sheet.** For shipping items, the Peppermint x Handy sheet (1ktcLKaQkEWfkysCnzrJ1rbx7dBEInIjV7of5o9m4kP0): Handy ship date + tracking.

## Then
- **Clearly done:** don't list it. Tick it on the board (done_at + "✓ <reason>") and, for a pending ask, set status 'done' with human_note "Resolved: <reason>". Leave it visible as finished; never delete.
- **Unsure:** list it at the bottom with a one-line "🔎 Looks resolved? <reason>, please confirm." Never present it as live.
- **Money asks** (refunds, credits, invoices, vendor payments) are only closed on hard evidence (refund row, Stripe refund, paid amendment, vendor shipped). Otherwise unsure, not done.
- A manual request ("give me my list") always runs this check fresh; never reuse a list built earlier in the day.

## Why
16 Nov: five settled items were presented to Austin as open (Bonhomie 0638, Skale 0672, Alex 0708, Julia 0643, Holly QR-1887). Each cost him a round trip.
