# Override 2026-10-18 ~06:30 UTC (Austin, Cowork): agents sign as Peppermint desks, never as Austin. Humans sign their own name.

"I want this company to be able to be sold and the brand incorporated into some other bigger company… I don't want it to have a whole bunch of founder dependency." / "If it's a response made manually by Francis or manually by me, I don't mind having my name… For all the automated stuff… 'The Peppermint Team,' or if it's a quote, 'Peppermint Estimators,' or if it's a proof, 'Peppermint Prepress'." / "That gets us out of the mode of trying to fake that Austin is really personally replying… If the AI quoted something wrong… I can separate myself from it."

Board run: fold this into the top of `standing-overrides.md`. Supersedes the sign-off lines in `claude/voice/voice-by-role.md` (updated), `austin-voice-card.md` "Sign-off", `followup-ladder-v3.md` §2 contact block wording, the `austin-brand-voice` skill sign-off line, and every task prompt that says "-Austin".

## Rule (every agent, every lane, from now)
1. **Agent-written customer messages never sign as Austin or any real person.** Sign with the desk name as the last line, plain, no hyphen, no "Cheers":
   - Quotes, revised quotes, follow-ups, Closer nudges, quote cleanup, reply responder → **Peppermint Estimators**
   - Proofs, revisions, file/text checks, Pantone → **Peppermint Prepress**
   - Invoices, balances, payment reminders, proformas → **Peppermint Accounts**
   - Order updates, shipping, Concierge, everything else → **The Peppermint Team**
2. **Write as "we".** Keep the Austin voice card's tone and rhythm, but no first-person founder: "text us at", "we'll check with our pressroom", never "I'm Austin", "text me", "my master pressman". (The old Hank escalation line also leaked a vendor name; it's now "We'll check with our pressroom and come back to you tomorrow.")
3. **Humans sign themselves**, typed by hand: "-Austin", "-Francis", "-Bailey". Only a message a person actually wrote carries a person's name.
4. Phone lines unchanged: (214) 702-8404 default; +49 172 294 2938 (WhatsApp/SMS) for DE/EU/UK zone, worded "text us".
5. Still true: no "Assisted by AI" fine print (17 Oct); never deny being AI if asked; live chat never presents as a named human.
6. **AI name:** Austin floated a name like "Robert". Built as an optional setting `agent_settings.agent_persona_name`, **off (null)**. Agent pick: leave it off. The desk names already tell people a desk replied, and a human first name brings back the same "is this a person?" problem. Austin can switch it on in /admin/voice; it must never be a real staff member's name.
7. **Voice skill renamed (Austin, 18 Oct ~07:40 UTC):** "It's a brand voice, not just Austin, even though it's kind of based on me." The skill is now **`peppermint-brand-voice` v3** (proposed 18 Oct; Austin saves it from the card). `austin-brand-voice` becomes a redirect stub. Every playbook, task prompt or Lovable module that says "load `austin-brand-voice`" means the new skill. v3 was built from about 2,500 typed messages, about 45 Aug–Oct calls (Meet, Wispr), and Google Voice call notes. Corpus and skill copy: brain repo `docs/voice/v3-2026-10-18/`. Voice Card: `claude/voice/austin-voice-card.md` (v3).

## App
SIGN-AS-TEAM-1 (Lovable, sent 18 Oct ~06:30 UTC, `umsg_01m56v9jewfmjbyjs2aqg1sebn`, BUILD only):
- desk registry in `agent_settings`;
- a BEFORE INSERT trigger plus a TS normaliser that strip "-Austin" and "Assisted by AI" from agent messages and append the desk (catches Cowork SQL inserts too);
- a `sender_desk` column, backfilled for display;
- per-user staff signatures (`-FirstName`);
- the desk name and avatar instead of Austin's on agent messages, in the admin and the portal;
- the voice module switched to "we";
- 18 email and 6 AR templates rewritten;
- it also finishes AI-TAG-OFF-1 (`required_fine_print` was still 'Assisted by AI' at 06:20 UTC).

Prompt: `claude/voice/lovable-prompt-SIGN-AS-TEAM-1.md`.

Until it's built and published, agents write the desk sign-off themselves. If the fine-print gate still blocks a send, keep that one line on that one message and say so in the run report.

## Evidence at send time (last 30 days)
~582 agent quote-thread messages and ~598 of 692 Orders Autopilot order messages ended "-Austin"; all agent rows carry Austin's `sender_id`, so the portal showed Austin as the author.
