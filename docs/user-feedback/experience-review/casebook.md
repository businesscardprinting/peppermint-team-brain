# Experience casebook

One entry per customer experience that went wrong, or unusually right, for anyone who matters to the business. Each entry records what happened (timeline from the data), the root cause per miss, the fix and where it lives, and the lesson in one line. New entries go on top. Owner: Experience Review (User Feedback Team lane), `00-status.md` in this folder.

---

## 2026-10-30 · Andres Toro @ Dreamer Doer · QR-2026-1710 · tier B, founder of an experiential agency (NY/Chicago/LA)

**Outcome so far:** he came in angry ("Your AI designer failed, so I had to do it myself… I'm losing confidence… I may just go somewhere else"). Our quote came back fast and well, then two own goals followed. He booked a call anyway (Mon 2 Nov, Austin).

### Timeline (UTC, from the data)
| Time | What happened | Verdict |
|---|---|---|
| 30 Oct 15:39–15:47 | **Studio:** he answered 3 of 4 clarify questions (NFC vs QR: "Price both", holdovers: premium, company: Dreamer Doer). The form then "cleared" 4 times in 8 minutes, but **no Studio session and no concepts were ever created.** One question asked for the company name "for records" although his uploaded logo says DREAMER DOER. | ❌ Dead end, no message to him |
| 15:50 | Quote request: "Your AI designer failed, so I had to do it myself." Reference + logo attached. | |
| 15:54 | He ordered a sample kit himself (PP-2026-0964, second account andres.toro.nyc@gmail.com). It shipped at 17:31. | ✅ |
| 15:55–16:00 | **Live chat:** "wow your ai interface is really bad man…", "should I give up? or can I talk to a real person?", "are you there? is there any way to talk to a live person". The chat AI was paused and no human answered. | ❌ 2 h 22 m of silence after asking for a human |
| 16:38 | First quote, 48 min after the request. It owned the miss in one line, built straight from his reference, and showed renders, both builds, holdovers and three tiers. Call offered, and a human-touch card went to Bailey. | ✅ Good recovery |
| 18:22 | Austin joined the chat. His English reply went out **in Danish**: "Hi Andres... hvordan kan jeg hjælpe dig?…". The chat had detected `customer_language = da` from his first short English line and auto-translated staff replies. | ❌ Wrong language, to an already-annoyed founder |
| 20:21 | A dictation fragment reached his quote thread as a customer message: "Which ones? Which kind of dog? These are Pomeranians. Hey Andres, shall we have a call…". | ❌ Voice-to-text leak |
| 31 Oct | He booked the call himself (asked to skip holdovers and expedite the metal). Austin's "ignore the Pomeranian" correction (cmd 602e087e) was **held by the hours guard and never sent**. | ❌ The correction never reached him |
| 2 Nov 13:55 | Austin on the call; he clears it verbally. | |

### Root causes and fixes
| # | Miss | Root cause | Fix | Where |
|---|---|---|---|---|
| 1 | Studio dead end | Clarify → no session for a metal/NFC brief with an uploaded finished design. No failure message, no automatic handoff. Clarify asked for something the upload already showed. | Diagnose and reproduce. The Studio never ends silently: if it can't generate, it says so in one line, creates the quote with the uploads and promises a human with a time. Skip questions the uploads answer. | `lovable-prompt-STUDIO-DEADEND-2.md` (06–12 UTC window) |
| 2 | Asked for a human, got silence | Chat AI paused with no staff on shift, and no page to a human. | A customer asking for a person always gets an answer within 2 min (AI, honest: "a person will reply by <time>"), and a human is paged. Paused AI + waiting customer > 5 min = incident. | `lovable-prompt-LIVECHAT-HUMAN-LANG-1.md` |
| 3 | Reply in Danish | Language detected from one short English line; staff replies auto-translated with no preview. | Never switch language on fewer than 2 messages or ~12 words. A customer writing English gets English. Show staff the translation before it sends, with an off switch. | same prompt |
| 4 | Dictation leak | Austin's voice-to-text went straight into a customer thread. | 20 s "Undo send" on staff customer-facing messages, plus a soft "doesn't look like it's for this customer" check. | same prompt (composer part) |
| 5 | Correction never sent | The hours guard holds unprompted sends; it treated a correction like a follow-up. | A staff correction or apology bypasses the hours guard. Any blocked staff-authored send pings the author within 1 min. | CX-INCIDENTS-1 detects it now; the guard change goes with the next Ops Bus window job |

### What went right (keep doing)
- Quote in 48 min: owned the miss without excuses, built from his own reference, offered real choices, offered a call.
- He self-served a sample kit, and it shipped the same day.

### Lessons (one line each)
- A frustrated founder needs a human fast; speed beats polish.
- A system that fails must say so and hand off. Silence reads as "nobody's there".
- Never change the customer's language without strong evidence.
- Anything a human sends by voice gets a moment to take it back.
- A correction is urgent and is never held for business hours.
