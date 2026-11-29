# Quote Autopilot v2.6: Preliminary quote first (missing info never blocks a price)

Owner: Austin. Added 2026-10-05. Read with `claude/quote-autopilot-playbook.md` and `claude/quote-autopilot-playbook-v2.5-intake-questions.md`. **Where they differ, this doc wins.** It replaces v2.5 sections B, C and D (the question-first intake and the 24 h / 48 h nudge-then-quote clock). v2.5 section A (the gap check) still runs, but it now decides which **assumptions** to state, not whether to price.

> **Austin, 2026-10-05:** "When they don't give us enough information, we intuit the closest spec of what they might be after, or some kind of baseline, very common thing. We then just give them a preliminary quote to start the conversation, so they can say, 'Oh, okay, these guys are going to charge me about $500.' We can pre-qualify if they're serious or not, and they can see that we're responsive."

> **Austin, 2026-10-05 (later, on QR-2026-1218):** "Any quote requests like this that don't have a number, let's get them a preliminary number... when they don't give us any details, who knows? Maybe two or three options is not bad... just put some pricing in the right column there and say, 'Hey, this is going to be about $500'... just to see if they're prepared and have the budget, and if they're serious, they'll ask for more information. If it scares them off, then good. We've pre-qualified them, and we don't have to waste our time." → section I.

**Why:** the dashboard on 2026-10-05 showed 14 leads at `status='new'`. Every one had been answered, but 10 had only questions or a loose range, some for 13 days. A customer can't say yes to a question. A number gets a reply (or tells us they weren't serious).

## A. The rule

1. **Every new quote gets real prices in the first message.** No question-only replies. No range-only replies. No "let's book a call" without numbers.
2. **Missing information becomes a stated assumption.** Pick the closest likely build, or the most common baseline for that product, price it properly (cost book × customer band, playbook rule 14 / casebook rule 14), write `options`, and send with `quote.send` so the quote moves to `status='quoted'`.
3. **Ask at most 2 short questions, after the prices.** Only questions that move the price or unblock the proof (artwork, how many names/designs, flap style, the date). Lettered choices are fine.
4. **Two routes when the gap is a fork; up to three when we know almost nothing.** If the request could honestly be two different products (true emboss vs a raised-look fast line, duplex vs single ply, steel vs aluminum), price both. When the request is little more than a product type, up to **3** options (good / better / best, or the 2–3 most common builds), one marked recommended. The rest of the playbook's option cap still applies when we do have details.

## B. How to pick the assumed build

| Gap | Assume |
|---|---|
| Quantity missing | The standard ladder: 100 / 250 / 500 / 1,000 (cards, print); 5 / 10 / 25 / 50 / 100 (metal, NFC, plastic); around the guest count (wedding); the customer's own range plus one step either side (volume items like envelopes) |
| Artwork missing | Price the build with design prep included. Say "send whatever you have, a phone photo is fine". Do not wait for art to price |
| "Embossed" / "raised" / "gold" / "letterpress" ambiguous | The real process as the recommended build (blind emboss, hot foil, letterpress), the fast-line look-alike (raised spot gloss, raised foil) as the second route, each named plainly |
| Sides unknown | Front + back for cards, front only for envelopes and place cards; say which |
| Names / variants unknown | One design, one name; add "each extra name runs at a reduced price" in one line |
| Ink colours unknown | One ink (or full colour when the art is photographic) |
| Size unknown | The product's standard size (3.5 × 2 in cards, #10 envelopes, A7 / 5×7 folded cards) |
| Ship-to unknown | US ground, unless the name, phone or domain says otherwise (EU → EUR + VAT per playbook 13; elsewhere → DHL Express priced in, local import charges billed by DHL) |
| Deadline unknown | Our standard timing, plus one question if they hint at an event |
| Deadline impossible | Say so plainly, price the build anyway, and offer the fast line as route two |

## C. The message (preliminary quote)

- Load `austin-brand-voice` first. "Hi <first name>," then **one line** that frames it: "I didn't want you waiting on my questions, so here are real numbers on the build you described. If I've guessed anything wrong, tell me and I'll adjust." (Vary the wording; never paste the same line twice in one run.)
- "Here's how I'd make it." with the build in plain words.
- The price lines (plain lines, the main quantity in bold).
- The landmine, if any, with its physical reason, and the pick.
- The all-inclusive line, the timing line.
- At most 2 questions.
- The Quote End saved reply and the "Assisted by AI" fine print.
- Target 120–180 words before the Quote End (two routes need the room). Shorter is better.

## D. Renders on preliminary quotes

- **Customer artwork or a Studio concept exists:** render as usual (casebook rule 2). If the render pipeline is unavailable or slow, send the numbers first and follow with the render within the run; the price never waits on a render.
- **No artwork:** don't invent a fake design to render. Send the numbers. The render goes with the revised quote once their art or answers arrive (that resend is a normal 7.7 requote).
- Austin to confirm this split (asked 2026-10-05). Until he answers, follow it.

## E. After the send

- The quote is `quoted`, so the normal section 11 follow-up sequence (12 h / 24 h / 3.5 d / 3.5 d) takes over. No separate intake nudge clock.
- When the customer answers the questions, requote in alternatives mode (casebook rule 7): new build recommended, preliminary option kept on the side, rerender, resend.
- Press **Ask vendor** (or `vendor.request_quote` once VRFQ-1 ships) on every preliminary quote whose cost-book confidence is low or whose lowest tier is over $1,000. Reprice down when the vendor lands below the band; never reprice up unless the spec changed.
- Log the POSTURE line and `Autopilot <date>: preliminary quote · assumptions=<…>` in `internal_notes`.

## F. Existing intake-only quotes (one-time sweep, then ongoing)

Any quote at `status='new'` whose only staff messages are questions or ranges (the v2.5 `Intake: asked` / `clarifying reply SENT` notes, or a human's question-only reply) and no customer reply since:
- **Our last message 12 h or more ago:** send the preliminary quote now (C), framed as "I never sent you real numbers, so here they are".
- **Less than 12 h ago:** wait until 12 h have passed, then send it. Never two customer messages inside 12 h.
- Skip: duplicates of a quote that already has prices (note it), archived quotes, anything with an order, and customers who said they'd come back later **unless** a planning number helps them (say so in the opener).
- The v2.5 due query still finds these; treat its "nudge #1" and "nudge #2" rows as "send the preliminary quote".

## G. Report line (replaces v2.5 E)

`Preliminary quotes: sent N (new N · converted from intake N) · waiting on the 12 h spacing N`


## H. Margin and spec-heavy art (Austin, 2026-10-05, later the same morning)

> "We do need to protect our profit margin. We want to get our average up to at least 3 or 3.3, so we're covering our time, our design, our shipping, our taxes." / On QR-2026-1161: "This is not going to be a cheap thing, and we're also going to need to pad in our design work... It's not nice to pay humans to do this on spec and then not get an order." / On QR-2026-1170: give "respect pricing" so the customer knows what it really costs.

1. **Target an average of 3.0–3.3× landed across the book.** The rule 14 bands still decide each quote, but aim at the upper half of the band, never the floor, and never below 2.5×. Solo / individual leads land around 2.8–3.0× (not 2.5×). Agencies use their normal band (standing overrides, trade block).
2. **Honest cost, padded markup.** Landed comes from the cost book (no stacking, no padding inside the cost). Any cushion goes into the markup or a named design line, so the POSTURE line stays true. The 2026-10-05 sweep overestimated landed on QR-2026-1145 (stacked processes on a 48pt build): its price was sharpened ~19% the same morning.
3. **Never reprice up after sending** unless the spec changes. Reprice down only when the miss is material (about 10%+). Small differences wait for the vendor answer.
4. **Spec-heavy or AI-mockup art: pad the design work into the price.** When the customer's art is a detailed illustration, AI render or scene that has to be redrawn for production, add the redraw (roughly $150–300 depending on how many illustrations) on top of the band price, and say plainly that the price includes the redraw. Austin's ballpark for a two-illustration letterpress + deboss card: about $500 / $750 / $1,000-ish at 100 / 250 / 500.
5. **Agents do spec concepts, humans don't.** Before payment, the concept is built by the AI vector engine (Nano Banana Pro from a cropped reference with "simplify, timeless, minimalist, New York agency line art, one stroke weight", then Recraft vectorize, then local flats). Designers only touch it after the order is paid. Worked example: QR-2026-1161 (scripts in this session: crop → NB Pro → Recraft → `flats.py` → NB Pro render).
6. **Emboss vs deboss with art on both sides:** if the back carries its own artwork, an emboss on either side pushes a negative into the other. Deboss both sides on 32pt duplex. One-colour letterpress jobs keep any filled area (e.g. a handle or band) in the same ink so it stays one colour. Shine without a second ink = clear or pearl foil + deboss (quote as a +$ line).
7. **Photos can't print on black paper.** Ink is translucent. Recommend dyed-through black stock + foil; a photo only goes on white paper with black printed around it (white edges and folds), and Austin doesn't recommend it. Price it as the more expensive alternative.
8. **Low-likelihood, high-effort leads get "respect pricing":** full band price (upper half), the landmine stated plainly, no free concept work beyond one agent-built concept when it helps close.

## I. No quote sits without a number (Austin, 2026-10-05, on QR-2026-1218)

1. **Every open quote request that has no price on it gets a preliminary number in the quote's options column** (`quote.set_options` + `quote.send`), however little we know. The point is pre-qualification: a real number shows we're responsive, tells them what it costs, and lets the budget sort serious buyers from the rest. If the number scares someone off, that's a good outcome.
2. **Thin request → 2–3 options** (section A.4): the most typical build plus one step up and/or one step down, one marked recommended. Lead with a one-line frame such as "This is the most typical build for what you described, it runs about $X."
3. **Public ladder prices first** where the build is a site product (NFC plastic / metal hybrid, metal, raised foil soft touch, Quick Ship lines, hang tags, inserts, stickers…). They're exempt from the floor and match what the customer sees on the site. Custom builds use the cost book × band as usual.
4. **Old leads count too** (weeks old, a human asked questions and nobody answered): send the numbers with an honest opener ("I never sent you real numbers on this, so here they are"). Skip only: quotes with an order or a later order by the same customer, duplicates of a priced quote (merge), archived quotes, and threads where Austin or a human holds the deal (an `Intake: STOP` / thread-hold note). For those Austin-held threads, his direct instruction to price them overrides the hold.
5. Renders aren't required for these preliminary numbers when there's no art; when there is a Studio concept, reference it in the message and render with the requote once they engage (section D).

## Log
- 2026-10-05 ~06:00 UTC (Cowork, Austin's chat): first sweep. Preliminary quotes sent on QR-2026-1172, 1145, 1171, 1181, 1161, 1160, 1170, 1253, 1234, 1292. Left for the autopilot under this doc: QR-2026-1290 (nudged 05:25 UTC, preliminary quote due from ~17:25 UTC) and QR-2026-1218 (already had a price table). Duplicate: QR-2026-1156 (Lillian, priced on QR-2026-1158). Already priced: QR-2026-1153 (Shelby, $127). Archived: QR-2026-1223.
- 2026-10-05 ~06:30 UTC (Cowork, Austin's chat): section H added. Resent QR-2026-1161 (agent-built line-art concept, deboss both sides, navy handle, $595 / $750 / $995 / $1,450, +$195 pearl foil; 3 attachments), QR-2026-1170 (black cotton + gold foil $650 / $850 / $1,250 per design; photo-on-white alt $950 @100), QR-2026-1145 (sharpened: $895 / $1,095 / $1,595; alt $745). Others left as sent (under the 10% rule or can't go up after sending): 1172, 1171, 1181, 1160, 1253, 1234, 1292.
- 2026-10-05 ~10:35 UTC (Quote Autopilot session, Austin's message): section I added. QR-2026-1156 merged into 1158 (duplicate). Second sweep of every unpriced status-new quote started (QR-2026-1218, 1123, 1121, 1107, 1080, 1077, 1063, 1062, 1056, 1022, 1003, 0960, 0908, 0884); QR-2026-0890 skipped (later order); QR-2026-1290 stays on the 17:25 UTC 12 h mark.
