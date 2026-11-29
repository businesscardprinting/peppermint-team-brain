# LIVECHAT-HUMAN-LANG-1 · Lovable prompt (BUILD only, no publish)

Window: 06:00–12:00 UTC (live chat edge function). One job: live chat never leaves someone hanging and never speaks the wrong language.

---

**Real case (chat `3b62eb66`, 30 Oct):**
- A US founder wrote "wow your ai interface is really bad man…", then twice asked for a real person.
- The chat AI was paused and no human answered for 2 h 22 m.
- His first line was detected as Danish (`customer_language = da`, source `detected`).
- So Austin's English reply was auto-translated and sent in Danish.
- Separately, a voice-dictation fragment ("Which kind of dog? These are Pomeranians") went to the customer on a quote thread.

**Please change:**

1. **Human request → answer in 2 min, page a person.**
   - When a chat customer asks for a human (reuse a phrase list; seed: real person, live person, human, someone, talk to, call me, phone), and no staff member has replied within 2 min, the chat sends one honest line, whatever `ai_state` is: "A person from our team will reply here by <time>. If you'd rather, leave your number and we'll call you." The time is the next staff shift start, or "within 15 minutes" during staff hours.
   - At the same moment, page the on-shift human through the existing attention/bat-signal path.
   - Paused AI never means silence: if the AI is paused and a customer message waits 5 min with no staff reply, the AI sends that holding line once.
2. **Language: no switch on thin evidence.**
   - Keep English unless the customer has written at least 2 messages or 12+ words in another language with high detector confidence, or chose a language explicitly.
   - Re-detect on each new customer message and switch back to English when they write English.
   - Show staff the outgoing translation with the original under it, plus an "Send in English instead" toggle that stays on for the conversation.
   - Backfill: reset `customer_language` to `en` where it was detected from fewer than 12 words.
3. **Undo send for staff.** Every staff (human) customer-facing message, in chat, quote and order threads, gets a 20-second "Sending… Undo" toast before it is delivered or emailed. Agents are not affected.
4. **"Is this for this customer?" soft check.** Before a staff message on a quote or order thread goes out, flag it with a light "Send anyway?" when:
   - it doesn't mention anything from the thread (the customer's name, product words or quote words), and
   - it looks like dictation (questions about unrelated topics, or starts mid-sentence).

   Keep it cheap: string heuristics, no AI. Never block.
5. **Corrections skip the hours guard.** A staff message containing "ignore", "sorry", "correction", "wrong message" or "please disregard" is never held by the hours or quiet-time guard. If any guard holds a staff-authored send, tell the author in-app within 1 min, with a one-tap "Send now".

**Tests:**
- human-request line fires once, at 2 min;
- paused AI + 5 min wait → holding line;
- "wow your ai interface is really bad man" stays English;
- a real Spanish/German conversation still translates after 2 messages;
- the undo toast cancels delivery and email;
- correction bypass;
- no change to agent sends.

Run the full build and fix until it passes. BUILD only, do not publish.
