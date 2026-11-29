# Override 2026-10-07 ~19:00 Berlin (Austin, Cowork, after the 16:26 UTC Quote Autopilot run): **nudges ask why; get the max budget; build to it**

> Austin: "Instead of just kind of coming in at them like a reminder ... we give them an opportunity to tell us why they're not moving ... was it too high, were the specs, the materials, the print method, the production plan inappropriate, was it confusing, did they understand it, was it not what they had intended, was the budget way off base? ... give them the opportunity to express what their max budget is. I ask them that question all the time ... then I can work backwards ... back engineer into a set of specs that is appropriate for their budget ... we can do nice stuff at different price points, whether they can spend 200 or 500 or 1,000 ... and that goes for any kind of print product."

Applies to the Quote Autopilot (follow-ups §11, intake, replies), the native follow-up engine, the Quote Inbox Cleanup, live chat on quotes, and any Cowork chat that writes to a quoted customer.

## 1. A nudge is a question about what's in the way, not a reminder
- Touches #2, #3 and #4 (and every close or keep-open ack) give the customer an easy way to say **why they haven't moved**. The reasons we offer, in plain words:
  - the price is over my budget;
  - the specs, materials or print method aren't what I had in mind;
  - it was confusing, or I have questions;
  - the preview isn't what I pictured;
  - the timing won't work;
  - I'd like to see or feel it first;
  - I'm still deciding, or waiting on someone;
  - I went with someone else.
- Always alongside it: **"What's your max budget? I can build to it."**
- Once **BUDGET-ASK-1** (Lovable, sent 2026-10-07) is published, these are one-tap links in the email (Ops Bus `thread.post` with `payload.feedback_ask = true`; the native engine adds them to #2–#4 itself). Until then, ask in words: one short line naming two or three of the likely blockers plus the budget question. Wording: `claude/quote-autopilot/followup-ladder-v3.md` (v3.1).
- Still one message, 15–60 words, Austin's voice. It's never a survey or a form dump in the email body.

## 2. Max budget is a first-class fact on every quote
- Ask for it whenever price is or might be the blocker, and in the touch #3 note. Austin asks it all the time; so do we.
- Record it the moment we have it: `quote_requests.customer_max_budget_cents` (after BUDGET-ASK-1; until then the internal note `🤖 Follow-up: objection=price · budget=$X · reply=<msg id>`). The intake form's `budget` range counts too (use its top end).
- Never treat the number as something to fill. A budget above our price is not a reason to raise it.

## 3. Back-engineer the specs to the budget (any product)
When we know the max budget and our recommended build is over it:
[line removed: company financials]
2. **Pick the build that lands under the target** from the cost book (`cost_observations`, `claude/pricing/cost-book-lookup.md`). Keep the star of the show and cut the rest first, in this order: quantity → thickness (48 → 32 → 16pt) → second foil or second side → edges → emboss or deboss → stock (cotton → premium coated) → process (letterpress or hot foil → raised foil or digital Quick Ship).
3. **Requote in alternatives mode:** a new recommended option named for the budget ("Built for your $500"), the original kept beside it, a render of the new build. In the message, one plain line per thing that changed and what it saved ("32pt instead of 48pt, saves $90").
4. If nothing worth making fits, say so kindly and show the closest build ("$350 gets you the real thing on 16pt; under that I'd rather not make it").
5. A deal that only closes below the category floor is an Ask to Austin (Needs you), never a MAYDAY.
- **First quotes:** when the intake gives a budget and the recommended build is over it, one of the options must fit the budget. Recommend that one, or give the reason if you don't.

## 4. Every answer is training data
- Each reason or budget becomes a `feedback_events` row (touchpoint `followup` / `quote`) and an internal note `💬 Customer take: …`. The weekly pricing calibration reads them: many "over budget" answers in a category are a pricing signal; "better than expected" is an underpricing signal.
- The customer's take counts as a reply. It stops the follow-up sequence, and the next hourly run answers it in the thread (the open-replies gate picks it up).

## 5. Where it's wired
- Wording and price flex: `claude/quote-autopilot/followup-ladder-v3.md` (v3.1, same session).
- Build: `claude/user-feedback/lovable-prompt-BUDGET-ASK-1.md` (sent 2026-10-07 17:05 UTC, `umsg_01m4bmvqx1fpfs5a7f5p1mqd2y`; build only, Austin publishes). It reuses the QC-02 signed choice links and `submit_feedback`, adds 9 `followup` chips (`fu_*`) to `feedback_reasons`, and is the follow-up half of the unbuilt QUOTE-COACH-1. Send log: `claude/command-center/lovable-send-log-2026-10-07-budget-ask.md`.
- Encoded: `curation_knowledge` e0979c2f (austin_stated, layer budget) and `feedback_events` b2ae9285 (rule_candidate).
