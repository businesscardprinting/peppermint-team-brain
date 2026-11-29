# Ship window, release step and Order Concierge graduation (2026-10-02)

## Update 15–16 Oct 2026 · Self-serve shipping upgrades, holdover cards, make-good ladder
- **Austin, 15 Oct voice note:** customers should upgrade to 2nd Day / Next Day Air themselves wherever they pay (cart, quote pay page, live order in the portal), priced from size/weight/quantity and erring high; offer $20-per-name holdover cards up front "like airline insurance" (business cards only); encode the angry-customer ladder (comp shipping, comp holdover, 15–20% next-order code, 5–10% back) in Lovable code, no new scheduled tasks.
- **Sent Fri 16 Oct 06:08–06:09 UTC (BUILD, no publish), queued behind REV-FIX-2 / REV-B1 / CS-NUMERAI-1:** SHIP-UP-1 `umsg_01m51n5kjpezcrb30nda4mzpg5`, HOLDOVER-1 `umsg_01m51n6g8ee6rajwmzzgqd2afy`, MAKEGOOD-1 `umsg_01m51n6ybdfyg8fcp5091vhb59`. Prompts: Drive `1swJvYgOkb4Sg1FFgxr09pkhkTq762keY`. This supersedes Prompt B below (never sent; SHIP-75 flat rates stay in force until SHIP-UP-1 is published).
- **Rates built (Needs-you `a7568d28` unanswered → proposed numbers):** US lower 48, upgrade over included Ground, 2nd Day / Next Day: ≤0.5 lb $19/$39 · ≤2 lb $29/$55 · ≤5 lb $39/$75 · ≤10 lb $55/$105 · ≤20 lb $85/$160 · heavier, AK/HI, intl: Ask. Holdover $20/name. All owner-editable after publish.
- **Next step:** read the three build reports; Austin publishes; then fold the rules into standing-overrides (inbox `2026-10-16-ship-up-holdover-makegood-sent.md`) and tell Orders/Quote Autopilot to use `shipping.offer_upgrade`, `holdover.offer` and `makegood.offer` instead of staff amendments.

## Update 13–15 Oct 2026 · Deadline promises (PP-2026-0804)
- **Shipped:** Austin's rule "no date promise the math hasn't cleared" is in `claude/policies/event-deadline-orders.md` (Rule 0), curation_knowledge (`austin-2026-10-13/pp-2026-0804-deadline-promise`) and agent_inbox_notes to orders-autopilot, quote-autopilot, all and taskmaster. Trigger: Orders Autopilot told Meredith Lincoln "on track for your Oct 20 date"; 4over + Ground actually lands ~Oct 22. Francis holds the shipping-upgrade conversation.
- **Sent Thu 15 Oct 06:01 UTC:** DEADLINE-GUARD-1 (`umsg_01m4z2dcecex08dt5c2pdrs3t4`, BUILD, no publish), queued behind the AGENT-WAKE-2 amendment. Business-day calendar, `deadline_check()`, need-by capture, agent promise guard, Francis/Bailey date-check card, banner + payer choice on the release dialog. Held once on 14 Oct (thread too busy for the quiet window). Prompt: `claude/command-center/inbox/2026-10-13-deadline-promise-guard.md`. It reuses `in_hand_date`, `ship_window_*`, `sn_transit_days`; Prompts A/B below still stand.
- **Next step:** read the build result; Austin publishes; then Orders/Quote Autopilot read `deadline_check` before any date line. Austin's call on 0804: comp the air upgrade or let Francis's amendment stand (default: amendment stands).

---

Owner: Austin. Status: **two Lovable prompts written, NOT sent.** The Lovable queue has about 6 jobs and a publish backlog. Prompt A touches `OrderDetail.tsx`, which three queued admin jobs also touch.

- Prompt A: `claude/command-center/ship-window/lovable-prompt-A-ship-window.md`
- Prompt B: `claude/command-center/ship-window/lovable-prompt-B-shipping-speed.md`, sent after A lands. *(16 Oct: superseded by SHIP-UP-1, see top.)*

## What the logs say (last 100 days, admin DB)

**The release ritual is one person and one minute.**
- Francis sent 313 of the 317 "Estimated Production Completion" messages.
- The message goes out about 30 seconds after he assigns the vendor. Vendor assignment, the ETA and the saved reply are one action done three times.
- The "Submitted to Production" saved reply has been used 462 times. The date in it is typed by hand.

**Where the customer waits.**
- Proof approved → print files: median 16 h.
- Proof approved → vendor plus ship-date message: median 18 h, 90th percentile 95 h (about 4 days).
- In that gap the customer has paid and approved and hears nothing.

**What the window means in practice.**

| Route | Window start after the message | Actual shipping vs window start | Late by more than 3 days |
|---|---|---|---|
| Hank (159 messages) | 21 days | median 0.5 days early | 32 of 108 shipped, and 15 unshipped past their window |
| US, keyed into 4over (128) | 6 days | 2 days early | 2 |
| CLF (21) | 21 days | 2 days late | 4, and 4 unshipped past their window |

**The date has no home.**
- `estimated_ship_date` is one day, and only 135 of 375 orders have it.
- It is written at proof approval from a business-day formula the team never promised.
- `get_order_parts` regex-parses the chat message to recover the window.
- The customer page shows a third, computed "approximately" date.

**Customers chase.** After already getting a window, 36 orders sent 63 "status / tracking / when / any update" messages.

**US work is invisible.** 122 approved US orders (keyed into 4over by hand) have no vendor row in the admin, so nothing records who is making them.

**Shipping upgrades are ad hoc.**
- 24 paid shipping amendments in six months, median $28.
- The staff drawer offers "Express +$25" and "Rush +$50".
- `materialize_amendment_items` drops the upgrade, so `orders.shipping_method` is empty on all 496 recent orders.

**Two bugs found.**
- Staff-approved proofs never send the production email: a camelCase parameter makes the call return 400.
- The vendor portal's "Accept" writes to `orders`, which RLS silently blocks. Real acknowledgements land in `vendor_assignments` (145 of 175 acked).

**Handy Bindery (Nichole, Oct 2).**
- They ship from ShipStation and print labels on a Zebra printer.
- She doesn't want an API link.
- "Sometimes tracking numbers disappear" in our fulfillment portal. That needs investigating.

## The design in one paragraph

The order gets a real **ship window** (start and end) and a **Release to production** dialog. The dialog combines the vendor, a window suggested from the vendor's lead time minus holidays, and the customer message into one confirm, so the three-step ritual becomes one keystroke and could later run without Francis.

The customer page always shows one honest range: "Estimated to ship Oct 14–16 · leaves our studio in Detroit". It sits on a progress list that keeps moving without staff effort: approved → files prepared → scheduled → press confirmed (vendor ack) → ships → delivered.

Between approval and release the page says "We're scheduling your order with the press", so the silent 18-hour gap becomes a visible step. Every change needs a reason and is shown to the customer with history. A passed window never shows a stale date.

Prompt B adds UPS 2nd Day / Next Day Air as a self-serve paid upgrade on the order page ("production time stays the same"). It also fixes the staff amendment and removes the word "Rush".

## Order Concierge: what shadow mode means

**Shadow mode** means the Concierge runs on its schedule, reads every open order, and judges it against the eight checks. The only things it writes are alert rows and our tracker doc.

It never messages a customer or vendor, never posts in a thread, and never changes a status or a date. People act on what it flags.

The point is to measure whether its judgement is right before anyone relies on it:
- **Precision:** of the red flags, how many were real?
- **Recall:** did it miss something a customer complained about?

## Graduation ladder

Each level is a switch Austin flips. Each one is earned by the gates beneath it.

| Level | It may | Gate to enter |
|---|---|---|
| 0 Shadow (now) | Raise alerts and update the tracker | — |
| 1 Internal | Post internal notes that @mention the owner. Resolve its own alerts. | 10 clean runs (5 done). Red precision ≥ 70% at the Oct 9 review. Fix `trg_order_message_timestamps` so internal notes don't count as a staff reply. |
| 2 Drafts | Draft customer replies (status answers, window updates, "we're on it") into the Ops Bus (`agent_commands`, `dry_run`) for one-click approval. | Ship window (Prompt A) live, so status answers come from a field, not chat text. Two weeks at level 1. ≥ 90% of drafts approved unedited. |
| 3 Auto, low risk | Send without approval: <br>- the "scheduled" message at release<br>- holding replies to "any update?" when the window is still in the future<br>- vendor ack reminders<br>- the "on schedule" check-in after the vendor confirms | Level-2 approval rate ≥ 95% for that message type. Zero wrong-date incidents. Kill switch tested. |
| 4 Auto windows | Propose window changes from vendor emails. A human still confirms any move later. | Vendor replies parsed reliably for a month. |

Refunds, cancellations, disputes and anything about money stay with Austin at every level.

## What Austin checks each week (about 10 minutes, Fridays)

1. **Red flags:** open the alerts and mark each red one Resolve (it was useful) or Dismiss (noise). That is the precision number.
2. **Misses:** skim the week's customer complaints and chasers. Did the Concierge flag each one before the customer had to ask? Every miss is a recall gap.
3. **No customer-facing writes:** this query must return zero.

   ```sql
   select count(*) from order_messages
   where created_at > now() - interval '7 days'
     and not is_internal
     and message ilike '%Concierge%';
   ```

4. **Noise budget:** open alerts should trend down. Today there are 91 (45 red, 46 amber). That is too many to act on. Most come from the legacy book: 15 late, 13 ack gate. Once the legacy tracker empties, the steady state should be under 15.
5. **One spot check:** pick one order and read its thread. Would you have flagged what the Concierge flagged?

## Decisions for Austin

1. **Send Prompt A now, or after the queued admin jobs land?** Recommended: after the handoff part 2 and internal-notes jobs, because they touch the same page.
2. ~~**Upgrade prices for Prompt B**~~ → answered by SHIP-UP-1's weight bands (16 Oct; Needs-you `a7568d28` still open for Austin to adjust).
3. **Ship-from wording:** "Leaves our studio in Detroit, MI" for everything, including CLF metal, which ships direct by DHL? Or a per-vendor label (the prompt supports per-vendor)?
