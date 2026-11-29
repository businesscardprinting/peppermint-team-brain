# Standing override 2026-10-07 ~18:30 UTC (Austin, Cowork): the Human Touch Ladder

> "How can we devise an organic metric for deciding at what stage it is appropriate or necessary or responsible to bring a human into the loop… monitor the tone and the energy in the customer's reply… at what point do we loop in Austin to be the closer… as the complexity and ticket price get higher… be proactive in mitigating risk… so we don't end up taking a bunch of money and then having this endless sea of reprints."

**Canonical policy: `claude/policies/human-touch-ladder.md`.** It applies to every customer-touching lane. In short:

1. **Score three dials on every thread, every time the customer writes:**
   - **Stakes** (deal value + Opportunity tier + repeat);
   - **Risk** of a reprint (processes, no precedent, exact-match expectation, colour promise, new vendor, structural fit, many versions, tight date, past reprint);
   - **Temperature** from the customer's own words and timing:
     - closer moments: C1 stalled yes, C2 comparing, C3 wants the expert, C4 channel jump, C5 approval chain;
     - friction: F1 repeat correction, F2 chaser, F3 bot suspicion, F4 hard words, F5 ping-pong.
2. **Ladder:**
   - H0 autopilot.
   - H1 a human grades within 24 h.
   - **H2** a named human (Bailey by default) writes the next message in their own name, from an agent draft, within 4 h. This is the default for **any** friction signal.
   - **H3 Austin closes** (a personal text, a 10-min call or his own note) when Stakes ≥ 30 and a C or F signal fires, or for tier A.
   - **H4 Alignment Check** before press when Risk ≥ 50, Stakes high with Risk moderate, > $10k, or a first structural/packaging run.
3. **Write the level** as an internal note `🧭 Human touch: H<n> · S.. R.. T.. · signals · owner · due` whenever it changes, and read the latest one before sending. HTL-1 (Lovable, sent 18:3x UTC, queued) will compute it in SQL; until then the autopilots score by hand.
4. **H4 Alignment Sheet** goes out with proof v1 (no delay to the proof). It shows what they're getting, how we'll make it (no vendor or location), the proof, the simulation, and 3–5 honest "where the real piece will differ" lines; one button approves proof + plan. A live 15–20 min call (info@ Meet, Austin or Bailey) is added at Risk ≥ 70 or > $10k.
   - **Vendor release waits for sign-off on H4 orders only.** This is the one exception to the 2026-10-06 "approved proof → vendor same run" rule.
   - If they won't book within 72 h after two invites: Ask Austin, default "proceed on the signed sheet".
5. **Before payment** there's still no materials song and dance (2026-10-05 rule). The pre-payment human moment is the H3 closer touch or the tier-A face-to-face.
6. **Bot question (F3):** a human answers and never denies AI: "I use AI to help me keep up; a real person reads every message and stands behind every job."
7. **Human-time budget per day:** Austin ≤ 3 closer touches + ≤ 2 alignment calls; Bailey ≤ 6 H2 threads + ≤ 2 calls. Rank by Stakes × urgency.
8. **Weekly calibration (Mondays):** outcomes by level, band and risk feed proposed weight changes to Austin. The aim is to retire human steps that stop changing outcomes; that's how the business earns full autonomy.

**Open decision for Austin (default applies if silent by Fri 9 Oct 18:00 UTC):** the H4 alignment call happens **after payment**, before vendor release. The alternative is before payment for > $10k jobs. Default: after payment.
