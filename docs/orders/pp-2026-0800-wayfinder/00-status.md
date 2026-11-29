# PP-2026-0800 · Jesse @ Welcome Stranger · 1,000 Wayfinder Waikiki letterpress notecards · status

Updated 12 Nov 2026 ~20:20 UTC (Cowork, Austin chat).

## Where it stands
- Hank shipped direct to Hawaii (Austin-approved; Jesse confirmed "same address" 16 Oct). DHL Express 8696756821, shipped 9 Nov, DHL ETA Fri 13 Nov. Ship-to: Wade Tekano, Wayfinder Waikiki, 2375 Ala Wai Blvd, Honolulu HI 96815.
- DHL is holding it for import duty: **USD 82.63**, billed to the receiver. Pay link is in DHL's emails to info@ (11 Nov 04:07 and 12 Nov 04:14 UTC). Unpaid duty means the box can go back to the shipper.
- **Austin, 12 Nov: Peppermint pays the duty, not the customer.** This matches override 2026-11-06 rule 3 (DDP on customer orders).
- Jesse got DHL's duty emails (they name the Shenzhen shipper). He asked 11 Nov 21:00 UTC whether this was us and why he'd had no tracking, then asked 12 Nov 19:33 UTC whether it's legit. **Still unanswered by us.** Francis's 05:29 reply ("let me know how much you pay") implied that Jesse pays.
- The 07:53 internal note saying "told Jesse no need to pay" was wrong. That reply was blocked. Corrected in internal note 6ee4c93a.
- Orders Autopilot run 362 reply failed (banned word "waybill", then acting_user_id null).
- An agent reply from this chat was refused by the safety check (money commitment). The draft reply is with Austin.
- Thread hold `cowork:austin-pp0800-duties` until ~00:15 UTC 13 Nov.

## Blocked
- Tracking can't go on the order or into `shipments`. The inbound-tracking guard (`_inbound_tracking_hard_guard`) rejects any number found in `vendor_shipments` (row 733d93df, carrier "DHL-To Hawaii"). There is no exception path for Austin-approved direct ships, so the order stays in `production` and no shipped email goes out.

## Next
1. Austin pays USD 82.63 on DHL's link.
2. Austin sends the reply to Jesse (legit, we pay, don't pay, receipt = reimburse, tracking number).
3. Hank: direct-to-customer boxes ship DDP (shipper pays duty), or the duty is deducted from his invoice. Austin decides.
4. Lovable fix (idea): a "direct-ship approved" flag on `vendor_shipments` so the guard lets that one number through to the customer's order.
5. After delivery, mark the order delivered.
