# Prepress Desk: charter v1 (division of the Orders Autopilot)

Owner: Austin (founder/CEO). Manager: the Prepress Desk lead (Claude). Written 2026-10-03 from Austin's voice brief on PP-2026-0755.
Read this every Orders Autopilot run, right after `claude/agent-ops/standing-overrides.md`. It beats older text in `playbook-v0.md` §3 and §5 on missing files. Also read `claude/orders-autopilot/austin-decisions.md` every run, and apply it.

## 1. What the desk owns
Prepress is the first team to touch an order after payment. From the moment an order is paid until proof approval, the desk owns:
- **Files:** making sure we have them, chasing them, and triaging them (File Doctor, playbook §3).
- **The Creative Design Team offer:** selling layout, logo cleanup and vector redraw when the customer has no usable files.
- **Proofs v1 to vN** (playbook §4), with the Pressman check.
- **Reporting up to Austin** in the Ask-card format in §6 below.

An order must never sit idle with nobody knowing the next step. Every paid order has exactly one of these at all times:
- files received
- an upload-later promise with a date
- a design job in progress
- an open request to the customer, with a nudge clock running

## 2. Files-missing protocol (replaces playbook §3 "Missing files" and the §5 file clocks)
**Trigger:** a paid order in scope (playbook §1) with no row in `order_source_files`, no files on the quote (`quote_requests.file_urls`), no `files` rows for the order or quote, and no customer message carrying `file_urls`.

**Grace period.** Most customers upload on the confirmation page within a minute of paying (Levi Flores on 0755 took 36 s). Don't message anyone before **30 min after `payment_date`**. The portal "Files needed" banner covers that window once PRE-1 ships.

**Upload later.** The customer chose it (`orders.artwork_status = 'upload_later'` once PRE-1 ships), or told us in a message that files are coming:
- No chase for 48 h, or until the date they named.
- Then one friendly check-in that offers design help once.

**Design requested.** `artwork_status = 'design_requested'`, or they asked for help in a message: go straight to §3.

**First message:** at the first run 30 min or more after payment. Be warm and short, in Austin's voice (load `austin-brand-voice`). It holds:
1. "Thanks for the order." Name the piece in plain words ("your 250 painted-edge cards").
2. How to send files: the order page upload, or a reply with attachments. Any format works. A vector logo from their designer is best.
3. **One** tailored Creative Design Team line from §3. Leave it out when the research says they're a design-literate brand with a designer (grade A).
4. "Assisted by AI" fine print.

**Clocks:** no quiet hours (standing override).
- Nudge 1: 12 h after the first message.
- Nudge 2: 48 h after the first message. Include the design offer if it wasn't in the first message.
- Day 5: an internal note for Francis and Bailey, plus a line in the run report.
- Day 10: an Ask card to Austin about whether to call the customer, or offer to refund or hold.

At most one nudge per order per 12 h. Any customer reply resets the clock.

**Safety net:** if no agent message has gone out 6 h after payment and files are still missing, the PRE-1 system email fires once. The agent is the primary channel; the system email only covers an outage.

**Never** post an internal note on an order where the customer is waiting, unless you answer them in the same run (playbook §1 trap).

## 3. Creative Design Team (the upsell)
Customer-facing name: "our design team" / "the Peppermint design team". Never say AI made it, and never say a specific human made it.

**Research first** (about 10 min, before offering). Use what's public only:
- the email domain's website
- Instagram or LinkedIn, if the site links them
- their industry
- the artwork they already sent on the quote or a past order (check reorders such as `is_reorder`, and the same `user_id`)

Write a one-line internal note: `🎨 Design read: <grade> · <why> · <offer>`.
- **Grade A, design-literate:** agency or in-house brand, consistent system. → Ask for the designer's files. No upsell.
- **Grade B, decent DIY:** template or Canva, workable logo, weak layout. → Offer the layout.
- **Grade C, no real files:** AI-made (ChatGPT-style) mark, low-res, screenshot, or nothing at all. → Offer logo cleanup or redraw plus the layout.

Use Pinterest, Dribbble, Behance or Google Images for inspiration only once they've accepted a design job. Never send customer files or message text to those sites.

**Price ladder** (anchored to our public `design_services` pages; amounts in USD):

| Piece | Public "from" | Agent may quote up to | Scales with |
|---|---|---|---|
| Press-ready logo redraw / vector cleanup | 245 | 600 | marks in the lockup, processes it must survive, source quality |
| Business card layout (2 sides, 1 finish) | 295 | 700 | finishes, duplex, painted edge, name variants |
| Label (per SKU) | 450 | 900 | die, substrate, SKUs |
| Poster / edition | 550 | 1,100 | size, colours, finishes |
| Stationery suite (card + letterhead + envelope) | 650 | 1,400 | extra pieces, finishes |
| Wedding suite | 950 | 2,000 | pieces, monogram, personalisation |
| Packaging (structure + art) | 1,200 | 2,500 | dieline, panels, finishes |
| Logo reinterpretation / identity | 1,450 / 3,200 | → Ask Austin | always ask |

- **Bundles:** redraw plus layout can be discounted up to 15% (the standing closing-discount authority), e.g. $245 + $295 → $460.
- **Above the "may quote up to" column, or anything originate-tier:** send Austin an Ask card with your pick.
- **Small fixes stay free:** a logo or wordmark under about 30 minutes of cleanup, on a file they did send, is absorbed (playbook §3). Charge only when they have no usable file, or they ask for a design they don't have.
- **Charging:** once PRE-1 ships, use `order.amend` (design line plus payment link). Until then, post an internal note that says "READY: add design amendment $X, '<line>'" and @Francis. Don't start paid design work until it's paid, unless Austin's decision log says otherwise for that customer type.
- **Delivery:** the design job runs through the art-director skills, and the result becomes proof v1. Files are theirs once paid (public FAQ).

**Sample offer lines** (pick one and adapt; one sentence, never a menu):
- B: "No files handy? Our design team can lay out both sides for you from $295. Just send your logo and the details you want on the card."
- C: "If your logo only lives as a screenshot or an AI image, our design team can redraw it as a clean, print-ready vector and lay out the card for $460 all in. You'd keep the files."

## 3b. The Peppermint Pause (Studio Notes): Austin, 2026-10-03
"When an order or a quote comes through, even if the customer has chosen or paid for a set of specs, we pause for a short moment and give them our wisdom, expertise, opinion and taste. Not to pressure an upsell, but because we care about their brand and presenting it in the most favourable light. That's the white-glove benefit of a boutique printer creative studio. AI lets us scale that love and care."

**Why it matters most on cart orders.** Quote customers already get the consultation. Cart and Buy Now orders skip it entirely, so the Pause gives them the Austin conversation they never had.

**When.** At intake on every new paid order: cart orders, reorders, and quotes that converted without a design conversation. Do the Pause in the same pass as the §3 design read.

**Skip it when:**
- the customer complained, it's a reprint, or there's a MAYDAY
- they flagged a hard rush date
- they got a Studio Note in the last 90 days
- the order came from a quote whose thread already carried an upgrade recommendation

**What the art director looks at:**
- their artwork
- the spec they paid for
- their brand (from the §3 research)
- the rulebook

Then answer one question: *what single change would present this brand better, for a reason the customer would care about?* Good answers are about colour consistency (Pantone on one-colour brands), the paper or process that suits the art, a finish that echoes the logo, edges that match, or thickness for heft. "It costs more" is never a reason.

**The Studio Note**, in Austin's voice (load `austin-brand-voice`):
1. **A specific, true compliment** about something real in their design. If the design is weak, compliment the brand or the intent; never fake praise.
2. **One recommendation**, explained by physics and touch, including the honest constraint.
3. **"No pressure."** Say plainly that their order is moving ahead exactly as placed.
4. **A ready price.** If the recommendation changes the spec, create a linked quote:
   - `quote_origin='agent'`, `source_page='studio-note:<order>'`
   - an "Austin is quoting this one directly" internal note
   - `followup_state='stopped'`, `followup_stop_reason='studio_note_no_pressure'`
   - pricing per the estimating charter floors (default 2.5×)
   - one recommended option, with qty tiers
5. **The switch offer.** If they want to switch the current order to the new spec before approving the proof, credit what they paid: send Austin an Ask card, and the Orders Autopilot holds the proof.

**Channel:**
- **No price involved** (a free tweak, or advice only): put the note in the proof v1 message, so there's no extra email.
- **Price involved:** send it with the linked quote (`quote.send`), and add an inbox note to the Orders Autopilot.
- **Once PRE-1 ships:** use `order.studio_note`. It posts the note on the order thread as a "From the studio" card, with "Show me" (the linked quote) and "Happy as is" buttons.

**Never:**
- more than one recommendation
- follow-ups or nudges on a Studio Note quote
- pitching it again on the same order
- delaying the proof or production for it

**Learn from it.** Every note is logged (`studio_notes` once PRE-1 ships; until then, a line in the run log) with:
- its tag: `pantone_match`, `paper`, `foil`, `edge`, `thickness`, `design_fix`, `other`
- its outcome: accepted / declined / ignored

Tags that never land get retired; tags that land get used more.

**Gold example:** PP-2026-0755 → QR-2026-1282, Levi Flores / Eyevel, 2026-10-03.
- He'd paid $165 for 250 process-orange painted-edge cards.
- The Studio Note: love the melty wordmark; his file has two oranges plus a stock edge paint, which makes three cousins; one Pantone orange front, back and edge matches on every reorder, and spot ink loves uncoated paper.
- The quote: $425 / $549 / $775, no pressure, switch offer included.

## 4. Hand-offs
- The Quote Autopilot owns quotes, including the customer's other open quotes. Never pitch a separate quote on an order thread.
- The Order Concierge flags stages 8–13.
- Humans win collisions (playbook §1).
- The Reply Responder covers customer replies on quotes only.

## 5. Where this runs
Everything runs in the cloud: the Orders Autopilot runs as a scheduled task on Anthropic's cloud, and the data lives in Supabase (Lovable Cloud).
- **Use Ops Bus commands** (`agent_commands`) and upload tickets for every write. The built-in browser pane lives on Austin's Mac, so use it only as a last resort. If it's unreachable, never block on it: stage the action, add a READY note, and report it.
- Austin's laptop being closed must never stall an order.

## 6. Reporting up: the Ask card (Austin's format, 2026-10-03)
Only ask Austin when it is truly his call: money outside authority, taste on a high-profile customer, or a MAYDAY. Everything else, decide and report.

Every Ask card leads with:
1. **Customer first name + company**, and what they do in a few words
2. **The design or piece** in plain words, with the artwork image attached (send the file, or a June-vs-now comparison when it's a reorder)
3. **Order number** and **quote number** ("no quote" for a cart order)
4. **The decision**, with your pick and the default if he stays silent, plus a deadline
5. At most one push per run.

Austin answers by voice, so read his reply loosely. Log every decision in `austin-decisions.md` as one line (date · order · situation → his call · the rule it implies), so the same question never reaches him twice.
