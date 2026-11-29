# One Voice protocol: one owner per customer, one house voice, lateral talk between teams

Owner: Austin. Written 2026-10-03 (Cowork) after QR-2026-1286, where Mac @ Bear Six got three messages in 98 seconds from two different agents with two different prices. Updated 2026-10-05 with the house-voice rule (§1b) and the live chat cover mode. Updated 2026-10-14 with the Quote Closer lane.

> Austin, 2026-10-03: "Please coordinate the agent teams. If there are multiple teams that got set up because I started multiple chats, that's your job to coordinate using the Claude context folder or however you can do it. Just because I give a command doesn't mean a new team has to be spun up if there's already one who's kind of halfway doing it. If it is a special one-off task, then yes, you all need to have lateral communication between your agents and agent teams. Otherwise, we're going to annoy our customers with eight different bots coming at them."

**Who reads this:** every scheduled task that can message a customer, and every Cowork chat in this project before it messages a customer, posts on a quote or order, or creates a new scheduled task. Linked from the top of `claude/agent-ops/standing-overrides.md`.

## 1. The rule: one voice per customer
A customer hears from **one** of us per conversation turn. Before any customer-facing message (email, quote thread, order thread, SMS, WhatsApp, Gmail), you must be the thread's owner. If you're not, hand off; don't send.

## 1b. One house voice, every role (Austin, 2026-10-05)
> "It should be across the site, anytime there are agents replying on behalf of me or anyone representing any role on the team, whether they're a prepress engineer, creative designer, order processor, accounts receivable, whatever."

Before writing anything a customer, vendor or the public reads:
- load the skill `austin-brand-voice` (Voice Card first);
- use your role's register in `claude/voice/voice-by-role.md`;
- never sign as a real teammate. Agent-written thread messages keep the thread's Austin sign-off; system emails sign "Print Peppermint".

Inside the app the same card is enforced in code: the shared voice module, `voiceFor(role, channel)` and the voice gate (VOICE-3).

## 2. Lanes: who owns what (default owners)

| Lane | Owner | Covers |
|---|---|---|
| Quotes before the first quote | **Quote Autopilot / Estimating Department** (Opus, hourly at :24) | new quotes, intake, the first quote, customer replies before `quoted_at` is set; requotes, rerenders, new specs and vendor prices handed over by the Closer |
| Quotes after the first quote, before payment (2026-10-14) | **Quote Closer** (Sonnet, hourly at :09) | follow-ups #1–#4 (incl. the Gmail touch), every customer reply, objections, price step-downs (≥ 2.0×), free sample kits, call/text requests, revival nudges, keep-open and close acks. Hands requotes/renders/spec changes and deals > $1,000 or tier A to the Autopilot |
| Paid orders | **Orders Autopilot / Prepress Desk** (hourly at :54) | proofs, proof nudges, the Pause, Pantone photos, production and shipping updates |
| Old open quotes (bucket list only) | **Quote Inbox Cleanup** (weekdays) | only the quotes in `quote_cleanup_contacts`; skips any quote touched by anyone in the last 14 days |
| Money owed on invoices | **Finance** (AR tasks such as Royal Lahaina) | invoice reminders by Gmail to the billing contact only |
| Vendors | **Vendor Desk / RFQ listeners** | vendors only, never customers |
| Website live chat (bottom-right widget) | **Humans first (Austin, Bailey, Francis); the Concierge "Print Peppermint · AI assistant" covers** (in-app engine). Cover mode (LC-6, sent 2026-10-05): the AI answers only when no staff is on the desk or a chat sits unanswered past the grace time, and hands back with "Handled while you were away". | the chat channel only. Quote changes → handoff to Estimating; proof work → handoff to Prepress Desk; vendor stops only via the vendor portal after staff approval. Leaves internal `🤖 Live chat:` mirror notes on threads, never customer-visible posts there |
| Instagram (@printpeppermint) | **Instagram channel manager** (scheduled) | captions and comment replies on our own posts only |
| Read-only / internal | Order Concierge (shadow), Conversations sync, morning sweep, Monday list, consult prep, command-center board | never message customers |

A Cowork chat or a one-off watcher is **not** a lane. It works *through* the lane owner (section 4) unless it holds the thread (section 3).

## 3. Holding a thread (claim before you speak)
Until the DB guard (COORD-1, section 6) ships, the claim is an internal note. Before any customer-facing send:

1. **Check** (one query). Replace `<type>` with `quote`/`order` and the id:
```sql
-- quotes (for orders use order_messages / order_id)
select
  (select m.message from quote_messages m where m.quote_id = '<id>' and m.is_internal
     and m.message like '🤖 Thread hold:%' and m.created_at > now() - interval '45 minutes'
   order by m.created_at desc limit 1) as live_hold,
  (select max(created_at) from quote_messages m where m.quote_id = '<id>' and not m.is_internal
     and coalesce(m.source,'') <> 'system'
     and (m.sender_id is null or m.sender_id not in (select user_id from user_roles where role in ('admin','order_processor','designer','owner')))) as last_customer_msg,
  (select max(created_at) from quote_messages m where m.quote_id = '<id>' and not m.is_internal
     and m.sender_id in (select user_id from user_roles where role in ('admin','order_processor','designer','owner'))) as last_outbound,
  (select string_agg(coalesce(payload->>'actor', agent_name) || ' ' || action || ' ' || to_char(created_at,'HH24:MI'), '; ')
     from agent_commands where quote_id = '<id>' and created_at > now() - interval '6 hours'
       and action in ('quote.send','quote.resend','thread.post','order.post_message','proof.upload')
       and coalesce(payload->>'internal','false') <> 'true') as recent_agent_sends;
```
2. **Stop** if any of these is true (hand off instead, section 4):
   - `live_hold` exists and isn't yours;
   - `last_outbound` is newer than `last_customer_msg` and less than 6 hours old, from someone else (the customer has already been answered and hasn't written back);
   - an `🤖 Autopilot reply: working · reply=<id>` claim exists for the customer's latest message;
   - a person (Austin, Francis, Tom, Bailey) replied after the customer's latest message.
3. **Hold it:** insert `🤖 Thread hold: <holder> · <purpose> · until <HH:MM UTC>` (max 45 min) as an internal note, as Austin (`1577f4c6-99f0-48e0-8e20-91d52406a2da`, source `system`). Holder names: `quote-autopilot`, `quote-closer`, `orders-autopilot`, `cleanup`, `finance`, `cowork:<short topic>`, `task:<scheduled-task name>`.
4. **Re-check** right before the send (a race is possible), then send through the Ops Bus with `payload.actor` = your holder name, so the console shows who spoke.
5. **Release:** `🤖 Thread hold: released · <holder> · <one-line what you sent>`.

The hourly autopilots also honour these holds: a thread held by someone else is skipped in that run and picked up next run if still unanswered.

## 4. Handing off (lateral communication)
- **To a lane owner** (most cases): post an internal note on the quote/order starting `🤝 Handoff → <owner>:` with what you know (decision, price, promised date, what not to repeat), and insert an `agent_inbox_notes` row (`to_agent` = `quote-autopilot` / `quote-closer` / `orders-autopilot` / `all`, with `quote_id`/`order_id`). All three lane owners read their inbox at the start of every run and act on it with Austin's authority.
- **To a live chat:** if `ListAgents` shows another Claude session working the same thing, `SendMessage` it. Otherwise leave the handoff note; the next run picks it up.
- **To Austin:** the Ask card (charter §4). Never ask him to referee two agents; resolve it between you, and tell him once in your report.

## 5. Before spinning up anything new (no duplicate teams)
When Austin asks for something, first look for a team already on it:
1. `list_triggers` (scheduled tasks) and the team registry below;
2. the project's status docs (`claude/<area>/00-status.md`), `claude/command-center/ACTIVE-BOARD.md`, and `agent_inbox_notes`.

If one exists, **extend it** (update its scheduled task prompt or post an inbox note) instead of creating another. Create a new scheduled task only for a genuinely one-off job, and then:
- make it **read-only toward customers** by default (internal notes + push to Austin), or route its sends through the lane owner by handoff;
- if it truly must send itself (e.g. a timed send Austin asked for), it holds the thread per section 3 and loads the voice per §1b;
- add it to the registry below the same session.

## 6. Hard guard (COORD-1, needs Austin's go)
Prompt drafted at `claude/agent-ops/lovable-prompt-COORD-1-one-voice-guard.md`: a `agent_thread_leases` table, `agent_lease_acquire/release`, and a BEFORE INSERT guard on `agent_commands` that parks any customer-facing command as `blocked_by_policy` when (1) another holder has the thread, (2) a different agent already messaged that customer since their last message (6 h window), or (3) a person on the team already replied. Override: `payload.coordination_ack` with a reason. Once it ships, the note-based holds in section 3 become leases, and this doc gets updated.

## 7. Team registry (customer-touching scheduled tasks, updated 2026-10-14)

| Task | Lane | May message customers? | Coordination status | Voice (§1b) |
|---|---|---|---|---|
| Quote Autopilot (`trig_01DVsFHELVtc8dbeVP5i6d2f`, Opus, hourly :24) | Quotes up to the first quote + handed-over requotes | Yes, owner | reads standing overrides → this protocol; gate ignores quoted quotes except `closer_handoffs` | prompt + playbook §6 |
| Quote Closer (`trig_01BG74MJbN16jCC3MAoqT2FH`, Sonnet, hourly :09, created 2026-10-14) | Quotes after the first quote: follow-ups #1–#4 + all replies | Yes, owner | holds threads as `quote-closer`; reads override-2026-10-14 + closing playbook | austin-brand-voice + voice-by-role "Estimator / closer" |
| Orders Autopilot (`trig_01NPTHSuL3znJ92A2BoCcjaw`, hourly :54) | Orders | Yes, owner | reads standing overrides → this protocol | prompt + playbook §0 |
| Quote Inbox Cleanup (`trig_01Wu3JWJFdZHzLCM78x26Nv6`) | Old quotes | Yes, own list only | must skip threads touched in 14 days or held | prompt + playbook §0 |
| Instagram publisher + comment replies (`trig_015uBJTnKu9arT9ggWSUtqKu`), Instagram weekly production (`trig_01UouY4sXCGywqWy2mgCNUDb`) | Instagram | public posts and comment replies on our own posts | own channel | prompt (2026-10-05) |
| Follow-up drafter (`trig_01MVix64JHebGHBzzDUygYMs`, weekdays 08:22 Berlin) | duplicates the Closer | stages drafts | **paused 2026-10-03 21:00 UTC** (re-enable in scheduled tasks if ever wanted) | n/a |
| DATO QR-1257 watcher, Romell QR-1258 check-in | duplicates Quote Autopilot | no (handoff only) | prompts updated 2026-10-03 21:12 UTC; to be retired (standing overrides 2026-10-05) | n/a |
| Shannon Hahn QR-1204 watcher (`trig_0157xhXDJMZjLaCCRsMHrRnB`, hourly :05) | overlaps Orders Autopilot | sends the post-payment proof | Orders Autopilot told by inbox note to skip the first proof on this order | prompt |
| Misha / Luminar check (`trig_01RoB8X3ckpdpMpYgen1KE3u`) | Orders (PP-0537, SMS) | holding text only | holds the thread for the text | via skill |
| Royal Lahaina AR (`trig_01BRUX7pxACLkJRunFCGxUbT`) | Finance | billing nudge by Gmail | finance lane; checks for a newer staff email first | AR register in `voice-by-role.md` (prompt is device-bound, not edited) |
| Vendor RFQ listeners (NFC/metal/wood; Rent-a-Trainer pens) | Vendors | vendors only | — | their prompts already set the vendor tone (short, warm, direct, signed Austin) |
| Polemarchoi QR-1027 payment watch, Shanice QR-1190 watch | — | No (read-only) | fine | n/a |
[line removed: personal]

## 8. Change log
- 2026-10-14 (Cowork, ads/closing chat): Austin: "The first one can be Opus, the rest can be Sonnet." Quotes lane split: Autopilot (Opus) up to the first quote, new Quote Closer (Sonnet, :09) after it. Holder name `quote-closer` added. Canonical: `claude/agent-ops/override-2026-10-14-followups-sonnet-and-floor.md`.
- 2026-10-05 (Cowork, voice chat): added §1b (house voice for every role, `claude/voice/voice-by-role.md`). Updated the live chat lane (humans first, AI covers; LC-6). Added the Instagram tasks to the registry, plus a voice column.
- 2026-10-03 ~21:50 UTC (Cowork, live-chat chat): added the Live Chat Desk lane. Plan `claude/livechat/00-plan.md`.
- 2026-10-03 ~21:20 UTC (Cowork): protocol written; follow-up drafter paused; DATO + Romell check-ins made handoff-only; inbox notes to both autopilots and `all`; COORD-1 drafted (applying the DB guard directly from chat was blocked by the permission check, so it waits for Austin's go). First live use: QR-2026-1286 held by `cowork:qr1286-austin` for the Austin-directed v3 resend, then released.
