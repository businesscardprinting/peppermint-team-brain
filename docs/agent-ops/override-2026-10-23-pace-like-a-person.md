# Override 2026-10-23 · Pace like a person, answer like an expert, never strand a ready buyer

**Source:** Austin, Cowork, 23 Oct 2026 ~21:30 UTC (agent audit chat). Applies to the Quote Autopilot, Quote Closer, Orders Autopilot and every Cowork chat that writes to a customer. Newer than and on top of the 14 Oct voice block and the 15 Oct cadence table where they touch the same thing. Audit with the numbers: `claude/agent-ops/audit-2026-10-23-quotes-orders-cadence.md`.

> "We want to give the most human experience possible. We really don't want our clients to know how much is being done by agents… even if that means, in some cases, doing things with a little delay."
>
> "Responsive enough to move the ball down the field, reassure them, build trust, help answer their questions, remove objections, and hold their hand all the way until they put in their credit card number… We also don't want to do it so fast that they feel like it's not a human. It needs to feel superhuman, like there's a person on the other end… it has to really feel like somebody has properly listened to them and properly sought out the correct answer to their question."
>
> (On the customer who phoned to check matte vs shiny gold foil before paying) "We could have had an agent reply… 'You can choose whatever color you want. It won't change the price. We think 171M would be a good fit. Here's the link to the video, and here's an image.' It's a fairly predictable question, and the answer is a reassurance."

## Rules

1. **Human pace, both ways.**
   - Never answer a customer message less than **20 minutes** after it arrived. Leave it for the next run. (With the hourly Closer this lands most answers 20–80 min after the customer wrote: fast enough to beat other shops, slow enough to read as a person.)
   - Never more than **3 customer sends in any 5 minutes** across a run, with a random 45–150 s gap between sends. No burst of eleven #1 follow-ups in the same minute (13:23 UTC, 23 Oct).
   - Exactly one message per customer per run. A second identical send (QR-1541, 23 Oct) is a duplicate: verify before sending, per the closer card §4 mechanics.

2. **A customer's newest message is always answerable.** The one-voice skip applies only when (a) someone else holds a live thread hold, or (b) a person or another agent has written to the customer **after** the customer's latest message. A staff or Cowork post from **before** that message never blocks answering it. This is what `one-voice-protocol.md` §6 already says ("since their last message"); the closer card's "any staff post in the last 6 h" over-reached and stranded Jesse @ Crafthammer's foil question on 23 Oct.

3. **Open their files, then answer.** Before any reply to a message with attachments, open each file from `agent_quote_context.attachments` / `agent_order_context.attachments` (previews first), actually look at it, and write the JOURNAL `saw` step with `opened:true` per file (console protocol §C/§E). Email signature logos and social icons (`image001.png`… inline in a signature) are looked at too; it takes seconds. A reply that the file guard blocks is not "handled": 8 of the Closer's replies in 9 days were blocked this way, including three ready buyers on 23 Oct (Amir @ Palram "Confirmed", Georgia's save-the-dates "otherwise we're set", Kat @ Spirit of America's logo question).

4. **Answer the actual question, completely, and show it.** When the customer asks something real, the reply answers it in full and carries the proof: the foil video, a photo or render, the paper page, the exact code. Up to about 120 words when the answer needs it; follow-ups stay 15–60. "Complete and caring" is the bar; Austin's 14 Oct voice rules still ban flowery words, compliments and filler (his "long, flowery" today means thorough, not gushing).

5. **Quick answers are the Closer's own job, same run, no handoff.** Predictable reassurance questions get answered directly by whoever owns the thread (pack in the closer card §5a): foil colour or finish swaps, matte vs shiny, paper feel, turnaround, proof process, shipping, envelopes, another quantity already on the quote, how to pay. Only a new build, new render, new price or a deal over $1,000 / tier A goes to the Autopilot.

6. **Never promise on Austin's behalf.** If what a customer is waiting for depends on Austin (a cost OK, a photo he must shoot, a decision), the customer never gets a date Austin hasn't committed to. Say it's with Austin personally and that we'll come back the moment it's confirmed; post the Ask with a deadline and a default. If an Ask on the same thing has already gone stale once, the next one is a MAYDAY push, not a new promise. Worked example of what not to do: Mark @ Legends Memoirs (RPP-2026-0551), promised the reprint cost and a gold chip photo four times since 6 Oct, all missed, all signed as if by Austin ("my bad").
   - **Route to the team first, not Austin** (Austin, 23 Oct: "we should have enough humans to solve that issue"). A physical thing the customer is waiting for (a colour chip, a photo of stock or ink, a sample) goes to Hank, through Francis; a customer decision or reply goes to Bailey; a money call is the only part that waits on Austin, as a separate one-line Ask. RPP-2026-0551 went wrong because the chip photo was filed as "Austin must shoot it" and Hank was never asked.

7. **Sign-off and fine print** follow the `peppermint-brand-voice` skill (v3): team desk, no "-Austin" on agent-written messages, no "Assisted by AI" (17 and 18 Oct blocks). The closer card is updated to match.

## Cadence (US-hours tempo, applied 23 Oct, see the audit for cost)
Customers write and request quotes mostly 14:00–01:00 UTC (US 9 am–9 pm Eastern); 02:00–11:00 UTC is quiet. Runs follow the customers. Exact schedule and $/day in the audit doc; the 15 Oct cadence table is read with these times.

## Update 24 Oct ~00:15 Berlin (Austin, same chat)
Austin's follow-up verdicts are the top block of `standing-overrides.md` (2026-10-24): tag-team threads instead of one-voice blocking (the record of who wrote what is the safeguard), a ~30-minute human rhythm (random 15–45 min waits, 1–4 min gaps, irregular follow-up times), simple questions answered by whoever is on the thread using every source and MCP we have, conversion-first replies that may run long when they teach production, and no time-sensitive promises we don't control. Rules 1, 2 and 4 above are read with those numbers. Closer now runs every 30 min in US hours and wakes the Autopilot on a handoff (max 4 a day). File guard fix: FILE-GUARD-SIG-1 (`claude/agent-ops/lovable-prompt-FILE-GUARD-SIG-1.md`).
