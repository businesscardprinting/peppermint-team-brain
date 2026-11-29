# Email playbook log (newest first, ≤15 lines per entry)

## Mon 19 Oct 2026 — Email Desk weekly run #1
- Live 9 days. Flows only so far; first campaign (F3-1) sends Tue 20 Oct. Switch on.
- Last 7 d: 111 flow sends (welcome 70, kit 26, studio 8, vip_quiet 3, reorder 2, post_purchase 1). 28 d: 214 sends, 1 hard bounce (0.5%), 0 complaints, 0 unsubscribes. Deliverability fine.
- Money: 0 email-attributed orders (last-click or influenced) in 28 d; 1 quote from the kit flow; 2 VIP offers clicked, 0 redeemed. Too early and too small to judge.
- Open tracking is off (0 opens recorded), so click rate is the only engagement read; only 5 click events in 28 d across all streams.
- Bug: 19 vip_quiet F6-a sends failed 12–14 Oct (Resend 422, newline in subject) and were never retried: our top quiet customers (e.g. Edward @ HP Tuners, Michelle @ Enduraplas, Garett @ The Minifig Co). Sent EMAIL-VIPQ-RETRY-1 (umsg_01m59bh12efqw8bvpbga6hd0w8).
- Replies: 1 ticket after a marketing send (ST-261014-130, kit flow). No "too many" pattern.
- Stop: nothing yet (nothing has run long enough). Scale: nothing yet.
- Flow test for the next 4 weeks: welcome step 1 subject A/B only (one variable), winner by click rate; read at ≥300 per side or 16 Nov, whichever later.
- Submitted: C-1 "Letterhead and envelopes that match your cards" (Tue 17 Nov, last order 6–12 months ago, non-VIP, 139 eligible today, no offer); C-2 "Starting January with new cards?" (Tue 8 Dec, all eligible non-VIP, engaged first, 1,476 today, no offer). Both A/B subject, 20% test, click winner. Templates C-1/C-2 in email_templates.
- Learned: segment tokens are `recency:{0_90,91_180,181_365,1_2y,2y_plus,never}` and `tier:vip`; multiple include tokens AND together (two recency buckets gave 0). email_campaigns needs heading/opening_text/feature_text/discount_code non-null; copy an existing row.
