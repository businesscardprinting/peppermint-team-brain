# Closing playbook: open quotes are warm leads, attack them (Austin, 2026-10-13; lanes + floor updated 2026-10-14)

Owner: Austin. Set 2026-10-13 ~11:00 UTC (Cowork, Google Ads check chat), after the check found ~$65k of quoted, unpaid quotes from the last 14 days, half untouched for 72 h, while Quote Autopilot runs were failing on the usage limit. **Canonical for follow-up strategy and closing moves.** Wording and cadence still come from `claude/quote-autopilot/followup-ladder-v3.md`; where the two disagree, this file wins. Free kits: `claude/policies/comped-sample-kits.md` §0. Lane split and price floor: `claude/agent-ops/override-2026-10-14-followups-sonnet-and-floor.md`.

> "These people spent the time. They came to our website, found us, searched us, were recommended, filled out the quote request, and gave us their artwork. We can't let these leads go cold. They're super warm, super hot, and the longer we wait, the less likely we are to close them."

> "I am really okay with giving up a little bit of margin in order to close the deal, get the order, and get the person to become a paying customer. Once we get that product in their hand, we may have a customer for life. We have to look at their value not just on that one order, but over the lifetime of their relationship with Peppermint."

## 1. Who does it, on which model (updated 2026-10-14)
- Austin, 14 Oct: **"The first one can be Opus, the rest can be Sonnet."**
- **Quote Autopilot** (Opus, hourly :24, `trig_01DVsFHELVtc8dbeVP5i6d2f`): new requests, intake, the first quote, and replies that arrive before `quoted_at` is set. Also any requote, new render, new spec or vendor price the Closer hands it.
- **Quote Closer** (Sonnet, hourly :09, `trig_01BG74MJbN16jCC3MAoqT2FH`): everything after the first quote. Follow-ups #1–#4 (incl. #3 by personal Gmail, §5), every customer reply, objections, step-downs, free kits, call/text requests, lost/close acks. Hands requotes, renders, spec changes and big negotiations (> $1,000 or tier A) back to the Autopilot with a `🤝 Handoff → quote-autopilot` note + agent_inbox_notes row; the Autopilot hands back with `🤝 Handoff → quote-closer`.
- Austin's standing permission: use Sonnet or cheaper models for any lane that doesn't need top intelligence, above all when usage is tight.

## 2. Find out why they haven't moved
Every follow-up asks something that surfaces the blocker. Pick the one or two most likely from the thread, never all:
- Is the price too high? → ask the max budget.
- Is the spec too complicated, or do they not understand it? → a three-line plain recap and the offer of a call.
- Haven't they sent artwork, or did we ask questions they never answered? → ask for the one missing thing, plainly.
- Do they want to see and feel it? → the free sample pack (§4).
- Would talking help? → book a call, or "drop me your number and I'll text or call you", or text Austin at (214) 702-8404.

## 3. Close the gap (price floor: Austin, 2026-10-14)
**Floor:** Austin: "stay at least above times 2 of our estimated cost, or times 2.5." Target ≥ **2.5×** estimated landed cost; to close an engaged customer you may step down to **2.0×**; below 2.0× is an Ask. **There is no $300 gross-profit floor** (Austin: "I never said we have a $300 profit floor"); `min_gross_profit_cents` = 0, and the "$300" line in followup-ladder-v3 §5.4 is void. `markup_floors.packaging_volume` 1.4× is an open question to Austin (override §3).
1. **Keep the spec, step the price down** until it meets their number. Often the right move. One step at a time, tied to a yes ("I can do $X if we lock it in this week").
2. **Or trim the spec** to fit: fewer foil colours, a thinner paper (48pt → 32pt), drop the emboss, edges off, smaller quantity. Keep the star of the show. Offer it as a "Built for your $X" option next to the original (alternatives mode, followup-ladder §5). A trimmed build needing a new render or price goes to the Autopilot (§1).
3. Value the customer over a lifetime, not one order: a little less margin to win a first order is fine. Max discount is Austin's usual 25% ceiling and never below 2.0× estimated landed cost; a deal that only closes below that is an Ask (Needs you, your pick + default). No landed cost on file → max 15% and hand to the Autopilot.
4. Never stack discounts. Never invent urgency.
5. **When Austin approves a price at the customer's number below the floor, protect what's left (Austin, 2026-10-13, on Elizabeth @ Emerson Ward / Brydon note cards, QR-2026-1309):** "Since that is really tight on the margins, just make sure you add shipping, $15 or so… if we're redrawing stuff or [the files] are messed up… add a little design fee. But probably it's fine. We want to close the deal."
   - Add **ground shipping as its own line (~$15 for a small parcel)** to the price before they pay, and say it in one plain line ("$375 for the cards, plus $15 ground shipping to DC"). Bake it into the tier totals (the quote `shipping_cost` column isn't reliably charged at checkout; leave it empty so nothing double-charges).
   - **Design fee only when we do real file work** (redraw, rebuild, fix broken files), per the Prepress Desk fee ladder. Proofing is never charged. Clean, print-ready vector files = no fee.
   - Tell the customer before checkout, never as a surprise at the payment page.
   - Worked example: QR-2026-1309, embossed 7x5 note cards, 150 for $375 + $15 shipping = $390 (tiers 150 $390 / 250 $640 / 500 $1,210), her file print-ready vector so no design fee, msgs 565665dd + cacb1739.
6. **When the budget can't buy the build, say so straight away. Never hint at a deal you can't make (Austin, 2026-10-13, on Lola @ Studio Twenty Three, QR-2026-1401 / PP-2026-0813):** "She's not getting an embossed, debossed, or super custom thing for $185… What she's after is a $350, $400, or $500 card. It's not a $185 card. If we miscommunicated something, we need to apologize… If she wants to cancel the order, that's fine, or she's welcome to book a call with me or Bailey."
   - A paid cart order buys the product they checked out, not the brief they typed into the order note. When the brief is a bigger build, tell them once, plainly, with the real price range for what they want.
   - **Never write "let me see what I can do" or "I'll come back to you" on a gap below the floor.** That reads as a yes and sets a hope we then have to take back. If it's below the floor, answer with what fits and send the Ask silently; tell the customer only what is already true.
   - **Don't take blame for a customer's checkout choice** ("that's on us to catch") unless something of ours really misled them. Own only what we actually did (mixed messages, a wrong claim), apologise once, and move to the options.
   - **The four doors when a paid order can't buy the brief:** (1) what their money does buy, as our pick (Lola: 250 double-thick cotton printed in her Pantone browns, no emboss); (2) the real build at its real price, paid amount counted; (3) cancel with a full refund (nothing produced yet: allowed, Austin 13 Oct); (4) a call with Austin or Bailey.
   - Embossed/debossed custom business cards are a **$350–500 card** at 100–250. Don't offer a single-sheet emboss to someone who said the back must stay flat.
   - Worked example: QR-2026-1401, msg 98376b1b (13 Oct ~15:45 UTC); diagnosis in `claude/command-center/inbox/2026-10-13-quote-run-1524-side-ideas.md` §5.

## 4. Free sample pack
Offer it freely on open quotes (comped-sample-kits §0). On a yes with an address: `order.comp_sample_kit` the same run, log it, and tell them it's on the way. Then follow up when tracking shows delivered: "What did you think?"

## 5. Spam bypass: a fresh personal email from info@
Austin worries quote emails land in spam. When a quote has had no reply, send a **fresh plain-text email from info@printpeppermint.com Gmail** (Composio `GMAIL_SEND_EMAIL`, account `gmail_havel-katik`), a new thread, not a reply under the old one: "Hey, I sent you this quote, just wanted to make sure you got it. Can you hit me back? What can I do to help get this going?" Subject names their project and carries the QR number so replies thread onto the quote. Sign-off and fine print per followup-ladder §3b. This is touch #3 of the ladder; it may also be used once on any older open quote that never got a Gmail touch.

## 6. Speed
Replies to these emails are answered within the hour (the Closer runs hourly at :09). A customer who answers is the hottest lead we have: same run, short, in Austin's voice, with the next step.

## 7. First use
13 Oct 2026, ~11:00–11:30 UTC: one fresh Gmail email from info@ to each of 79 stale open quotes (quoted in the last 30 days, untouched 48 h+, no paid order, not held, not suppressed). Four rotating texts offering the free sample pack (except to people who already bought the $8 kit), a call or a text to (214) 702-8404, and asking for their max budget. Log and per-quote notes: `claude/estimating-dept/blast-2026-10-13.md`.
