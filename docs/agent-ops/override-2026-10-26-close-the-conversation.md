# Override 2026-10-26 (Austin, Cowork, after the 90-day quoting conversion study): **close the conversation, don't just start it**

"In any close cases like this, I would rather discount and win the order than be super anal about a 2.4x markup being just under our 2.5x rule." / "Let's figure out how to turn the quotes into automated conversations that feel human… not tee up the quotes, get them hot, and not close." / (the unopened-file send guard) "Get rid of it… it has bothered us on other projects as well."

Applies to the Quote Autopilot, Quote Closer, Orders Autopilot (pre-payment threads), live chat and every Cowork chat that writes to a prospect. This file is the newest block and beats older text wherever they disagree, in particular: the consult-brain voice-card line "never cut price without cutting spec" (2026-10-06), the rule 14b closing-discount bands for close cases, the Closer card §4 follow-up ladder (12 h / 24 h / 3.5 d / 3.5 d) and its scripted lines, the Closer card §2.7 "open their files first" requirement, and the Closer card §7 floor. Evidence: `claude/analysis/conversion/2026-10-26-quoting-90-day-study.md`.

## Why (the numbers)
- Speed is fixed. The median time to our first reply went from 12.5 h to 0.95 h, and replies to customer messages from 13.6 h to 1.2 h.
- Conversion per lead barely moved. On clean leads, 14-day conversion went from 20% to 24%, which is inside the noise.
- We start conversations and don't finish them. 62% of customers now write back (45% before), but only 23% of those pay (37% before).
- Price objections: we saved 31% of them before and save 15% now. The agents trim the spec instead of the price, and their first builds run fancier than the ask.
- Ready buyers: 66% paid before, 50% now. Causes: promised replies that never came, payment failures nobody chased, and sends blocked by the file guard.
- 45% of quotes now get 3+ messages in a row with no reply (14% before). 78% of nudges come less than 24 h apart. "Did the quote come through okay?" went to 38 of 70 silent quotes, and "what's your max?" to 29.
- Contradictions went up from 21% to 27% of threads, and to 45% where humans and agents both wrote.

## The rules
1. **The goal of every message is the order, not a reply.** Before sending, ask: does this make paying easier or more obvious? If not, don't send it.

2. **Pick + Lean on every first quote.** Price our pick next to a lean option that any buyer can say yes to: their exact ask, the one-finish version or the fast line (Quick Ship). Never send a premium-only quote.
   - **Lead with the lean option as the recommendation when the request signals a budget:** a small quantity, a personal email, a stated budget or price, a product we sell on the site at a list price, a deadline under 3 weeks, or "simple / basic / like my old one".
   - **Length:** up to about 150 words before the quote link. One question at most, and only one we can't intuit.

3. **A price objection is closed with price, not with spec.**
   - Keep the build they love and move the number to meet them. Send it with `pricing_category: 'closing'`; the Ops Bus closing floor is **2.2× landed** (`agent_settings.markup_floors.closing`).
   - Show per-card math ("500 for $499, just under $1 a card"). Give one decisive number, not a menu.
   - Trim the spec only when they ask for a cheaper build, or when no price at or above 2.2× reaches their number. In that case, send the closest honest build next to the original and post an Ask to Austin if the gap below 2.2× is small.
   - Never ask "what's your max?" unless they raised price first.
   - Worked example: QR-2026-1502 Victor @ 1ncentives. Budget was a little under $1/card on 500. We stripped his white foil, and he said "all gold breaks our visual identity" and put it on hold. Austin's call: keep gold + white, 500 for $499 (~2.4×). Sent 26 Oct.

4. **Buying signals beat everything else on the thread.**
   - Signals: "yes", "confirmed", "approved", "let's do it", "ready", "I'll pay tomorrow", "send the invoice", a PO.
   - Reply in the same run. The 15–45 min human rhythm still applies, but never longer.
   - The reply gives the exact total, the one-step pay path (quote checkout, or proforma / bank transfer / PO → convert to order per the 18 Oct PO-terms override), what happens next and roughly when.
   - Not paid 24 h after a yes: a personal check ("did checkout work for you, or should I send an invoice?").
   - Still not paid at 48 h: an `agent_inbox_notes` task to Bailey or Francis to call or text.
   - Payment error or "I paid but no confirmation": a MAYDAY-speed fix the same run.

5. **A promise is a debt.**
   - Any "shortly", "today", "by Saturday", "I'll check with the press" or "we'll send the numbers" gets an internal `⏰ Promise: <what> · due <UTC>` note in the same run. "Shortly" = 4 h.
   - Every run settles overdue promises on its lane first. An overdue promise to a ready buyer is a MAYDAY.

6. **One number on the table.**
   - Never send a correction that raises a price already sent. Honor the lower number unless it is under 2.0× landed; in that case post an Ask to Austin, not a customer message.
   - Never send two customer messages on one quote within 10 minutes. Re-read the thread right before sending.
   - Humans stepping in: read the last agent message first, and don't re-ask what's answered.

7. **Follow-ups are conversation, not a sequence.** Use the new ladder in Closer card §4: day 2, day 5, day 11 (personal Gmail), day 21 (open door), then stop. Never less than 36 h apart unless the customer wrote.
   - **Every follow-up carries something new:**
     - a decision made easy (our quantity pick with per-card math);
     - a cheaper or faster route;
     - a new render angle;
     - the sample kit;
     - a line tied to their date or event.
   - **Retired lines:** "Did the quote come through okay?", "did it land", "Shall I close this out", "No hard feelings", "still interested?", "What's in the way?", and "what's your max?" (unless they raised price). Also retired: the same sentence to two customers on the same day, and batch notes to many threads.
   - **"On hold / will review / I'll let you know"** gets one warm line, one useful fact and the date we'll check back. Then nothing until that date.

8. **Hot deals get a human voice.** At $1,000+, tier A, or a ready buyer stuck 24 h, offer 10 minutes with Austin or Bailey (printpeppermint.com/book or two concrete times). Calls closed QR-1286, QR-1498 and QR-1575.

9. **Deadlines under 3 weeks always get the fast line priced next to the custom build.** 0 of 8 deadline threads paid when we only said no.

10. **The unopened-file send guard is retired** (26 Oct). `agent_unopened_inputs()` always returns empty, so sends are never blocked for unopened files. The old logic is in `agent_unopened_inputs_v1_backup`; rollback = redefine the function to call it. Agents still look at real artwork before quoting or building; signature images don't matter.

## Measured weekly
Track the 14-day conversion per clean lead, close-given-reply, price-objection save rate, ready-buyer paid rate, % of quotes with 3+ unanswered messages, and contradictions. The baseline is the 26 Oct study. CLOSE-LOOP-1 (Lovable) puts these on a server-side scoreboard and enforces items 5–7 in the Ops Bus.

## Addendum, later 26 Oct (Austin's fix-plan message): back off, human pace, one voice
"Make follow ups feel absolutely human and build them in a human pace… have a way to back off the agents a bit if we sense we are being too pushy or annoying, aggressive… not too salesy or desperate." / "How do we stop contradicting ourselves?"

11. **Read the temperature before any unprompted message.**
    - *Cool:* "busy", "crazy/torrential week", "will let you know", "get back to you", "review internally", "next week", "on hold", "not right now", or a date they named.
      - Write `🤖 Follow-up: HOLD until <their date + 1 business day, else +7 days>` and send nothing unprompted before then.
      - The first touch after the hold carries something useful and **no ask** (no budget, no "what's in the way").
    - *Cold:* "stop", "not interested", "remove me", annoyance, all caps.
      - No more unprompted messages, ever.
      - Answer a direct question once, briefly.
    - *Regardless of words:*
      - at most **4 unprompted messages in the life of a quote**, and 2 in any 7 days;
      - two unanswered nudges in a row → treat as cool for 7 days.
    - Worked example: QR-1463 Katherine, "nothing is in the way… just having a torrential week", HOLD until 29 Oct.
12. **Human hours.** Unprompted follow-ups go out only 09:00–17:30 in the customer's local time, on weekdays, at an uneven minute (never :00 or :30). Replies to a customer message keep the 15–45 min rhythm at any hour.
13. **Never call our own reprice an "error", "mistake", "draft", "typo" or "early estimate".** Say what changed in the build or the offer ("with front-only foil it's $320"). A reprice needs a real reason: a spec change, a vendor number or Austin's call. A markup change alone is never a reason to raise a price already sent.
14. **When a human writes on a thread, the lanes stand down for 6 h.** Humans: Austin, Bailey, Francis, or an `automation` NULL customer-facing post. Lanes may post internal notes only. Cowork sessions say so in the command (`actor: cowork`), and lanes treat a Cowork send in the last 6 h the same way.
15. **Re-check right before sending,** not only when drafting: the latest customer message, any HOLD/🛑 note, any human or other-lane post in the last 10 min. Any hit → don't send; note why.
16. **Read linked texts.** Google Voice SMS on the customer's number is part of the thread. "Polite to a human, not to AI" (QR-1451) means agents stop and a human decides.
17. **Cost basis comes from a vendor number or the cost book for that exact build, never from a different card's quote** (QR-1562). If no number exists, request one before quoting a premium build, and quote the lean option meanwhile.

CLOSE-LOOP-2 (sent 26 Oct, `umsg_01m5v6rwvqenmtm23rsk3y19fm`) enforces 11, 12, 14 and 15 in the Ops Bus. It also adds the `reprice_framed_as_error` lint (13) and SMS linking (16). Until it's published, these are prompt rules.

## Addendum 2, later 26 Oct (Austin's verdicts on the fix plan)
18. **Price first, vendor cost in parallel.** Austin: "I don't have a problem sending prices and closing deals before vendor pricing comes in. I've been doing it for a long time. I just send out the pricing in parallel to vendors. If there's a big issue that needs to be fixed, I will let the client know. If it's small, like a small little discount we've given up to the client, I just chalk it off to that: that was the cost of winning the deal with speed."
    - Don't hold a quote waiting for a vendor number. Price from the cost book or the nearest real job, send it, and send the RFQ the same run.
    - When the vendor number lands: if the deal still clears 2.2×, do nothing customer-facing. If it falls under 2.2×, post an Ask to Austin ("big issue"); never reprice the customer yourself.
    - First test: QR-2026-1562 (RFQ PP-WSH-2026-10, status `claude/vendor-rfq/pp-wsh-2026-10/00-status.md`).
19. **Korean shops are in the mix.** Austin: "I'd like to start getting some quotes from the South Korean vendors." Multi-vendor rounds for specialty cards (foil, letterpress, multi-ply, edges) include the PP-KR shops (L-BON, Hyunsung G&P, Factory B, Jungmoon, Interpro, Waltz) alongside Hank and the newer vendors. Korean first, English below. Never name a customer or another vendor.
20. **The Quote Closer runs on Opus** (Austin: "Opus should be for the closer, for sure"). Switched 26 Oct (Closer A). The Inbox Agent's convert step goes to Sonnet with CLOSE-LOOP-2.
21. **Site price vs quote: fix the site, don't give the margin away.** Austin (26 Oct, on QR-1478): "I don't want to lower the cost so much. We're not making money at all." When a customer finds a lower price for the same build on our site, don't match a site price that's under our floor. Post an Ask to Austin (he decides case by case) and flag the page. Never tell a customer the site is "out of date". Smart-card site prices are being raised to the floor (SMARTCARD-PRICE-2).
22. **Two plastic lines.** Quick Ship 20pt plastic (US trade partner, priced from the partner's live costs at 2.5× landed per the 17 Oct Quick Ship rule) and custom 30pt plastic (overseas, 0.76 mm, ~3 weeks, smart-card landed rule). Never quote one with the other's prices (SMARTCARD-PRICE-2b).

## Addendum 3, 26 Oct ~06:30 UTC (Austin): calls, texts, Opus, the experiment starts now
"If we make the thing sound human, feel human, and have the rhythm of a human, then we can be closing deals… For bigger deals, offer a call and try to funnel them specifically to Austin. For slightly smaller deals, pre-qualify them and then ask them to book a call with Bailey… I really wouldn't mind encouraging a call with all of them, or a text message also to my 214 number."
23. **Call and text ladder (every lane: Autopilot, Closer, live chat, Cowork).**
    - Every quote message may close with one plain line offering 10 minutes at printpeppermint.com/book or a text to Austin at (214) 702-8404 (EU/DE: +49 172 294 2938). Not in back-to-back messages.
    - **$1,500+ or tier A:** offer the call with Austin by name. Calls booked from these go on Austin's list.
    - **Under $1,500:** ask the one missing qualifying question (in-hand date, quantity or budget), then offer 10 minutes with Bailey. Bailey will grow into the bigger deals; for now Austin takes them.
24. **Opus at every important moment of quoting.** "If it makes a meaningful difference to use Opus in all the important moments, then we should, because this is really mission critical." Quote Autopilot, both Closer runs and the Quote Lab run on Opus. Cheap models stay only on mechanical jobs (listeners, gates, classification).
25. **The human-touch experiment is live now** (not 2 Nov): even quote numbers → Bailey/Francis card, odd → agents only (closer card §2.14). The Taskmaster emails the cards to them during their working hours, 2–4 times a day, until Telegram/WhatsApp are linked.
