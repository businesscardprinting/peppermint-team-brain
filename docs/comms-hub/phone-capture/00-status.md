# Phone on every order (PHONE-REQ-1) · 00-status

Owner: Cowork (Austin chat). Started 10 Oct 2026 from PP-2026-0504 (James Engel @ The Theta Fund).

## Rule (Austin, 10 Oct; board run: fold into the top of standing-overrides.md)
"I thought we were requiring a phone number for everybody exactly for this reason."
1. Every customer with a quote or order has a mobile number on file. Required on every quote and checkout path; never verified (no SMS code), and paying never needs a login (6 Oct override stands).
2. The phone is for reaching people when a job stalls. Proof silent 24 h and no phone → ask for one on the next natural touch.
3. Payer ≠ requester: payer phone goes to `orders.payer_phone`, never over the requester's profile phone.

## Where it stands
- Phone is NOT required today. Paid orders with any phone: Oct 62/66, Sep 106/113, Jul 70/117. 14 open paid orders have none; 293 of 543 paying customers have no profile phone. Leaks: quote-pay with no address (0771, 0777), admin reorder (0709), comped (0796), Apple sign-in (0504).
- **Sent:** PHONE-REQ-1 (`umsg_01m4jp92k1eev8s7j0e4mwctph`, BUILD only, 10 Oct ~10:45 UTC): required field on all paths, Stripe phone backstop, admin "No phone" chip + counter, portal banner, `/phone?t=` capture page, `customer.phone_capture_link`, `phone-capture` service email (wave A open orders on publish; wave B all paying customers on a 48 h timer, 100/day, pausable). Also asks Lovable to slim stripe-webhook (4.6 MB, failed to redeploy at 09:21).
- **Interim:** inbox note `9c61bc34` tells Orders Autopilot to ask for a mobile on its next touch on the 14 open no-phone orders.
- **PP-2026-0504:** no phone anywhere. Austin posted on the thread 10:32 UTC; direct Gmail from info@ 10:38 UTC (Gmail `1a125629d5c0b60b`, proof v2 jpg, asks for approval, back as is or contact lines, best mobile; GV line offered). The 8 Oct Gmail (`1a1193dca91825e8`) did not bounce. Ask `542ece7b` closed; handoff + inbox `c8d8b7e4` to Orders Autopilot (no nudge before Mon 12 Oct 10:38 UTC).

## Next
1. Austin publishes PHONE-REQ-1 (Lovable report first: audience counts, stripe-webhook deployed?). Wave A goes on publish; wave B at publish + 48 h unless paused in /admin/email.
2. After publish: check one test quote, /pay/quote and cart can't submit without a phone; grep the live phone-capture email for vendor names (none expected).
3. If James replies or gives a number, Orders Autopilot saves it and moves the proof.
