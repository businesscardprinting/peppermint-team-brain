# Override 2026-10-06 (Austin, Cowork, Order Concierge follow-up)

Austin, by voice, after the Concierge run 09 report (39 red). Newest rules win over older playbooks. Linked from the standing overrides. Carried out in the same session; evidence in `claude/command-center/order-concierge-runs/2026-10-06-run-09.md`.

## 1. Late-order goodwill is Austin's call, and he made one (PP-2026-0595, Kenneth @ BlackOak FI)
"If you want to offer him a store credit towards a new order, you can give him a choice, like a 15% store credit towards a new order, or a 5% partial refund. If you think this is appropriate, please feel free to push back."
- Sent 2026-10-06 ~14:30 UTC as Austin: choice A) 15% store credit ($142.50 on the $950 order) toward a new order, or B) 5% partial refund ($47.50) to the original payment method. Both sit on top of the 500 shipping Next Day Air free and the 100 flat cards already promised.
- **This is an Austin override of "never credits, refunds or discounts"** (that rule covers quality complaints). It covers this late order only. It is not a template.
- If Kenneth replies A or B, route it to Austin. Agents never issue the credit code or the refund; a partial refund is executed by staff in Stripe.
- Still owed by EOD Wed Oct 7: the written answer on the Oct 15 delivery. Do not promise Oct 15 unless the vendor has confirmed a ship date by Oct 13. If it can't be met, the cancel-for-full-refund option he asked for applies (FTC Mail/Internet Order Rule: notify before the date and offer cancellation).
- Pushback recorded for Austin: a credit or 5% does not answer his demand (a date). The date answer matters more than the percentage, and a credit is worth little to someone threatening to leave.

## 2. Julia Fulk, RPP-2026-0073-2: apology comes from Austin, never names a staff member
Sent 2026-10-06 ~14:35 UTC as Austin: the Oct 3 "delivered" note was a mix-up on our end, the full reprint (6 sets) is in production, Oct 22-24 is still the target, the first week of October had regularly scheduled press maintenance, tracking will be posted here, check-in by Fri Oct 9.
- Austin said it was Francis's mistake. The customer message does **not** name Francis or any staff member (our call: it blames a colleague in front of a customer).
- The message lint blocks the word "estimate"; say "window" or "target".
- Owed: Hank's confirmation of the Oct 22-24 date and of the edge colour on the die-cut shape; the Oct 9 check-in (Orders Autopilot posts it as Austin).

## 3. Cameron Gordon, PP-2026-0672 / QR-2026-1303 (she/her)
- Cameron is a woman. Use "she" and "Cameron" everywhere.
- The reorder quote (200 $1,995, 250 $2,395, 300 $2,750, shipped to Los Angeles) was already sent by the Quote Autopilot at 04:30 UTC. **No parallel quote.** Cowork sent the follow-up as Austin on the quote thread at ~14:30 UTC: same art or new art/playlist (new art needs to be seen at once to count ink colours), and submitted, confirmed, paid and proofed by the end of this week (Fri Oct 9); Tue Oct 13 is the outer limit.
- A straight reprint of the same art needs no proof. New art or a new playlist link gets a proof and a re-quote if the ink count changes.
- Target for the Nov 13 Los Angeles event: submit by Oct 9. Never promise an in-hand date to the customer beyond what the quote said.

## 4. CLF (Michael) gets no new work. New runs go to the new NFC makers
Austin, on the Cameron reorder: "I really don't want to send this to Michael even though he's the one who printed the last one and they were happy with it... I don't want to use him."
- For new NFC, metal and hybrid runs, RFQ the new makers only: CARDMAKER (Will), Foison (Nicole), Vigor (Barry), Union (Bella Luo), RFIDup (Jason). Authorised by Austin for this product family on 2026-10-06 (new vendors are normally an Ask).
- CLF's reply to VQR-2026-0034 (2.2 USD/pc at 200 and 250, 2.1 at 500; DHL 114 / 137 / 152 for 200 / 250 / 500) is reference only. VQR-2026-0034 went to CLF at 04:31 UTC before this rule; it is not to be acted on.
- Orders already with CLF (0604, 0620, 0634, 0669, 0672 first run, RPP-0537) stay with them; Francis chases their acknowledgements.
- RFQs sent 2026-10-06 ~14:35 UTC in each maker's existing thread with the spec, a photo of the first run, quantities 200 / 250 / 300, express to Los Angeles, LIVE ORDER, answer by Fri Oct 9. The Vendor RFQ reply listener (trig_01RuHim9Zg7Ca3PxhFAQAK82) logs the replies in `claude/vendor-sourcing-nfc-plastic-metal-2026-09-29.md`.

## 5. The Dispatcher sits above everyone, Austin included
"It should sit above everybody, even including me... assigning in the most optimal way the right task for the right people... not allowing them to prioritize themselves. I mean, they can within reason."
- Priority order for every task the Taskmaster (and later the Dispatcher) hands out: 1) time sensitivity (deadline within 24 h, a customer waiting, MAYDAY), 2) client importance (Opportunity tier A/B/C, repeat or high-profile client), 3) deal size, 4) how long it has been waiting.
- Fit: **Bailey** is Austin's number two on creative and customer taste; **Francis** is the order-processing person, best at moving things forward (vendor chasing, tracking, records); **Tom and Aurora** are prepress; **Austin** takes money, new vendors, Lovable, Stripe and the big client calls, and receives his tasks through the Needs you card with a default and a deadline.
- Context for each task comes from the logs (order and message history, `staff_events`, process mining), never from watching screens.
- Where it stands: the Taskmaster is live (email only); the full Dispatcher is not built. See `claude/team/taskmaster/00-spec.md` and the Ask in Needs you (Dispatcher v1).

## 6. Team pings: WhatsApp first, email as the fallback
"I prefer WhatsApp because I know that notification everybody hears when their phone makes that kind of noise."
- WhatsApp Business is not connected (no active Composio WhatsApp connection, no phone number ID). Until it is, pings go by email only. Tell Austin plainly when a WhatsApp ping was asked for and could not be sent.
- Idea parked: a ping and messaging system inside the admin (see Parked ideas below).

## 7. Concierge red list is routed by owner
Owner split sent by email 2026-10-06 ~14:40 UTC (Francis, Bailey, Austin, plus Hank as vendor). Austin: decisions, money, customer voice. Francis: vendor acknowledgements, late and unassigned orders, tracking, records. Bailey: spec matches, proofs, physics options. The Taskmaster reads the Concierge red alerts (`operational_alerts` where `alert_type like 'concierge_%'` and `resolved_at is null`) and builds each person's plan from them.

## Parked ideas (from this chat)
- **Ping / messaging system in the admin back end.** Austin: "maybe we need to make some sort of ping, kind of messaging system in our back admin... put that on the sideline." WhatsApp and email are fine today; a native in-admin ping would be the third channel. Fits inside the Dispatcher v1 build.
- **Concierge alerts panel on the admin dashboard** (the plan's Part B gate 6): not confirmed built. Pairs with the Ask to fix the hourly recheck job that closes late-order and complaint alerts as soon as a vendor is assigned.
