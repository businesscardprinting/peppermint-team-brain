# Deadline promises and event-deadline orders: status, shipping upgrades, ship-to-venue

Owner: Austin. Written 2026-10-05 (Cowork) from Austin's voice brief on Victor @ The Pines Boxing Co. (PP-2026-0679, last-minute expo, ~8 items across 4over and Hank). **Rule 0 added 2026-10-13** (PP-2026-0804, Meredith Lincoln). Applies to every agent and teammate on any quote or order with an event, need-by or in-hand date. Sits under `claude/agent-ops/standing-overrides.md` and beside the "no in-hand date guarantees" rule (message board, 2026-10-01). DB: curation_knowledge `austin-2026-10-13/pp-2026-0804-deadline-promise`.

## Rule 0 · No date promise the math hasn't cleared (Austin, 13 Oct 2026)

> "We do need to be careful not to promise something we can't deliver and set an expectation that is going to be broken. I would prefer us to be more conservative and realistic." / "Loop in a human, either Francis or Bailey or me, to confirm that that's possible before making a promise to a client."

**What happened:** PP-2026-0804, 500 × 2" rounds at 4over, $89, need-by Oct 20. Orders Autopilot told Meredith "approve by Monday and it should make that date", then "on track for your Oct 20 date". 4over completion Oct 16 + 4 days UPS Ground from Glendale = about Oct 22. Francis had to send a shipping-upgrade amendment after the fact.

**Do the math first.** Earliest arrival = submission day (today if before the vendor's cutoff, e.g. 4over 1 PM PT; else next business day; for an unapproved proof assume approval no earlier than tomorrow) + vendor production business days (4over 2–4, plan on 4; Hank ~21 days + the hub; CLF 21+ + the hub) + transit (UPS Ground US ~4 business days from vendor or hub; 2nd Day Air 2; Next Day Air 1). Skip weekends and US holidays.

**Then say one of four things:**
1. **Comfortable** (ground lands ≥ 2 business days before the date): "that should work", as an estimate. Never "on track" or "guaranteed".
2. **Needs air** (ground misses, air makes it): say so **before approval or payment**, with the price: "On ground it lands around Oct 22; with 2-day air (+$X) it lands Oct 20." Who pays is settled before the job is keyed.
3. **Tight or unsure** (0–1 business day buffer, unknown vendor time, holiday nearby): "That's a little tight. Let me double-check with production and come back to you." Then get a human to confirm: **Francis** for 4over/US jobs, **Bailey** otherwise, **Austin** for big or event orders. No commitment until they answer.
4. **Not feasible:** say so warmly ("not sure we'll make that, but we'd still love to do it for you") and offer what we can actually do:
   - 2nd Day / Next Day Air (customer pays unless the miss is our fault; Next Day Air upgrade $75 per Oct 2026);
   - the priority queue, described honestly (we can't control the press, so never sell it as a guarantee);
   - expedited production **only on simple 4over products**; never express production on custom specialty orders;
   - a **parallel holdover order**: a simple full-colour process card we're sure can land in time, alongside the main order. Sometimes free when it helps the customer commit; free is Austin's or Bailey's call.

**If an agent already promised the date, the upgrade is on us** (rule 4 below). Server-side date math and a send guard are being built as DEADLINE-GUARD-1, so the arrival check comes from code, not from an agent's guess.

## Austin's words (5–6 Oct, condensed)
"We were confident to move forward, but we can't enhance or guarantee dates. There are too many moving parts." / "Ask him: do we have your approval to upgrade shipping service if it'll make the difference? We can invoice you later just to keep things moving... Don't invoice him for express shipping if it's not going to make the difference." / "If we need to ship to the hotel or the conference center, that's also fine. Ask what's the absolute last-hand moment... Thursday at 8 am or Thursday at 6 pm?" / "Keep Francis, Handy Bindery and the client in the loop."

2026-10-06 (after an agent texted Victor that the sign was "going to a print shop… today" before the shop had files, a price or payment): "We need to clarify that that last message wasn't confirmed yet… We need to have all the facts before we tell him what's going on or make a plan with him."

## Rules
1. **One consolidated status, not drip updates.** When an event customer asks "what will make it?", map every line item (vendor, ship date, tracking, delivered?) and send one email with: what's already with them, what's in transit, what won't make it, and the plan for each. Then a short text pointing to it ("sent you an email with the status on everything, we're doing our best to get it all to you on time"). No vendor names, per the firewall.
2. **Pin the real deadline.** Ask for the day **and time** of the absolute last moment they need it in hand (setup morning vs evening), and check the weekday against the date they gave.
3. **Ship to where they'll be.** Offer the venue, conference centre or hotel as the ship-to when it helps; get the address, the name on the label and when they'll be there to receive.
4. **Shipping upgrades:** ask once for approval to upgrade and invoice afterwards (amendment) so nothing waits on a payment. **Only upgrade, and only bill, when the faster service actually changes the outcome.** Never bill express on an item whose production date already misses the event. If the miss is our fault, the upgrade is on us.
5. **Our mistake on an event item → fix it on us, and look for a local rescue.** If the replacement can't be made and shipped in time by the normal vendor, offer a same/next-day local print near the customer or the venue (e.g. FedEx Office or the nearest print shop) at our cost, then reorder the proper item for afterwards.
6. **Loop the people who have to react fast:** Francis (thread owner) gets the full picture; Handy (Nichole + Suzanne) gets a heads-up on any box that will need a same-day or upgraded ship; vendors get added to existing status threads rather than new ones.
7. **Never promise an in-hand date.** Give the plan and the honest odds.
8. **Confirm before you tell (2026-10-06).** Never tell the customer a rescue is happening ("going to a print shop today", "ready Thursday", "on us at <place>") until the shop has the files, has confirmed it can do it by the time, has given a price, and it's paid or payment is approved. Before that, the honest line is "we're lining up a local print, details once it's confirmed". If a promise already went out early, the next message says plainly it isn't confirmed yet. Lay out the options (we order and pay / send them the file and reimburse / backup shop) for Austin with a pick before agreeing a plan with the customer.
9. **Agents can attach files to a shop email.** Drive *sharing* to an outside address is blocked, but Composio `GOOGLEDRIVE_DOWNLOAD_FILE` → s3key → `GMAIL_REPLY_TO_THREAD` `attachment` works (PP-2026-0679, UPS Store Southern Pines, 2026-10-06 17:31 UTC). Don't wait on a human to send files.

## Intake (being built: DEADLINE-GUARD-1)
Capture event day, latest in-hand time and venue city at intake for any order with a date; compute arrival per shipping speed server-side; flag line items whose lead time misses before payment. Prompt: `claude/command-center/inbox/2026-10-13-deadline-promise-guard.md`.
