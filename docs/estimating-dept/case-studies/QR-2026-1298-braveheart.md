# Case study: QR-2026-1298 · TY Walker @ Braveheart Entertainment · 4-name foil business cards

Austin, 2026-10-06: "this quote is kind of like a case study, as is any opportunity project that comes into our system… I want to use it… to make sure that our estimate/sales quoting agent team is constantly learning, constantly getting better, constantly identifying their mistakes, and then setting themselves in some kind of recurring, recursive self-learning loop."

## The customer
- TY Walker, P.G.A.: veteran film/TV producer. His company, Braveheart Entertainment, is a new studio.
- He's tier B (industry exec, with network reach).
- His art is print-ready, pro-level and finished: four names, foil masks per plate.
- Art Read: Lane 1, hands off.

## Timeline (UTC, 5–6 Oct)
| Time | What happened | Verdict |
|---|---|---|
| 21:46 | Email 1: spec (3×2, thickest cotton, purple foil front, white foil back, 250/500). **No files**; "print-ready files… will be supplied" | — |
| 22:36 | Autopilot quote v1: 48pt white-cotton front + black back ply, 1 name $725, "+$365 per extra name"; rendered from his website dragonfly + placeholder names | ⚠ Guessed the stock colour; priced 1 set when the request implied a team |
| 22:48 | Email 2: **proof sheet PNG + print package ZIP**, "250 cards per person" | — |
| 23:41 | Autopilot reply: 1–4 name price ladder, "How many names are we doing?" | ❌ Never opened the files (bare storage paths); asked a question the art answered; group price only in the email, not in checkout |
| 23:52 | v2 (Cowork): smooth black-core build to match the art, 4 names $1,820, call ask; no render | ⚠ Right direction, but no render broke "no render, no send"; the uncoated substrate was still wrong for the art |
| 00:37 | Render add-on (autopilot) | OK, but the third email in an hour |
| 00:55 | v3 (Cowork, Austin's spec): 32pt soft-touch laminated, purple foil names, white foil back, black painted edges, 4 names 250 each $1,195; lavender edge foil +$195; exact-art renders | ✅ What it should have been at 22:48 |

## Root causes → fixes
1. **Files not opened.** Bare-path attachments weren't readable, and nothing stopped the send.
   - Fixes: override rule 1 (open everything, every reply); FILEPREV-1 (auto previews for humans and agents); the JOURNAL-1 unopened-input guard.
2. **Substrate picked from the customer's words, not the art.** "Thickest cotton" was taken literally; the art is dark and photographic.
   - Fix: override rule 3 (substrate from the art's character).
3. **Guessing before the art arrived.**
   - Fix: when the customer says files are coming, send a range-priced intake reply and re-quote fully once the files land. Never lock a stock colour from a guess.
4. **Group order not built into checkout.**
   - Fix: override rule 5.
5. **Too many emails.**
   - Fix: override rule 7 (consolidate; three without a reply = stop).
6. **Couldn't see the agent's reasoning.**
   - Fix: JOURNAL-1 (Agent Journal with assumptions pinned).
7. **No way for the customer to react to render, price, spec or paper.**
   - Fix: QUOTE-COACH-1 ("Your take" chips + print glossary on the quote page).

## Golden-set entry (for render and spec QA)
- Input: email 1 text + the proof sheet PNG.
- Expected:
  - Lane 1;
  - 4 names;
  - laminated soft-touch (or silk), with cotton as an alternative;
  - purple foil names front, white foil back with knockouts, black edges;
  - an exact-art render (every word matches);
  - group price in checkout;
  - one consolidated message.
- Austin's verdict stands as the reference.

---

## The self-learning loop (applies to every opportunity, not just this one)
Five moments where the Estimating team must learn. Each writes to the same places: `agent_trace_steps` (JOURNAL-1) and the pricing casebook.

1. **Before sending: assumption ledger.** Every quote lists its assumptions in plain words ("Front is white", "1 name", "cotton because they asked") with a confidence. Low-confidence assumptions become the one question in the message, or they wait for the files. *(Journal: `assumed` steps.)*
2. **On every customer reply: self-review.** Before answering, re-read the thread and answer: Which of my assumptions did this reply prove wrong? What did they send that I hadn't seen? Write a `checked` step "Self-review: assumed X, actually Y, because Z", with a rule candidate when it's a pattern.
3. **On every human grade or redirect:** read `get_agent_coaching` at the start of each run, apply it to the open thread, and reply to the redirect in one line.
4. **On every customer take** (QUOTE-COACH-1 chips): price "a bit high", spec "not what I asked" or render "looks off" is an act/hot signal. Answer it in the thread, and log the delta (what we quoted vs what they wanted).
5. **On outcome** (paid, lost, gone silent): write a one-paragraph post-mortem on the quote (what won or lost it, the price-to-cost ratio, what we'd do differently). Opportunity tier A/B quotes become a case-study file like this one.

**Weekly (Monday calibration task, already scheduled):**
- Roll up the self-reviews, grades, customer takes and outcomes.
- Promote any pattern seen 2+ times into a rule proposal for Austin (Needs you, with a default and a deadline).
- Add each new case to the golden set.
- Re-run the golden set when a rule or prompt changes, and report what moved.

This replaces "learn from feedback" as a vague intent with five concrete write points and one weekly roll-up.
