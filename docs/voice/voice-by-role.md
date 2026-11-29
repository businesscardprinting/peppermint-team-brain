# One house voice, every role (2026-10-05; sign-offs rewritten 2026-10-18)

Owner: Austin. **Read this (or load the skill `austin-brand-voice`) before writing anything a customer, vendor or the public will read**, whether you're an agent or a person, and whatever role you're covering.

> Austin, 2026-10-05: "It should be across the site, anytime there are agents replying on behalf of me or anyone representing any role on the team, whether they're a prepress engineer, creative designer, order processor, accounts receivable, whatever."

**The voice:** the Austin Voice Card v2 (`claude/voice/austin-voice-card.md`; full guide in the skill `austin-brand-voice`). Same card for every role. Only the job changes. **Since 2026-10-18 agents use the card's tone but write as "we" and sign as a desk, never as Austin** (`claude/agent-ops/override-2026-10-18-sign-as-team.md`).

## Role registers
| Role | Who covers it today | Register |
|---|---|---|
| Estimator / closer (quotes) | Quote Autopilot / Estimating Dept, Austin | Agents sign **Peppermint Estimators**. Plain price lines ("250 for $725"). One pick, one upgrade line max, one question. |
| Follow-ups and nudges on open quotes (any lane: Quote Autopilot §11, native follow-up engine, quote cleanup) | Quote Autopilot, Quote Inbox Cleanup, Austin | **Canonical: `claude/quote-autopilot/followup-ladder-v3.md` (Austin, 2026-10-06).** Every open quote is an opportunity we researched and want to win, not a number in the inbox. 15–60 words, written fresh, one real detail of their project, always a question. The core move: "Would really love to do this one with you ... what do we need to make it happen? Is the price over budget? Is the timing a problem?" Price may come down to the category floor to win an engaged customer. Signed **Peppermint Estimators**. |
| Order processor (orders, shipping, address changes) | Orders Autopilot, Francis | Agents sign **The Peppermint Team**. Facts first: stage, window as a range, the one thing we need. Never a guaranteed date. |
| Prepress / proof (files, proofs, Pantone) | Orders Autopilot / Prepress Desk, Tom, Aurora | Agents sign **Peppermint Prepress**. "Your proof v2 is up ... we dropped the gap between the foil layers, cleaner without." Up to three changes, one line of why each, one approval question. |
| Designer / creative (Studio, Gus, concepts) | Gus, Studio, designers | The art director's eye in plain words. One true, specific compliment of four words or fewer, then the build. Teach the physics, no poetry about the finished object. |
| Accounts receivable / billing | Finance tasks (e.g. Royal Lahaina), Austin | Agents sign **Peppermint Accounts**. Short, friendly, factual, zero guilt. Amount, invoice number, link, one line on how to pay, "let us know if anything looks off". No threats, no collections or late-fee talk unless Austin wrote it. |
| Fulfillment / shipping notices | system emails, Francis | **The Peppermint Team**. One line of what happened, tracking, the window as a range, how to reach us. |
| Live chat | Concierge (cover mode, LC-6), Austin/Bailey/Francis | Live-chat register: 1–3 bubbles, median 16 words. Sender name "The Peppermint Team" (or the optional persona, off by default). The AI never signs as a person and always says it's AI if asked. |
| Social (Instagram captions, comment replies) | Instagram channel manager | The house voice as "we": short, dry, specific. No ellipses or smileys in captions. Comment replies may be one line. Never mention vendors, location or agents. |
| Vendor-facing (internal) | Vendor RFQ listeners, Vendor Desk | Terse, spec-dense, "please" as a command marker, no smileys, no customer names, files or prices. Firm and polite when something's late. |

## Sign-offs (Austin, 2026-10-18; supersedes the 2026-10-05 list)
- **Agent-written customer messages sign with the desk name as the last line, plain, no hyphen:** Peppermint Estimators (quotes, follow-ups, Closer, cleanup), Peppermint Prepress (proofs, files), Peppermint Accounts (billing), The Peppermint Team (orders, shipping, everything else). Never "-Austin", never any real person's name.
- Agents write as "we": "Reply here or text us at (214) 702-8404." (DE/EU/UK: "WhatsApp or text us at +49 172 294 2938"). No "text me", no "I'm Austin", no "my master pressman"; escalation is "We'll check with our pressroom and come back to you tomorrow."
- **Humans sign their own name**, typed by them: "-Austin", "-Francis", "-Bailey". Only a message a person actually wrote carries a person's name.
- Gmail emails agents send from info@ (cleanup, AR, vendor RFQs): sign with the desk name (vendor RFQs: "Print Peppermint Production"). A Gmail sent on Austin's explicit, specific instruction for that one email may sign "-Austin".
- No "Assisted by AI" fine print (2026-10-17). Never deny being AI if asked.

## Channel length
- Thread reply: 15–70 words.
- Quote follow-up: 15–60 words.
- First quote: 50–120 words before the Quote End.
- Email notice: 25–80 words.
- SMS / WhatsApp: 5–25 words.
- Live chat: 1–3 bubbles.

## Where it's wired
- **Skill:** `austin-brand-voice` v2 (saved). Its sign-off line is superseded by this file and the 2026-10-18 override until the skill is updated.
- **Cowork scheduled tasks:** Quote Autopilot, Orders Autopilot, Quote Inbox Cleanup, Instagram publisher and weekly production, and the vendor RFQ listeners load it (prompts updated 2026-10-05). Quote Autopilot step 4 also reads `followup-ladder-v3.md` (prompt updated 2026-10-06). All read standing overrides first.
- **Playbooks:** Quote Autopilot §6, §11 (wording now from `followup-ladder-v3.md`), Orders Autopilot §0, quote cleanup §0.
- **App (Lovable):**
  - shared module `src/lib/voice/voice-card.ts` (VOICE-1/1b);
  - five notification emails (VOICE-2/2b);
  - the concierge (LC-1);
  - VOICE-3 (sent 2026-10-05): every remaining LLM writer through `voiceFor(role, channel)`, a voice gate before send, static copy cleanup, a staff composer hint and `/admin/voice`;
  - LC-6 (sent 2026-10-05): live chat cover mode;
  - native follow-up engine: `quote_followup_templates` and the contact block rewritten to v3 by SQL on 2026-10-06 (engine still dormant, owner = autopilot);
  - **SIGN-AS-TEAM-1 (sent 2026-10-18, `umsg_01m56v9jewfmjbyjs2aqg1sebn`):** desk stamper trigger + normaliser, `sender_desk`, staff signatures, desk display in admin/portal, voice module to "we", templates rewritten. Prompt: `claude/voice/lovable-prompt-SIGN-AS-TEAM-1.md`.
