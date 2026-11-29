# Golden Week delays: 12 Hank orders (Oct 2026)

Owner: Cowork (Austin chat), `cowork:golden-week-delays`. Started Mon 5 Oct 2026. Austin's brief: get ahead of every late Hank order while the factory is shut for China's National Day (Oct 1–7, back Thu Oct 8). Preserve the relationship, keep costs down, decide per customer, keep Francis in the loop, and report back.
**Reply handling since 6 Oct ~02:00 UTC: Orders Autopilot** (no follow-up desk exists; standing override 2026-10-06 "unowned → Orders Autopilot"). See the log.

## What every customer was told (5 Oct, ~15:44 UTC)
- "My pressman's floor shut down Oct 1–7 for a scheduled week of maintenance and retooling." Orders that were already late also got "they were already running behind, that's on us".
- New estimate: **ships from us around Oct 19–23**. RPP-0310 (window was Oct 23–28): **around Oct 30–Nov 4**.
- **Promise: a confirmed window by Fri Oct 9.** This must be kept.
- Never mention China, the holiday, Hank, 4over or Handy to customers.

## Gesture ladder (the rule Austin approved by delegation, 5 Oct)
1. **New order, no cards yet, late or about to be:** an opt-in free **holdover set**. That's 100 cards in the same design, flat-printed (no foil, emboss or edges), made at 4over, blind-shipped within a few days. Opt-in keeps the cost down (~$40 all-in each).
2. **Window missed by 5+ days:** add **UPS Next Day Air on the house** when it ships.
3. **Reprints (already let down once):** **photos before it ships** (free; Handy holds the box until we OK it), plus a **15% thank-you code** for the next order (single use, Stripe promo locked to the customer, expires 2027-04-05; precedent HEATHER15). Add Next Day Air when they're badly late or on a third run.
4. **Cross-border (Canada):** code only. No holdover and no air upgrade.
5. **Big account (Ophira):** photos + 2nd Day Air + a holdover for any named team member who's out + a call link. No % code on a $5.6k account.
- Never a refund or cash credit for a delay. One discount per order.

## Per order
| Order | Customer | Was due | Gesture | Notes |
|---|---|---|---|---|
| PP-2026-0545 | Elnaz Torabi (FL), $560, repeat | Sep 16–21 | holdover opt-in + NDA | silent since Aug 26 |
| PP-2026-0591 | Trish Baer, Holmes LG (cards for Garrett Bruner), $375 | Sep 16–21 | holdover opt-in + NDA | **holdover YES (6 Oct), Francis to place** |
| PP-2026-0622 | Curtis Bomgaars, Hoja (TX), $450 | Sep 25–30 | holdover opt-in + NDA | **HELD at Hank (6 Oct): cell → [phone removed], proof v3 then new plates** |
| PP-2026-0600 | Natalie Gitelmaker (FL), $385 | Oct 2–7 | holdover opt-in | she wrote "WHAT IS THE STATUS?" Oct 1; **holdover YES (extra 100), Francis to place** |
| PP-2026-0638 | Ella Furman (SC), $995, 2 names | Sep 30–Oct 6 | holdover opt-in (100 of each) | consult client |
| PP-2026-0642 | Luke Mensour (Ontario, CA), $595 | Sep 29–Oct 5 | LUKE15 | asked for any deadline; asked for a discount on this order 5 Oct → declined per ladder (6 Oct) |
| PP-2026-0303 | Reese Hanneman, Ophira (AK), $5,650, remaining sets | Sep 18–21 | photos + 2nd Day Air + holdover for named people + call link | Francis wrote it as "RPP-0303"; status still "production" |
| RPP-2026-0416 | Jesse Arneson, Welcome Stranger ($8.5k lifetime) | Sep 10–15 | photos (cards + hand tags) + NDA to both addresses + JESSE15 | the first pass of the reprint failed the emboss check |
| RPP-2026-0398 | Natalie Barney, Caruso Creative | Sep 16–21 | photos + NDA + NATALIE15 + **expedite (6 Oct): top of Hank's list, express freight on its own** | Reprint = 48pt cotton + PMS brown letterpress on logo (deeper deboss); $75 amendment. Hank acked Aug 27 (vendor_assignments 05292fb0); no ship date/tracking; Handy not received as of Sep 30. **Printed status unknown. Told ~Oct 14–16 delivered if printed, ~Oct 20–22 if not; answer promised Thu Oct 8 evening Berlin.** |
| RRPP-2026-0469 | Dmitriy Polyashov, Nick & Sons | Oct 7–9 | photos + NDA + DMITRIY15 | third run (letterpress missed twice) |
| RPP-2026-0436 | Prem Patel, Pave Collective | Oct 2–7 | photos of the navy + PREM15 | platform email failed, sent by Gmail too |
| RPP-2026-0310 | Sara Alvarez (FL) | Oct 23–28 | photos + NDA | second wait on us |
| PP-2026-0595 *(added 6 Oct)* | Kenneth Boyle, BlackOak FI, $950, 48pt | Sep 15–18 | holdover offered + NDA | asked 3 Oct for tracking; Vegas Oct 17; missed by the 5 Oct outreach |
| PP-2026-0643 *(added 6 Oct)* | Julia Melchior, JM Medical Billing, $895, 48pt red-core triplex | Oct 14–16 | holdover offered | re-paid 1 Oct after a 16 Sep chargeback; missed by the 5 Oct outreach |

Agent commands: idempotency keys `golden-week-delay-<order>-2026-10-05`. Ten emails went out via the platform. On 0398 and 0436 the thread messages posted but `notify-order-message` returned 500 ("Customer grant email was not sent"), so the same text went from info@ (Gmail 1a10cbe36471816e and 1a10cbe37b91b6ab).

Codes (admin_coupons + Stripe live, acct_1KvbhsCaJKTmQmTU):

| Code | Coupon | Promotion code |
|---|---|---|
| JESSE15 | pMxbFsY1 | promo_1UNE1gCaJKTmQmTUb8rQAJDp |
| NATALIE15 | iIkqxBfr | promo_1UNE1iCaJKTmQmTUkiEJi5dz |
| PREM15 | kzt7YfVU | promo_1UNE1lCaJKTmQmTULVo1slkK |
| DMITRIY15 | EjGj33wS | promo_1UNE1pCaJKTmQmTURcRa2y52 |
| LUKE15 | 7nHKH0kB | promo_1UNE1sCaJKTmQmTUdSMlXnIc |

## Vendors and team
- **Hank** (45948664@qq.com): status email sent 5 Oct, thread `1a10cba9a9d0c71d`, cc Francis. It sets a priority order and asks, per order, for stage, factory ship date and tracking by Thu 8 Oct EOD Shenzhen. It also lists the reprint QC points and asks for photos before shipping. He never answered the Sep 30 status-check email, but he is reading email during the holiday (he replied to three price threads on Oct 5). 6 Oct: HOLD request for PP-2026-0622 sent in the same thread. 6 Oct 07:45 UTC: RPP-0398 moved to the top with 0595 (A printed → express alone Oct 8; B not printed → first on press Oct 8).
- **Handy** (nichole@ + suzanne@handybindery.com): thread `1a10cba9bcf57898`. As of Sep 30, **none of these boxes had arrived**. Instructions: photos on arrival; HOLD the reprints until we OK them (0303 ships right after photos); NDA at our cost for 0545, 0591, 0622, 0416 (both addresses), 0398, RRPP-0469, 0310; 2nd Day Air for 0303; the rest ship normally. Side note from Nichole: international orders with shipping over $40 are on hold (0705, 0683).
- **Francis**: full brief emailed (Gmail 1a10cbef50875878). He places holdover sets at 4over when a customer says yes (Tom or Aurora flattens the art to CMYK, ~$40 cap), and forwards any WhatsApp reply from Hank to info@. 6 Oct: asked to WhatsApp Hank for 0398 printed yes/no (Gmail 1a1101d461e4a055).

## Pending / next steps
1. **Follow-up desk NOT scheduled.** Creating the twice-daily "Golden Week delay desk" scheduled task was refused by the app's permission check. The hourly Orders Autopilot now answers replies on these threads (STALL-1 surfaces them).
2. **Thu Oct 8:** nudge Hank if there's no reply by midday Berlin. If there's still nothing by Fri morning, Austin WhatsApps him. Add 0595 and 0643 to the ask.
3. **Thu Oct 8 evening Berlin: RPP-0398 Natalie gets the printed/not-printed answer + dates** (promised in Gmail 1a1101d48da071f4). Reply in Gmail thread 1a10cbe36471816e.
4. **Fri Oct 9:** send each customer the confirmed window (factory ship date + ~5–7 days to Detroit + 1 day, always a range), including 0595 and 0643. If Hank gives nothing for an order, still post an honest update that day.
5. Check Handy's photos, OK them, and post them to the customers.
6. Holdover "yes" replies go to Francis (0591 and 0600 placed? check tracking).
7. 0622: proof v3 (new cell) by 17:00 UTC 6 Oct → on approval, new plates to Hank before Thu 8 Oct.
8. RPP-0398: set `vendor_assignments.is_priority = true` (id 05292fb0-f102-49af-b3a2-e876e4a21c73) — attempted 6 Oct, Lovable DB returned 502, unconfirmed.

## Log
- 2026-10-05 15:44 UTC: holds placed; 12 customer updates sent; Hank + Handy emails (subagent Vendor Desk); 5 Stripe codes (subagent Coupon Desk); internal notes on every order; holds released; Handy follow-up (0310 NDA, hold reprints for OK); Francis briefed. The scheduled follow-up task was refused by the permission check.
- 2026-10-05 17:20 UTC: Austin (separate chat) asked for a status + update on RPP-0398. Checked DB, threads, Gmail: no new info since 15:44 (no Hank reply, no Handy arrival, no customer reply). No second message sent (one-voice; she was answered 95 min earlier). Next touch stays Fri Oct 9.
- 2026-10-06 ~02:05–03:00 UTC (Orders Autopilot run 71; STALL-1 surfaced the replies, ~10 h unanswered, no thread holds):
  - 0591 Trish: holdover YES confirmed (100 flat, same address, on the house). 0600 Natalie: confirmed it's an extra 100, no charge. Francis asked to place both + post tracking (inbox b6102f2d).
  - 0622 Curtis: hold confirmed, revised proof by 17:00 UTC (Tom by 15:00, agent default). Hank told to HOLD (Gmail 1a10ef8b709d45cd, cc Francis) + vendor portal message.
  - 0642 Luke: discount on this order declined per the ladder; LUKE15 stands.
  - Added 0595 (Kenneth Boyle) and 0643 (Julia Melchior): told Oct 19–23 + confirm by Fri 9 Oct; holdover offered (0595 also NDA).
- 2026-10-06 ~07:45 UTC (Austin chat, RPP-0398): Natalie's 5 Oct 18:39 UTC email ("can we expedite? I had no idea they hadn't even been created") had gone unanswered ~13 h. Austin also replied in live chat at 07:22 UTC ("in production, nearly finished", not verified). Findings: Hank assigned Aug 26, acked Aug 27, no ship date or tracking; Handy not received Sep 30; Hank silent on 0398. Printed status unknown.
  - Hank (Gmail 1a1101d078f6d0af, cc Francis): 0398 to the top; A/B ask; QC photos.
  - Natalie (Gmail 1a1101d48da071f4): honest "can't confirm it's off the press yet"; top of list; express + NDA + photos; ~Oct 14–16 if printed, ~Oct 20–22 if not; answer Thu Oct 8 evening; asked for her client's hard date.
  - Francis (Gmail 1a1101d461e4a055): WhatsApp Hank today, chase Thu, tracking → assignment + Handy; don't message Natalie (one voice; replaces his plan item 5).
  - Extra cost: express freight for 0398 on its own (not yet priced).
