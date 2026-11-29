# Quote follow-ups v3.2: every open quote is an opportunity we want to win

Owner: Austin. Written 2026-10-06 (Cowork), v3.1 on 2026-10-07, v3.2 on 2026-10-08. **Canonical for the wording of every quote follow-up and follow-up ack**, whoever sends it: the Quote Autopilot (playbook §11), the native follow-up engine (`quote_followup_templates`) and any Cowork chat. **Since v3.2 it is also canonical for the channel of touch #3 (Gmail, §3b).**

It replaces playbook §11.4 (message rules), the §11.5 templates and the §11.7 ack texts. The mechanics in §11 stay as they are: due query, cadence, stop rules, claim → send → verify → record notes, reply classes.

> Austin, 2026-10-06: "Let's make sure that we're reaching out in a kind of human, organic way. It can also be from me, Austin, with messages like, 'Hey, would really love to work with you. Think it's a good fit for us. What do we need to do to make this happen? Is the price out of budget? Is the turnaround time a problem?' ... Short and sweet in my voice. They're not just a number in our inbox. They're an opportunity that we researched and we liked, and we think we can do good work for, and we're okay with a little less profit in order to win."

> Austin, 2026-10-07: "Instead of just kind of coming in at them like a reminder ... give them an opportunity to tell us why they're not moving ... was it too high, were the specs ... inappropriate, was it confusing ... was the budget way off base? ... give them the opportunity to express what their max budget is. I ask them that question all the time ... then I can work backwards." Full rule: `claude/agent-ops/override-2026-10-07-nudges-ask-why-and-max-budget.md`.

> Austin, 2026-10-08: "If we haven't gotten a response after the second nudge, we may send the third one directly from our Gmail inbox so we improve deliverability, because I think some of our notification emails ... go to junk folders or spam sometimes ... just a short direct email from us ... are we good to close this out? Are you still interested?"

## 1. The mindset
- We researched this person, we liked the project, and we think we'd do good work for them. Write like that's true, because it is.
- The goal of a follow-up is **to find out what's in the way**, not to remind them the quote exists. Price, specs or print method, confusion, the look, timing, a boss who hasn't signed off, or they went elsewhere. Once we know, we can fix it.
- **The max budget is the most useful answer we can get.** With it we work backwards to a build that fits (section 5).
- Austin is fine giving up a little margin to win an engaged customer (section 5).

## 1b. The "what's in the way" ask (v3.1)
- Touches #2, #3 and #4, and the close and keep-open acks, carry the ask.
- **After BUDGET-ASK-1 is published:** send with Ops Bus `thread.post` and `payload.feedback_ask = true`. The email then shows a quiet one-tap row under your message ("What's in the way?" + reasons + "Tell me your max budget"). Your own text stays 15–60 words and just leads into it ("If something's off, one tap below tells me what."). Don't list the reasons in your text as well.
- **Until then (or if the flag is refused):** ask in words, in one line, naming two or three likely blockers for this thread plus the budget. Example: "Was it the price, the specs, or just not what you pictured? If it's budget, what's your max? I can build to it."
- **Touch #3 goes by Gmail (§3b), so it never has the one-tap row.** It always asks in words.
- Pick the likely blockers from the thread (a big number → price; a Studio concept → "not what you pictured"; a hard date → timing). Never all eight in prose.
- A tap or a typed answer is a customer reply: the sequence stops and the next run answers it (section 5).

## 2. How every follow-up reads
- **From Austin, first person, written fresh from this thread.** Never paste a template word for word. The lines in section 3 show the rhythm; change the wording every time and pull in one real detail of their project ("the walnut cards", "your nautilus logo", "the 15 team cards").
- **15–60 words** before the contact line. Two to four short lines. Phone-test: could Austin have typed it between press checks?
- **No greeting** on thread touches (#1, #2, #4). The email wrapper already prints "Hi {first name}," plus the quote summary and the View Your Quote button. Don't paste quote links. (The Gmail touch #3 has no wrapper, so it carries its own greeting and one link: §3b.)
- **Every message asks something** that moves the job: their date, their pick, what's in the way, their budget.
- **Texture:** at most one " ... " and, now and then, one ":)". No exclamation marks except a one-word ack. No em dashes, no colon lead-ins, no bullets, no headers, no bold.
- **Never:** "just checking in", "circling back", "bumping this", "following up", "touch base", "I hope this finds you well", "don't hesitate", "Great question", "Good news", "elevate", "stunning", invented urgency, "prices go up", or a discount figure in an unprompted follow-up. Never China, vendor names, broker, markup, margin, "estimate". No AI mentions except the fine print.
- **Repeat nothing** from earlier messages on the thread (opener, link, sentence).
- **Contact line + sign-off + fine print, exactly** (thread touches):
```html
<p>Reply here or text me at <strong>(214) 702-8404</strong>.</p><p>-Austin</p><p><small>Assisted by AI</small></p>
```
  (This replaces the bulleted three-way contact block from §11.4. For tier A quotes, step 3 may add the booking link as one plain sentence: "Or grab 10 minutes with me: printpeppermint.com/book".)

## 3. The four touches (cadence unchanged: 12 h · 24 h · 3.5 d · 3.5 d after #3)
The variant codes stay the same so the due query and the `sent` notes keep working.

**#1 · ~12 h · thread · did it land + one question** (1A date · 1B which option · 1C anything to adjust). No feedback row on #1.
- "Did my quote come through okay? What date do you need these in hand?"
- "Did the quote land alright? Leaning toward the {{recommended_name}} or the {{alternative_name}}?"
- "Making sure this didn't get buried ... any questions on the {{project_phrase}}?"

**#2 · ~24 h · thread · one useful thing + the ask** (2A foil · 2B no foil)
One link or one physical fact that helps them decide, then the ask (section 1b).
- "Here's our foil swatch video so you can see how the {{foil_name}} moves in real light: [link]. If anything in the quote feels off, one tap below tells me what."
- "If it helps to feel the paper first, our $8 sample kit has the {{stock_name}} in it: [link]. And if the price or the specs aren't sitting right, tell me which."

**#3 · ~3.5 d · GMAIL from info@ (§3b) · the "I'd love to do this one" note** (3A and 3B both become this; a case study link may ride along as one line only if it's a close match)
The heart of Austin's ask. Warm, direct, and it always asks for the max budget. Because it arrives as a personal email from a real inbox, it is the one most likely to be seen by someone whose notification emails went to spam, so it also gently asks whether to keep the quote open.
- "Would really love to do this one with you ... I think it's a great fit for us. What's in the way? If it's budget, what's your max? I can build the specs to fit."
- "I'd love to print the {{project_phrase}} for you. If something's holding you back, price, the specs or the timing, tell me which. Give me a max budget and I'll work backwards from it."
- "I think we'd do a great job on these. What would it take to get this over the line? We can do something nice at $200, $500 or $1,000 ... what number works for you?"
- Tier A (charter §7): add "Or grab 10 minutes with me: printpeppermint.com/book".
- If they gave a date that's now tight, say so in one line instead of asking about timing ("Your {{their_date}} is getting tight for this build, so if it's still the plan, I'd lock the proof in this week.").

**#4 · 3.5 d after #3 · thread · the kind close-out** (variant 4)
- "Shall I close this one out or are you still interested? No hard feelings either way ... and if it was the price, tell me your max and I'll see what I can build for it."
- "Should I keep this open for you or close it out? If something about the quote didn't sit right, one tap below tells me what. I'd really like to know."

## 3b. Touch #3 by Gmail (v3.2, Austin 2026-10-08)
Why: some site notification emails land in junk. After two unanswered thread touches, #3 switches channel to a plain personal email from the info@printpeppermint.com Gmail inbox, the same path the Quote Inbox Cleanup uses for its first touch. #4 goes back to the quote thread, so the customer has now heard from us both ways.

**Send:** Composio `GMAIL_SEND_EMAIL` from info@printpeppermint.com to the quote's `email` (never CCs from the form unless they were on the thread). One send at a time, never in a burst; if a run has several #3s due, wait a random 60–240 s between them.

**Subject:** short and human, naming their project, with the quote number in parentheses so a reply threads onto the quote. Vary the wording. Examples: "Your walnut cards (QR-2026-1314)", "Those letterpress invites (QR-2026-1322)", "Quick one on your foil cards (QR-2026-1315)". Never "Follow-up", "Reminder" or "Re:".

**Body (plain text only: no HTML, no images, no tracking, no attachments):**
- "Hi {first name}," (first name only, properly capitalised; "Hi there," if unclear).
- The #3 message from §3, 30–70 words, in the §2 voice.
- One plain line with their quote link, e.g. "Your quote is here whenever you want another look: {quote_url}". Use the customer quote link the platform's own quote emails use (from the last quote email on the thread or the quote's customer URL). One link only; no booking link unless tier A, and then it replaces the quote-link line rather than adding a second link.
- Sign-off, exactly as plain text:
```
Reply here or text me at (214) 702-8404.
-Austin

Assisted by AI
```

**Record (same as every send, so the due query keeps working):**
- Internal note on the quote: `🤖 Follow-up #3 sent · msg=gmail:<gmail_message_id> · thread=gmail:<gmail_thread_id> · variant=3G · tz=<tz or unknown>`. The `#3 sent` prefix is what `due_followups.sql` reads; `msg=gmail:` doesn't match the uuid pattern, so `bot_msg_ids` and the staff-message stop are unaffected.
- No `quote_messages` customer row is written for the email itself (it never went through the composer). That's expected.

**Replies:**
- A reply to the Gmail usually lands on the quote thread via the QR number in the subject. Then STOP 1 fires and section 5 answers it as usual.
- **Before sending #4,** check the Gmail thread from the #3 note (`GMAIL_FETCH_MESSAGE_BY_THREAD_ID`). Any message not from info@ = a customer reply that may not have reached the quote: don't send #4, post it on the quote as an internal note `🤖 Follow-up: customer replied by Gmail · <gist>` and answer per section 5, in the same Gmail thread if it never threaded onto the quote.
- Bounce (mailer-daemon in the thread or inbox for that address): note `🤖 Follow-up: STOP · Gmail #3 bounced`, add the address to `suppressed_emails`, no #4.

**Fallback:** if the Gmail send fails (Composio not connected, auth error, quota), send #3 on the quote thread as before and note `🤖 Follow-up #3 sent · msg=<uuid> · variant=3 · channel=thread (gmail failed: <reason>)`. Never skip #3 because Gmail is down.

**Scope:** only the live sequence (quotes quoted on/after 2026-09-30). The Quote Inbox Cleanup keeps its own Gmail track for older quotes; the two never overlap (different scopes, and the cleanup skips anything touched in 14 days).

## 3c. When a human takes a quote thread (Bailey, Francis, Austin)
- **Default: post in the quote's Conversation composer.** It emails the customer, shows in their portal, keeps the record, and the customer's reply lands back on the same thread. It also **stops the follow-up sequence on that quote** (STOP 2): the thread is now the human's (one-voice protocol) until they post `🤖 Follow-up: RESUME` or hand it back with a `🤝 Handoff →` note.
- **To keep the agent nudging, don't post; leave an internal note** with what you want it to know ("she said budget is tight, lead with the 250 tier"). Internal notes never stop the sequence.
- **Want a nudge to go as a direct Gmail email instead** (deliverability, or a key lead gone quiet): leave the internal note `🤖 Follow-up: GMAIL-ASK · <what to say, in a line>`. The next hourly Quote Autopilot run sends it per §3b (from info@, Austin's voice and sign-off, your gist), records it as the next touch number, and confirms with `🤖 Follow-up: GMAIL-ASK done · msg=gmail:<id>`. One GMAIL-ASK per quote per 72 h.
- **Texting a customer:** only customers who have texted the 214 number can be texted back for now (Google Voice limit). Use the ticket's "Send text" once GV-RELAY-1 is live (Austin's 3-minute Apps Script step is still open). Twilio texting for everyone comes later (PHONE-1).

## 4. Acks (§11.7 classes keep their logic; only the words change)
- **Close (they passed):** "No worries, thanks for letting me know. If you don't mind me asking, was it the price, the specs or something else? Helps me get better. Hope we get to work together on the next one." Then close per §11.7 and log the lost reason. (`feedback_ask` on, after BUDGET-ASK-1.)
- **Keep open:** "Sounds good, I'll keep it open[ and check back around {{their_date}}]. Whenever you're ready, the View Your Quote button below is all set."
- **Went with someone else:** "No worries at all. Mind sharing what they quoted and the specs? I'm always happy to meet or beat on an apples-to-apples build, and if not, it helps me get better."
- If the reply came by Gmail and never threaded onto the quote, ack in the same Gmail thread (plain text, same sign-off), and drop the "View Your Quote button below" phrasing for "your quote link above".

## 5. When they tell us what's in the way (ENGAGED replies and one-tap takes)
Answer in the same run, as Austin, short. Record the blocker on the quote: internal note `🤖 Follow-up: objection=<price|specs|confusing|look|timing|samples|approval|elsewhere|other> · budget=<$X or none> · reply=<msg id> · <their words, ≤ 60 chars>`. Once BUDGET-ASK-1 is live, the one-tap take arrives as a customer message (source `feedback`) with the reasons and the budget, and the budget is already in `quote_requests.customer_max_budget_cents`. The weekly pricing calibration reads all of these.

**Price / over budget.** Austin is OK with a little less profit to win an engaged customer.
1. No number yet? Ask for it: "What's your max budget? I can build the specs to fit."
2. **With a number, work backwards (override 2026-10-07 §3):** target landed = budget ÷ customer-read markup; pick the build from the cost book that lands under it; keep the star of the show and cut in this order: quantity → thickness → second foil or side → edges → emboss/deboss → stock → process (specialty → raised foil / Quick Ship). This works for every product, not just cards.
3. Requote in alternatives mode: a new recommended option "Built for your $X", the original kept, a fresh render. One plain line per change with what it saved ("32pt instead of 48pt, saves $90").
4. You may also bring the price down **to the category floor** (`agent_settings.markup_floors`, default 2.5× landed, plus the $300 gross-profit floor; public ladder prices exempt), using one closing discount within the customer-read ceiling (casebook rule 14b) or a lower markup. Tie it to a yes where it fits: "I can do $X if we lock it in this week." One discount, never stacked.
5. Nothing worth making fits? Say so kindly and show the closest honest build. Only a deal that closes **below** the floor is an Ask to Austin (Needs you, your pick + default), never a MAYDAY.
6. A budget above our price is never a reason to raise it.

**Specs, materials or print method not what they meant.** Re-read the brief and files, ask the one thing you need ("more like your mockup, or simpler?"), requote with what changed in one line each.

**Confusing / have questions.** A plain three-line recap of the build (what it's printed on, how, what it costs), a glossary word where it helps, and 10 minutes on the phone.

**Not what they pictured.** One question about the look; a new render.

**Timing.** Get the real in-hand date ("what's the absolute point-of-no-return date?"), work backwards, and say honestly what's possible. Offer the Quick Ship line when the specialty build can't make it, and upgrade shipping on our side when it protects a date (allowed, log it). Never guarantee a date.

**Want to see or feel it first.** The $8 sample kit, the foil video, the paper library (policy: no one-off samples or press proofs).

**Still deciding / boss hasn't decided.** Offer one pick with the reason, or a one-line summary they can forward. Soften the next touch; no extra message.

**Went elsewhere.** The ack in section 4. Never argue.

## 6. The native engine
`quote_followup_templates` and `quote_followup_settings.contact_block_html` were rewritten to match v3 on 2026-10-06, so the in-app engine speaks the same way when Austin switches `followups_owner` to native. BUDGET-ASK-1 adds the one-tap row to its #2–#4 automatically. Those rows are a fallback; the autopilot still writes each message fresh.

**Gmail #3 in the native engine (not built):** the app's own mail goes through Resend, not Gmail, so before `followups_owner` flips to native, touch #3 needs a server-side Gmail path. Proposed: a small Apps Script web app running as info@ (same pattern as the GV text relay, `claude/comms-hub/gv-relay-apps-script.gs`) that the follow-up engine POSTs `{to, subject, text}` to, with a shared secret; zero tokens per send. Until that exists, the native engine must not take over #3 (keep `followups_owner` on the autopilot, or have the native engine skip #3 for the autopilot to send).

## 7. Change log
- 2026-10-08 (Cowork, Austin + Bailey's question): v3.2. Touch #3 goes as a plain personal Gmail email from info@ (§3b) for deliverability; #4 stays on the thread and first checks the Gmail thread for a reply. New §3c for humans on a quote thread: composer by default (stops the sequence), internal notes to steer, `GMAIL-ASK` to have the autopilot send a direct email. Native engine needs a Gmail relay before it can own #3.
- 2026-10-07 (Cowork, Austin): v3.1. Nudges ask what's in the way with a one-tap row (BUDGET-ASK-1) or one line in words; the max budget is asked on #3, #4 and the close ack; work backwards from the budget to a "Built for your $X" option for any product; objection codes widened (specs, confusing, look, samples, elsewhere) plus `budget=`.
- 2026-10-06 (Cowork, Austin): v3. Opportunity mindset, 15–60 words, step 3 becomes "what's in the way", one-line contact block, objection notes, price flex down to the category floor for engaged customers.
