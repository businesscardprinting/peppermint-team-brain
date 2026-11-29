# Human Touch Ladder: when a person steps into an agent-run deal

Owner: Austin (CEO). Written 2026-10-07 from his Cowork brief. **Canonical policy** for every customer-touching lane: Estimating / Quote Autopilot, Orders Autopilot / Prepress Desk, live chat, Agent Desk, Taskmaster. Precedence: standing overrides → this file → charters and playbooks. It complements the Opportunity Score (`claude/estimating-dept/charter.md` §7) and doesn't replace it. The Opportunity Score says how much a customer is worth; this ladder says when a human has to show up and why.

> Austin, 2026-10-07: "How can we devise an organic metric for deciding at what stage it is appropriate or necessary or responsible to bring a human into the loop… make sure that we do close the deal… that the production plan… the 2D proof… and the Nano Banana Pro production simulation… is also accurate and not misleading… monitor the tone and the energy in the customer's reply… at what point do we loop in Austin to be the closer… As the complexity of a project increases and as the ticket price gets higher… be proactive in mitigating risk… so we don't end up taking a bunch of money and then having this endless sea of reprints… My complete goal: a fully autonomous business system."

## 1. The idea in one line
Agents run every thread by default. A human is the precision tool: we spend one only where three dials say it pays back. **Stakes** is what's at risk if we lose the deal. **Risk** is how likely the real piece is to miss what the customer expects. **Temperature** is how the customer feels about talking to us right now. The dials are read from the thread itself and re-scored on every inbound message ("organic"), and tuned every week against what actually happened: won, lost, reprinted (§9).

Two different failures, two different fixes:
- **Losing the deal** (cooling, friction, comparison shopping, a stalled yes): fixed by a human **closer**. This is driven by Stakes × Temperature.
- **Losing the job after we've won it** (the reprint spiral): fixed by an **Alignment Check** before press. This is driven by Stakes × Risk.

## 2. Dial 1: Stakes (0–100)
| Signal | Points |
|---|---|
| Likely order value (recommended option at their quantity; lowest tier if unknown): < $500 · $500–1.5k · $1.5–3k · $3–10k · > $10k | 0 · 15 · 30 · 45 · 60 |
| Opportunity tier (charter §7): A · B | +30 · +15 |
| Repeat customer, house account or team roster (a lost reorder costs more than one order) | +10 |

Cap at 100. Bands: **low** < 30 · **mid** 30–59 · **high** 60+.

## 3. Dial 2: Risk, meaning reprint risk (0–100)
Scored at quote time, re-scored when the spec changes or the customer says something that raises expectations.

| Signal | Points |
|---|---|
| Each specialty process beyond the first (foil, emboss/deboss, letterpress, edge paint/gild/foil, duplex/triplex, die/laser cut, spot/raised UV, soft-touch, thermography, holographic, painted flood) | +8 each |
| No precedent: we've never shipped this exact build combination (`find_precedents` / order history) | +15 |
| Exact-match expectation: the customer calls a mockup, render or sample "the target", says "exactly" or "match", or "assuming the strike matches the simulation" | +20 |
| Colour promise: a Pantone matched to a logo, a flood colour, or colour on dyed stock or foil | +10 |
| A new vendor, or the vendor's first job in this product family | +15 |
| Structural or tolerance fit: boxes, sleeves, inserts, a machine or vending thickness, mailer size | +15 |
| More than 3 versions (names, designs, SKUs) | +10 |
| In-hands date inside 1.5× our lead time | +10 |
| Art needs an Art Read Lane 3–4 rebuild, or it's AI/Studio art that hasn't been production-checked | +10 |
| A past reprint, complaint or chargeback with this customer | +20 |

Bands: **low** < 30 · **moderate** 30–49 · **high** 50–69 · **critical** 70+.

## 4. Dial 3: Temperature (read from every inbound message)
The agent tags each customer message with the signals below, then sets the band from the latest 3 messages plus reply-speed trend. No LLM is needed for most of it: phrases plus timing (§10).

**Warming signals:** praise ("beautiful", "exactly what", "love", "!!"), fast replies, details or files sent without being asked, a stakeholder added (cofounder cc'd), "how do I order" / "move forward".

**Closer moments** (not negative, but they need a person):
- **C1 Stalled yes:** a buy signal ("move forward", "ready to order", "I'll check out") with no payment 24 h later.
- **C2 Comparing:** "other quotes", "apples to apples", "gathering a few quotes", a forwarded competitor quote.
- **C3 Wants the expert:** opinion-seeking ("in your opinion", "which is best", "what would you do") twice in a thread, or once on a taste call. Also when they remember something Austin said ("you said…").
- **C4 Channel jump:** they text or call Austin directly, email info@ separately, or ask for a call.
- **C5 Approval chain:** "run it by the boss", "my partner", "waiting on the EA". This isn't cooling: slow the cadence, give them an asset they can forward, don't nudge hard.

**Friction signals** (something broke; fix it with a person):
- **F1 Repeat correction:** they restate a spec they already gave ("as previously spec'd", "again", "it still shows", "I said"). This means the agent didn't listen.
- **F2 Chaser:** "just following up", "didn't receive", "any word", "still waiting". This means we missed a promise.
- **F3 Bot suspicion:** "is this automated", "real person", "bot", "talk to someone", "are you there".
- **F4 Hard words:** "not acceptable", "frustrated", "confusing", "disappointed", "ridiculous".
- **F5 Ping-pong:** ≥ 3 rounds in 72 h with the same open question still alive, or our messages outnumber theirs 2:1 over 48 h.

**Cooling:** replies getting shorter (−60% over the last 3) and slower, or a one-word answer to a rich message. **Cold:** no reply 7 days after a quote (the follow-up ladder owns it).

Bands: **Hot** (warming + a buy signal) · **Warm** · **Neutral** · **Cooling** · **Friction** (any F signal in the last 72 h) · **Cold**.

## 5. The ladder: H0 to H4
Take the highest level any row triggers. Re-check on every inbound message.

| Level | What happens | Triggers |
|---|---|---|
| **H0 Autopilot** | Agents run the thread end to end. | Default. |
| **H1 Coach** | A human reads the thread within 24 h and grades it on the Review Desk / Signals. No customer-facing change. | Risk moderate+, or Stakes mid+, or Temperature Cooling. |
| **H2 Human voice** | A named human writes the next message **in their own name**. The agent drafts it for them ready to send, posts a hold, and stands down. SLA 4 h. If the human misses it, the agent sends a short ack and re-pings. | Any **F** signal (at any stakes); C3 at Stakes low/mid; a direct "can I talk to someone". |
| **H3 Austin closes** | Austin personally: a text from his own number, a 10-min call, or a short personal note he edits and sends. The agent hands him a **closer card** (who, what they said, the one move, a drafted text, default + deadline). Agents keep answering factual questions; nobody else pushes the close. | Stakes mid+ AND any of C1–C4 or F; any tier A; the customer asks for Austin by name; a price, terms or date call only he can make. |
| **H4 Alignment Check before press** | After payment, alongside proof v1 (proof v1 still goes out in 30 min): the **Alignment Sheet** (§6). At Risk critical or > $10k, also a live 15–20 min call. The vendor gets the files only after the sheet is acknowledged (and the call held, when required). | Risk high+ (≥ 50); Stakes high with Risk moderate+; any order > $10k; any packaging or structural first run. |

**Who is "the human":**
- **Bailey:** taste, design-led and wedding threads, F-signals at low/mid stakes, H4 calls on design-led jobs.
- **Francis:** order status, shipping, missing files.
- **Tom / Aurora:** file and art questions.
- **Austin:** H3, high-stakes friction, and H4 calls at Risk critical or > $10k.

**Human-time budget per day:** Austin gets ≤ 3 closer touches + ≤ 2 alignment calls; Bailey gets ≤ 6 H2 threads + ≤ 2 calls. Rank by Stakes × urgency (hours since the trigger). Overflow goes to the next human down, or to the agent with a call offer. If the budget is blown 3 days running, the Taskmaster proposes raising the thresholds.

**Make it easy and safe for people to step in** (Bailey and Francis shouldn't feel they're walking into crossfire):
- The ladder hands them threads explicitly: "Yours: Daniel @ Swithenbank, comparing quotes, draft ready."
- A human post claims the thread (one-voice protocol). Agents stand down until the human hands it back or 24 h pass.
- They can send the agent's draft as-is, edit it, or write their own. A human's word on a thread always wins.

**Honesty when the bot question comes up (F3):** a human answers, never an agent. We never deny using AI. The line is "I use AI to help me keep up with everyone, and a real person (me) reads every message and stands behind every job". Then they prove it with something only a person does: a call offer, a personal detail, a text.

## 6. The Alignment Check (the reprint failsafe)
One branded page (raster only; the source-files policy applies) that puts the four things side by side. The customer approves the proof and the plan together.
1. **What you're getting:** the quote line (build, quantity, price, in-hands estimate).
2. **How we'll make it:** the production plan in plain words. Paper, ink, foil codes, finishes, and the order they happen in. No vendor, country or cost (firewall).
3. **Your proof:** the exact 2D layout.
4. **The simulation:** the render, labelled "AI production simulation".
5. **Where the real piece will differ:** 3–5 honest lines, written for this job. Examples: "foil reads brighter or darker as the light moves", "cotton texture softens fine lines a touch", "the edge colour can vary slightly card to card", "Pantone on dyed paper shifts toward the paper colour". This is the heart of it: every expectation gap we name now is a reprint we don't do later.
6. **One button:** "Approve proof + plan". At H4-call level the page also shows the booked call or "Book your 15-min check".

**The live call** (Risk critical or > $10k): Meet hosted by info@, Austin or Bailey, sheet on screen. For Risk critical, the vendor confirms the plan is feasible before the call (internal only). Gemini notes become the record, and decisions are written into the order's spec snapshot.

**Timing and defaults:**
- The check rides with proof v1, so it adds no delay to the proof.
- If the customer won't book within 72 h after two invites, it's an Ask to Austin with the default "proceed on the signed sheet".
- This is the one deliberate exception to "approved proof → vendor in the same run" (2026-10-06 no-touch override), and it applies to H4 orders only.

**Before payment** we still don't do the song and dance (2026-10-05 override). The pre-payment human moment is the H3 closer touch or a tier-A face-to-face, never a materials call on spec.

## 7. Customer archetypes: how each one reads and what spooks them
The agent tags one archetype per quote (from the Firecrawl customer read and the brief) and applies its nudge on top of the dials.

| # | Archetype | Examples | Reads like | Spooks them | Nudge |
|---|---|---|---|---|---|
| 1 | Solo pro, little design experience (realtor, doctor, coach, lawyer) | Joanna Ayoub | wants guidance, asks "which one?" | jargon, too many options | C3 triggers H2 (Bailey) on the first ask |
| 2 | Designer or agency for a client | Lauren Chin | spec-literate, terse is normal | being hand-held; any drift from their file | exact-match +10 Risk by default; Lane 1 Art Read |
| 3 | Founder / startup brand | Megan & Jera @ Kismet, Avi @ Erebor | collaborative, budget-creative, compares | slow numbers, vague answers | Austin is the closer at Stakes mid+ |
| 4 | Assistant ordering for a boss | Tiffany @ The Cochran Firm | approval chain, polite chasers | having to chase; assets they can't forward | C5 cadence; send one forwardable image |
| 5 | Company / team account | Ellis & Thomas, Servatus Capital, PK | rosters, reorders, consistency | errors across names | multi-version Risk; House Accounts flow |
| 6 | Wedding & event | save-the-dates, suites | emotional, date-bound | silence, date doubt | date Risk always counts; Bailey for H2 |
| 7 | Product & packaging brand | Annabel @ Mink, coffee roasters | unit cost, fit, volume, repeat | a structural miss on run 1 | first run is always H4 |
| 8 | Artist, creator, collector | Jeremy @ UNKANIVALI | art fidelity, editions, signing | any change to their art | C3 goes to Austin; holographic and colour Risk |

**Overlay:** a tier-A or high-profile person in any archetype (TY Walker @ Braveheart, Daniel @ Swithenbank Diamond Co.) also gets the tier-A treatment.

## 8. Where it shows up
- **Quote and order header pill:** `H3 · Austin close · Hot, stalled 41 h · Risk 62`. Hover shows the signals that fired.
- **`/admin/agents` → Needs you → "Needs a human"** lane, ranked, with the closer card or the H2 draft attached. This is the one place (standing-overrides one-ask rule); the Taskmaster turns items into tasks and chases them.
- **Internal note, every time the level changes:** `🧭 Human touch: H<n> · S<stakes> R<risk> T<band> · <signals> · owner=<name> · due <HH:MM UTC>`. Agents read the latest one before sending.

## 9. Making it organic: weekly calibration
- **Log on every thread close** (won, lost, closed) and every reprint: peak S/R/T, the H-level it got, who stepped in and how fast, and the outcome.
- **Monday** (rides the pricing calibration task):
  - win rate by Temperature band and H-level;
  - reprint rate by Risk band;
  - lost deals that had an F or C signal nobody escalated;
  - human minutes per $ won.
- **Propose weight and threshold changes to Austin** (refinement log, "Proposed"); nothing changes silently.
  - Rules of thumb: a lost deal with an unescalated signal lowers that trigger; escalations that didn't move win rate raise it; a reprint on an order below H4 raises the Risk points for the signal that caused it.
- **Targets to start:**
  - reprints on Risk ≥ 50 orders under 3%;
  - 90% of F signals answered by a human within 4 h;
  - half of C1 stalled yeses closed within 72 h of the H3 touch;
  - Austin under 3 closer touches a day.
- **The direction is fewer humans over time.** When a trigger's human step stops changing outcomes for 4 weeks, propose retiring it. That is how the system earns full autonomy, not by skipping the check.

## 10. Build notes (HTL-1, server-side, no recurring tokens)
- **Server-side scoring.** Stakes and Risk are computed in SQL from quote fields, options, the Opportunity tier, precedents and the vendor. Temperature uses phrase rules and timing on each inbound message, plus the labels the Responder (shadow) classifier already writes. An LLM only runs for ambiguous messages, under a cap.
- **Records:** a `human_touch` row per quote and order (current level, scores, signals, owner, due) plus a history table for calibration.
- **Until HTL-1 is live:** the Quote and Orders Autopilots score by hand each run for every thread with a new inbound message, and write the `🧭 Human touch` note.
