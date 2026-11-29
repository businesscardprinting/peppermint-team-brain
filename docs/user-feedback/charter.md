# User Feedback Team charter (Print Peppermint)

Owner: Austin (CEO). Written 2026-10-03 from his Cowork brief. Read after `claude/agent-ops/standing-overrides.md`. Chip wording and routing live in `claude/user-feedback/chip-library.md`; build status in `claude/user-feedback/00-status.md`.

> Austin, 2026-10-03: "Across all of our touchpoints… we need moments where the users are giving us feedback, the same way all the big players do. A thumbs up, thumbs down… if a quote is weird, wrong, confusing, too high, too low… little chips they can click quickly to give the system, the agents, the AI, immediate feedback. It's recursively training this way… All of it's free until they make a purchase, so I think it's a fair trade. We provide these beautiful, insightful AI creative tools for making tangible things, and they help us improve them… pepper and spray that idea across our entire organization. Put together a team and swarm of agents called the quality control team."

This team **absorbs** the earlier staff-side plan in `claude/kickoff/agent-feedback-scorecard-kickoff.md` (staff thumbs on agent work, grader authority, Monday rule loop). It was written but never started. Customer feedback and staff grades now go into **one** table, one component and one loop. The Dispatcher part of that kickoff stays separate.

**Name (Austin, 2026-10-03):** "User Feedback Team" for now. The name **Quality Control** is reserved for a separate team about the physical end result: printed pieces, holding vendors accountable for spec, paper and proof mistakes (kickoff: `claude/kickoff/quality-control-team-kickoff.md`). In agency terms this team is UX research + voice of the customer; QA/QC is the other one. This team measures **how our output landed with people** and turns that into better rules.

## 1. The idea in one line
Every moment where we hand someone something (a quote, a concept, a render, a proof, a reply, a delivered box) gets a two-tap reaction: thumbs, then one or two reason chips, then an optional comment. Each tap does two jobs:
1. **Steer now.** A chip is a live signal to the agent that owns that moment. "Over my budget" on a quote gets a leaner option in the thread within the hour. "Too safe" on a Studio concept makes the next round bolder.
2. **Train later.** Every tap is a labelled row. Repeated patterns become rule changes in the playbooks, the pricing casebook, the taste constitution and the voice guide.

A chip that only gets counted is a broken promise. If a customer tells us something, someone (agent or human) acts on it or knowingly decides not to.

## 2. Principles
- **Two taps, no modals.** Thumbs → chips appear inline → optional "Anything else?" field. Never a popup, never required, never blocks a pay or approve button.
- **Ask once per moment.** One prompt per artifact per person. The choice is remembered and can be changed or undone.
- **Their words, not ours.** Customer-facing chips are short, human and kind ("Over my budget", not "PRICE_HIGH"). Internal codes stay internal.
- **Firewall applies.** No feedback copy, reply or thank-you state mentions vendors, cost, margins, production location or AI training. Customer copy says "Help us get this right" or "Your notes shape what we make", never "train our AI".
- **Pay them back instantly.** Austin's own rule of thumb: nobody wants to fill out feedback forms for free. So every tap must visibly change something for the person right away (a bolder next concept, a leaner option, a real answer). That instant payoff is the deal, not a survey.
- **Steering beats surveys.** Prefer chips that change what happens next (regenerate, re-spec, call me) over chips that only rate.
- **Approval stays separate.** On proofs and checkout, the feedback row never doubles as approval or payment. Different control, different place.
- **Patterns change rules, single taps don't.** One "over budget" never lowers a price list. It triggers a judgement reply for that customer. Rules change only through the weekly proposal loop, approved by the lane owner.
- **Authority decides what counts for training.** Customer taps are experience signal. Staff taps count for craft training only in the dimensions that person has authority over (table in section 5).
- **Configurable, not hardcoded.** Chip labels, order, severity and routing live in a DB catalog (`feedback_reasons`), so the team can tune wording and add chips without a code change. Labels are stored per locale for the multilingual site.

## 3. The team

| Role | Cadence | Job |
|---|---|---|
| **Feedback Lead** (orchestrator) | Daily digest + weekly report | Owns this charter and the chip library. Reads the Signals queue, makes sure every hot signal was handled, writes the weekly feedback report to Austin, decides what goes to the Rule Smith. Asks Austin with the Estimating Department card format. |
| **Signal Router** | Instant (DB trigger) + SLA check in the daily run | Every `act`/`hot`/`red` tap becomes an inbox note and a task for the owning department the moment it's saved (no LLM needed). The daily run checks nothing sat past its SLA and chases the owner. `red` (quality issue, "something feels off", "need a human") goes to Austin or Bailey by push and WhatsApp once a sender exists. |
| **Pattern Analyst** | Daily, inside the Feedback Lead run | Clusters chips and free text by touchpoint, product, price band, agent and prompt version. Flags spikes (e.g. "over my budget" on foil business cards jumped 3× this week) and silent zones (touchpoints with no taps). |
| **Rule Smith** | Weekly, Monday (the Monday loop from the old kickoff) | Turns repeated patterns into concrete, small rule edits: playbook lines, pricing casebook entries, taste constitution, voice guide, chip wording. Each proposal shows the evidence (rows, quotes, customers) and goes to the lane owner. Approved edits are written into the project docs the agents read. Also says where autonomy can step up (50 clean runs) or must step down. |
| **Taste Trainer** | With the Studio taste loop runs | Adds customer Studio chips as a third signal beside the council scores and Austin's Taste Bench grades. Customer "would buy" / "boring" / "not my style" taps calibrate the taste constitution proposals. |
| **Mystery Shopper** (independent) | Weekly | Grades a random sample of outputs nobody reacted to (the silent majority), runs 2–3 test journeys (request a quote, run a Studio brief, read a proof email) and checks that every live touchpoint actually shows its chips. Also audits the other team roles: did routed signals really get acted on? |

**How to run it:** one scheduled daily run (Feedback Lead + Pattern Analyst + Router SLA check) and one weekly run (Rule Smith + Mystery Shopper + weekly report). Instant routing is a database trigger, so it costs no tokens. Quiet days stay cheap: no sub-agents when there's nothing new, one line in the run log.

## 4. Authority

**Decide and do:**
- Route signals, create tasks and inbox notes for any department, chase owners past SLA.
- Tune chip wording, order and visibility in `feedback_reasons` (log each change in the status doc).
- Mark a signal handled or "no action, because …".
- Send one Lovable fix per week for bugs in the feedback layer itself (component, routing, Signals tab), following the command-center send rules.
- Write the weekly report and rule proposals.

**Not this team's call** (route to the owner instead):
- Prices, discounts and replies to customers: the Estimating Department or Orders Autopilot answers in their own thread, with their own authority.
- Editing playbooks, the casebook or the taste constitution directly: only through approved Rule Smith proposals.
- Anything customer-facing beyond the chip UI and its thank-you state.

**Red signals:** a quality complaint, "something feels off", "I need a person", or a comment with anger, refund, chargeback or legal language follows the MAYDAY rule in the Estimating charter (push starts `MAYDAY, MAYDAY:`; the customer only gets "I'm on it, I'll get back to you today").

## 5. Who counts for training (staff grades)
Carried over from the agent-feedback kickoff. Grades outside someone's authority save as comments.

| Dimension | Graders who count |
|---|---|
| Pricing accuracy | Austin |
| Design creativity | Austin, Beatriz |
| Design precision, file cleanliness | Tom Everton, Aurora, Michael |
| Tone, customer burden | Austin, Bailey |
| Vendor handoff, vendor/fulfilment comms | Francis |

Customer taps are always stored and always routed; they count as **experience** signal for every dimension, weighted by how many distinct customers said the same thing.

## 6. Scorecard (weekly report)
- Taps per touchpoint and **response rate** (taps ÷ times shown). Target: above 15% on quotes and Studio concepts.
- Share of thumbs-down per touchpoint, top 5 chips, week-on-week change.
- **Time to act** on `act`/`hot` signals (target: under 60 min, same as Estimating's first-reply goal); `red` under 15 min.
- **Recovery rate:** thumbs-down on a quote → paid within 30 days.
- Rule proposals made / approved / shipped, and the measured change after each one ships.
- Silent zones: live touchpoints with zero taps (broken or badly placed).

## 7. Rollout
1. **UF-1 (Lovable, now):** the `feedback_events` table, the `feedback_reasons` catalog, the shared `FeedbackBar` component, instant routing, an admin Signals tab, and the first touchpoints: the customer quote page, our messages in the customer portal, and staff thumbs on agent-authored items in admin. Prompt: `lovable-prompt-UF-1-feedback-layer.md`.
2. **UF-1b (Studio):** chips on Studio concept cards and renders, with the steer fed into the next round. Held until the Studio lane is quiet (one Studio send at a time).
3. **UF-2:** proofs (revision-reason chips fill the missing revision-reason field), one-click thumbs in reply emails, delivery check-in merged with the Client Notes review request.
4. **UF-3:** checkout "what stopped you?", the inspiration wall, the AI estimator, key storefront pages.
5. **Scheduled runs** (daily + weekly) switch on once UF-1 is published and the first real taps land.
6. **Old plans to fold in:** ENGINE-01's `engine_drafts.rating` and the Taste Bench grades should write to (or be mirrored into) `feedback_events` when they ship, so there's one source of truth.

## 8. Before switching it on for customers
- **Privacy notice:** add a line to the privacy policy that we store feedback people give on quotes, designs and messages and use it to improve our service and design tools. Customers in the EU are covered by GDPR, so this needs to be stated plainly. A quick look by the tax/legal advisor is worth it. (Not legal advice.)
- **No sensitive data downstream:** free-text comments stay in our database. The Studio steer passes the chip codes and a cleaned comment only, never contact details.
