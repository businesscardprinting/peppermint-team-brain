# Case study: PP-2026-0726, Chad Montgomery. A paid order that went silent

**Opened:** 6 Oct 2026 ~03:15 Berlin, Cowork, from Austin ("use this as a case study... we don't want anything to fall through the cracks").
**Order:** A2 flat correspondence cards, 500, hot foil front, $595 (QR-2026-1186 → PP-2026-0726, order `0133610c-38dc-47e2-bb45-2ea8ebf318f2`, customer chadbmontgomery@gmail.com, [phone removed]).
**Related:** `claude/orders/stuck-orders-expedite-2026-10/00-status.md` (8 more orders with the same scope hole), `claude/incidents/auth-lockout-2026-10-05/00-status.md`, canonical curation knowledge `claude/estimating-dept/finish-curation.md`.

## Timeline (UTC; Berlin = +2, Pacific = −7)
| When | What |
|---|---|
| 28 Sep 19:06 | Quote request: **gold** hot foil, warm white/ivory **cotton** that feeds a typewriter, matching **envelopes** with return address on the flap. 5 staff FYIs, none read. AI auto-reply drafted in test mode, not sent. |
| 29 Sep 13:13 | Quote sent (~18 h later): **copper** foil, 16pt off-white, 500 $595 / 1,000 $795, optional $95 vectorize. Cotton and envelopes not addressed. |
| 29 Sep 21:14 | Paid (Stripe Link). Order created, spec copied as "Copper Foil". |
| 29 Sep 21:21 / 21:27 | Chad on order thread: gold / vintage gold instead of copper; contact line to foil. **No notification fired** (customer messages create none). |
| 30 Sep 07:39 | Francis: "One of our designers will prepare your proof shortly." No assignment. |
| 2 Oct 17:21 | Chad: can it be gold or antique gold, as asked at the start? |
| 3 Oct 12:36 | Francis: "Everton will prepare your digital proof with Gold and Antique." Tom never assigned or notified. **Last staff touch.** |
| 3 Oct → 5 Oct | Orders Autopilot ran ~60 times, "nothing due": order outside scope (`created_at < 1 Oct`, `safety_gates_exempt=true`). |
| 5 Oct 15:30 | COMP-KIT-1 FK breaks every customer order page (AUTH-LOCKOUT incident). |
| 5 Oct 21:06–22:01 | 46 sign-ins; 9 magic links. 21:13 contact form ST-261005-164 "you all took money from me" (action notif to Francis, unread). 21:14 live chat ("6-digit box, 8-digit code"). 21:18 order thread. 21:26 Google Voice SMS ×5 (ST-261005-166). 21:49 email: "feeling robbed out of 595.00". **4 channels in 15 min.** |
| 5 Oct 22:04–22:17 | Austin texts from his phone, then live chat: first staff reply in ~57.7 h. |
| 5 Oct 22:24 | Lockout fixed (FK dropped). 22:45 fix email. |
| 5 Oct 23:10 | Chad gets in: "when can I see a proof?" 23:22 SMS: "gold or antique gold, not copper". |
| 5 Oct 23:59 | **Proof v1 + plates v01 sent** (expedite chat): vector rebuild free, Gold vs Antique Gold side by side, contact line foiled, cotton pick, 15% thank-you. **6 d 2 h 44 m after payment.** |
| 6 Oct 00:10 | Austin GV: /foil page + 4K video, special roll +$75, Antique Gold pick = 176-2M (Instagram penguin on pinstripe). |
| 6 Oct 00:38 | Envelope add-on quote (250 $395 / 500 $450 / 1,000 $595). |
| 6 Oct 01:12 | GV texts mirrored to the order thread (cmd 66bdde24) + internal record note 134f0311 (Austin asked). |

**Gap:** 58 h with no touch; payment → proof 146.7 h; quote request → proof 7 d 5 h. As of 01:12 UTC 6 Oct Chad has not opened the proof (last activity 23:23 UTC 5 Oct). 12 h nudge due ~12:00 UTC 6 Oct.

## Root causes
1. **Quote didn't match the request.** Asked gold + cotton + envelopes; quoted copper on 16pt, no envelopes. The wrong spec flowed into the order and the customer had to correct us three times.
2. **No owner after payment.** Promises ("shortly", "Everton will prepare") created no assignment, task, note or clock.
3. **Autopilot scope hole.** `created_at >= 1 Oct` and not `safety_gates_exempt`: old paid orders belonged to nobody.
4. **Customer messages invisible.** No notification on order-thread messages; order FYIs to 5 people (incl. an outside vendor contact), unread.
5. **SLA clocks start at the proof.** "Paid, no proof" could never fire.
6. **Raster AI art had no path.** $95 vectorize not bought; nothing flagged foil-from-raster.
7. **Lockout turned silence into a crisis.** Two tickets unassigned; Austin personally rescued it after midnight Berlin.
8. **Antique gold ambiguity.** "Antique gold" was never pinned to a swatch code until Austin did it by text.

## Fixes
- **Rule (standing overrides 2026-10-06 ~03:15):** no paid order untouched > 48 h; every paid order in Orders Autopilot scope regardless of date or `safety_gates_exempt`; every promise carries an owner + time; customer message reply clock; foil colour words pinned to a code.
- **STALL-1** (Lovable, `umsg_01m47ch3ddf4ma357mj0rn1yb4`): stall watchdog every 15 min, amber/red/MAYDAY ladder, action notifications for customer messages, auto-claim unowned orders, multi-channel or "scam/robbed" = instant MAYDAY, `order_stalls` lane for agents, replay test on this order.
- **CURATE-1** (`umsg_01m47cj5dgefxan5asaw07k5s2`): shared `curation_knowledge` store (34 seed rules) read by live chat, Studio and quote/order agents; draft-rule learning loop.
- **FOIL-VIDEO-1** (`umsg_01m47chd87frp8xt72nta99em6`): /foil 4K video play button.
- **Francis + Bailey email** from info@ (Gmail `1a10ec9b1c6b1ab7`): timeline, why it matters, 5-point rule, asked Francis what broke.
- **Quote side (Estimating):** a quote must answer every material/finish the customer asked for (paper, foil colour, add-ons like envelopes) or say why not in one line. Pending in the casebook (see 00-status of estimating-dept).

## Lessons for the agent team
- A customer who reaches out on 2+ channels is scared, not annoyed. Answer within minutes, from one voice, with a real time.
- The proof is where taste shows: pin colours to codes, offer "As you sent it" + "Our take", walk the layers (paper → ink → foil → finishes).
- Never let a human's promise stand without a machine-visible owner and clock.
