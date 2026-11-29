# Quote Inbox Cleanup: playbook (v2, 2026-10-03)

**KILL SWITCH — STATUS: PAUSED**
(Change this to `STATUS: ACTIVE` to resume sends. A run that reads PAUSED syncs outcomes only: step 1, then the report.)
- Paused 2026-10-07 ~15:15 New York by the cleanup's 15:00 run, applying the default of Ask `acd27985` (no answer by its 17:00 UTC deadline). The 7-day window reached 31 sends with 4 hard bounces (12.9%), which trips the §6 3% test. All 4 were dead or mistyped addresses on old data (5.4.1 ×2, 5.2.1, 5.1.1); no 5.7.x blocks, no spam complaints, no Gmail limit errors. Resume when Austin answers the Ask (or flips this back), and write his bounce rule into §6.

Owner: Austin. Kicked off 2026-10-03 (kickoff: `claude/quote-cleanup/00-kickoff.md`).

**Austin's decisions on 2026-10-03:**
- Fully auto from the first send, with no staging.
- For now, people reply with one word (Yes / Later / Close). Buttons come later (`02-lovable-prompt-cleanup-buttons.md`).
- **v2: Gmail goes FIRST.** The first touch is a plain personal email from the info@ Gmail inbox. Most of these people got 10–14 quote-system follow-ups with no answer. Austin: "10 to 14 follow-ups are zero if they're hitting the spam box". The quote-thread message becomes the backup second touch.
- **Send like a human.** Small batches spread through the day, one at a time with gaps, so Gmail sees normal personal mailing. This matters most for the 84 who never got pricing.
- **No AI line on Gmail emails.** Austin: "it's not a requirement… psychologically it's better when they think it's humans, and it is human, based on Austin's requests and style". The quote-thread touch carries the global fine print "Assisted by AI" (Austin 2026-10-03), which the Ops Bus policy (`agent_settings.required_fine_print`) requires.

## 0. IDs and tools
- **Voice (2026-10-03):** Load `austin-brand-voice` before writing any customer message. (Until v2 of the skill is saved, read `claude/voice/austin-voice-card.md` instead.)
- **DB:** Lovable `query_database`, project `29d6005c-819c-4a6e-8805-422ccd239572`.
- **Austin's user id** (sender for notes and commands): `1577f4c6-99f0-48e0-8e20-91d52406a2da`.
- **Tracker:** table `quote_cleanup_contacts`, one row per person.
  - Columns: `state`, `bucket`, `primary_quote_id/number`, `quote_ids[]`, `phone`, `gmail_at`, `gmail_subject`, `gmail_message_id`, `gmail_thread_id`, `thread_at`, `thread_command_id`, `thread_message_id`, `thread_email_id`, `outcome`, `lost_reason`, `notes`.
  - **States:** `pending` → `claimed` → `gmail_sent` → `thread_sent` → one of `yes`, `keep_later`, `no`, `closed_silent`, `bounced`, `skipped`, `held`.
  - **Snapshot from 2026-10-03:** 441 pending people.
    - **A** = quoted, ~357 people.
    - **C** = never got tiers, 84 people.
    - **D** = 10 negotiating/approved, `state='held'`. Never message D; they're listed for Austin.
    - **O** = 16 added 2026-10-03: customers who bought only our sample kit since the quote, or who ordered since but on what looks like a separate project. **Follow the `copy:` instruction in their `notes`.** Sample-kit buyers: mention the samples warmly. Separate-project ones: "I still have this quote open in your account. Still interested, or can I close it out?" and thank them for the order. Their recent order does NOT make them a stop-check skip.
    - 127 have a phone number, kept for a later SMS step.
  - **Bulk cleanup 2026-10-03:** archived 180 already-dead quotes (closed/declined/expired) and closed + archived 20 quotes superseded by a later real order (`lost_reason='Other: superseded by order PP-…'`).
  - **Already excluded:** anyone with an order since (except bucket O); invoices; staff and vendor accounts; suppressed emails; anyone active in the last 14 days; anyone with a `🤖 Follow-up` note in the last 21 days; quotes created on or after 2026-09-16 (the Quote Autopilot owns those); test data.
- **Gmail:** Composio, account info@printpeppermint.com.
  - Send with `GMAIL_SEND_EMAIL` (`is_html=false`) and store `id` and `threadId`.
  - Read threads with `GMAIL_FETCH_MESSAGE_BY_THREAD_ID`.
  - Answer with `GMAIL_REPLY_TO_THREAD`.
- **Quote thread:** insert into `agent_commands`:
  - fields: `action='thread.post'`, `quote_id`, `acting_user_id`=Austin, `agent_name='quote-cleanup'`, `idempotency_key='cleanup:thread:<QR>'`, `payload={"internal":false,"message":"<html>"}`;
  - the ops worker emails it through `send-quote-message`. The wrapper adds "Hi {first name},", a quote summary and a View Your Quote button;
  - it needs the fine print `<p><small>Assisted by AI</small></p>`, or the policy blocks it;
  - banned terms: China, Hank, CLF, 4over, broker, markup, margin, estimate;
  - dry-run tested on 2026-10-03.
- **Quote page link:** `https://www.printpeppermint.com/quote/<quote id>`.

## 1. Every run, first: sync outcomes
Check every contact in `gmail_sent`, `thread_sent`, `yes`, `keep_later`, `no` or `closed_silent` touched in the last 60 days. Look across all its `quote_ids`, including archived ones.

- **Gmail reply** (`GMAIL_FETCH_MESSAGE_BY_THREAD_ID` on `gmail_thread_id`; any message not from info@):
  - **On the quote thread already:** the inbox usually threads replies onto the quote using the QR number in the subject. If a customer message on the quote came after the reply, the hourly Quote Autopilot owns the answer; just sync the state.
  - **Not on the quote thread after 2 h, or nobody answered it for more than 4 h:** answer **in the same Gmail thread** following Quote Autopilot playbook 11.7.
    - Close → close ack + close the quote.
    - Later → keep-open ack.
    - Yes, or a question → answer as Austin: refresh timing and point them to the quote link. MAYDAY rules apply.
    - Then add the internal note `🤖 Cleanup: customer replied by Gmail — <gist> · answered in Gmail` on the primary quote.
  - **Duplicate created:** if the reply also created a new support ticket or a new quote, solve the ticket or archive the duplicate quote with a note pointing at the original QR number.
- **Ordered:** an order since `gmail_at` → `state='yes'`, `outcome='ordered'`.
- **Closed:** the primary quote is `closed` (by the autopilot or by you) → `state='no'`.
  - Close the sibling quotes with the same `lost_reason`.
  - Archive every quote in `quote_ids` (`archived_at=now()`, `archived_by`=Austin).
- **Keep open:** a keep-open ack sent (`🤖 Follow-up: RESOLVED · keep open`, or your Gmail ack) → `state='keep_later'`.
- **Engaged:** a customer reply answered with no close → `state='yes'`, `outcome='engaged'`.
- **Late reply on a quote this cleanup closed:** reopen it.
  - Set `status='quoted'` and clear `closed_at/closed_reason/lost_reason/lost_at/archived_at/archived_by`.
  - Add the internal note `🤖 Cleanup: reopened — customer replied`.
  - Set `state='yes'`.
- **Bounced:** a Gmail bounce (mailer-daemon in the thread or inbox for that address), or `suppressed_emails` has the address → `state='bounced'`.
  - No more touches.
  - Close and archive with `lost_reason='Other: email bounced (inbox cleanup)'`.
- **Quote-thread reply:** customer replies on the quote thread go to the hourly autopilot (section 1b of its playbook). Step in only if one has gone unanswered for more than 6 h, using the same 11.7 rules, through `thread.post`.

## 2. Send like a human (applies to every send in steps 3 and 4)
- **Runs:** 4 per weekday (about 09:00, 11:00, 13:00, 15:00 New York). At most **8 sends a run**, across Gmail and quote-thread touches combined.
- **Spacing:** one send at a time, with a random 60–240 s wait between sends (`sleep`). Never send in bursts.
- **Local time:** skip a contact for this run when their `customer_timezone` is known and their local time is outside 08:30–18:00. Unknown timezones are treated as US.
- **Day one ramp:** Monday 2026-10-05 is limited to 12 Gmail sends in total. After that, up to ~30 a day.
- **Variety:** every email is written fresh. No two emails in a day share a subject pattern or an opening sentence, and lengths vary.

## 3. Gmail first touch (new contacts)
Pick `state='pending'` by oldest `quote_created_at` first, buckets A and C mixed.

Per contact:
1. **Live stop checks** (for bucket O, ignore orders placed before the snapshot): an order, any activity in the last 14 days, a newer quote, suppressed, a `🤖 Follow-up` note in the last 21 days, or the status has changed. Any hit → `state='skipped'` with the reason in `notes`.
2. **Claim:** `state='claimed'`.
3. **Read** the request (`title`, `description`, `project_type`, `quantity`, `specs`), the options and tiers, and **every** public message on the thread. Note:
   - how many of our follow-ups went unanswered;
   - whether we ever sent pricing;
   - whether they ever wrote to us, and what they said.
4. **Write and send** (copy rules below) with `GMAIL_SEND_EMAIL` from info@printpeppermint.com.
5. **Record:**
   - tracker: `gmail_at`, `gmail_subject`, `gmail_message_id`, `gmail_thread_id`, `state='gmail_sent'`;
   - the internal note on the primary quote: `🤖 Follow-up #4 sent · msg=gmail:<gmail_message_id> · variant=CLEANUP-GMAIL · tz=<tz or unknown>`. The `#4 sent` prefix makes the Quote Autopilot classify a reply as a close-out answer (11.7);
   - `update quote_requests set reminder_count=greatest(reminder_count,4)` on all its quotes;
   - on each sibling quote: `🤖 Cleanup: covered by Gmail to <email> on <primary QR>`.

### Gmail copy rules
- **Format:** plain text, 40–90 words, from Austin, first person. Warm, plain, no exclamation marks. It should read like Austin typed it between calls.
- **Subject:** short and human, naming their project, with the QR number in parentheses so a reply threads onto the quote. Examples: "Your Virtue cards (QR-2026-0030)", "Those cotton postcards (QR-2026-0041)", "Quick question on your luxury cards (QR-2026-0043)". Vary the wording.
- **Body:**
  - "Hi {first name},". Use their first name only, properly capitalised. If the name is unclear, use "Hi there,".
  - One sentence placing it: their actual project in plain words (stock, finish, size, quantity, month).
  - **Bucket A (has pricing):** "I'm tidying up my open quotes and yours is still sitting here." If they had 3 or more unanswered follow-ups, a light honest line: "I've sent a few notes through our quote system, but I'm not sure they ever reached you."
  - **Bucket C (never got pricing):** "I never got to finish pricing this. I think my questions may have gone to your spam folder." Offer to finish it now. Never "can I close it?" first.
  - **We dropped it** (they wrote last, or we never answered): one line, "this slipped on my side, sorry about that".
  - **The ask, in one line:** "Still interested, want me to keep it open for later, or should I close it out? A one-word reply is perfect."
  - Buckets A and O only: the quote link on its own line.
  - Sign-off: "Thanks," / "Austin" / "Print Peppermint" / "(214) 702-8404".
- **Never:** an AI line, a new price, a discount, urgency, banned terms, HTML, images, or more than one link.

## 4. Quote-thread backup touch (touch 2)
- **Eligible:** `state='gmail_sent'`, `gmail_at <= now() - interval '4 days'`, no reply on any channel, not bounced.
- **Before each send,** re-check: no order, no reply, not suppressed.
- **Message:** 50–90 words, written fresh, and different from the Gmail.
  - Open with "Following up on the email I sent on {weekday}, in case it got buried."
  - Then a different angle than the Gmail: their project, plus the three choices as short lines: **Yes**, still interested (I'll refresh it with current timing) / **Later**, keep it open for now / **Close**, it's handled.
  - Finish: "Either answer is completely fine." / "Austin", then the required fine print line.
  - No greeting; the wrapper adds it.
- **Send:** insert the `thread.post` command and poll until it's `done`.
  - `blocked_by_policy` → fix the lint and retry once. If it's still blocked → `state='held'`.
  - Check that `email_message_id` is not null (re-check after 60 s).
- **Record:**
  - tracker: `thread_at`, `thread_command_id`, `thread_message_id`, `thread_email_id`, `state='thread_sent'`;
  - the internal note: `🤖 Cleanup: quote-thread touch sent · msg=<message_id>`.

## 5. Silence close
- **Eligible:** `state='thread_sent'` and `thread_at <= now() - interval '7 days'`, with no reply on any channel. Also `gmail_sent` more than 11 days old where the thread touch was impossible.
- **Action:** close every quote in `quote_ids` that's still `quoted`/`new`:
  ```sql
  update quote_requests set status='closed', closed_at=now(), closed_reason='Inbox cleanup: no reply',
    lost_reason='Customer unresponsive (inbox cleanup)', lost_at=now(),
    archived_at=now(), archived_by='1577f4c6-99f0-48e0-8e20-91d52406a2da'
  where id = any(:quote_ids) and status in ('quoted','new');
  ```
- **Record:** the internal note `🤖 Cleanup: closed — no reply after Gmail + quote-thread touches`, and `state='closed_silent'`.
- **Never** `expired`. Step 1 reopens the quote if they ever reply.

## 6. Safety stops (check at the start of every run)
- **Pause sends:** more than 3% of the last 7 days' sends bounced, **or** any spam complaint, **or** Gmail returns a rate-limit or sending-limit error.
  - Send nothing new this run.
  - Push `Quote cleanup paused: <reason>`, and write it at the top of `03-status.md`.
  - **Small-sample reading (agent, 2026-10-05 09:20 NY run; pending Austin's OK):** a percentage means nothing on a handful of sends. The first run sent 4 and 1 hard-bounced (joe@womankindhealth.com, 550 5.4.1 "recipient rejected", a dead mailbox on old March data), which reads as 25% and would freeze the whole cleanup for 7 days. So: apply the 3% test only once the 7-day window has 30+ sends. Below that, pause on **2+ hard bounces in one day**, or on **any** block that points at us rather than the address (5.7.x policy/spam/reputation rejections, "message rejected as spam", a Gmail sending-limit error). Plain dead-address bounces (5.1.1 / 5.4.1 / "address not found") are just `state='bounced'`.
  - **2026-10-07 15:00 NY run:** the window reached 31 sends / 4 dead-address bounces (12.9%), so the 3% test tripped. Ask `acd27985` (pick: count only bounces that point at us for the 3% test; pause on dead-address bounces only above 10%) went unanswered by its deadline, so its default (pause) was applied and the kill switch above was set to PAUSED.
- **Angry or complaining reply:** MAYDAY per the Quote Autopilot playbook section 8.
- **Duplicates:** never send twice to the same person in one day, and never on the same day as another Peppermint message to them.

## 7. Report
- **Status doc:** overwrite `claude/quote-cleanup/03-status.md` **only on the last run of the day** (the ~15:00 New York run), or on a pause or MAYDAY. Include counts by state, today's sends, replies (Yes / Later / Close with names and QR numbers), bounces, holds, and the D list. Don't create a doc per run.
- **Push** only when there are replies, a MAYDAY or a pause: `Quote cleanup: sent N today, replies: Y yes / L later / C close, closed silent S, left P.`
- **Quiet runs** end with one line and no push.

## 8. Later upgrades
- **Buttons:** when `02-lovable-prompt-cleanup-buttons.md` is built and published, add the three signed links to the quote-thread touch (not to Gmail; Gmail stays plain).
- **SMS:** 127 contacts have phone numbers. Once the WhatsApp / SMS hub can send, a one-line text becomes the third touch for bucket A customers above about $500 who didn't answer either email.
- **Voice model:** built 2026-10-03 as `austin-brand-voice` v2 (Voice Card: `claude/voice/austin-voice-card.md`). See section 0.
