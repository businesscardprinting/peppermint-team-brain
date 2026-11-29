# Quote Autopilot v2.5: Intake questions (missing-info replies and nudges)

Owner: Austin. Added 2026-10-03. Read with `claude/quote-autopilot-playbook.md`; where they differ, this doc wins for intake cases.

> **Austin, 2026-10-03:** "When a quote request comes in or gets teed up from a converted live chat, a support ticket, or an incoming email, if there's not enough information to accurately give a quote, ask some simple preliminary questions... It creates a gap if it sits here for a day and nobody asks him at least to follow up." Example: QR-2026-1253 (Ken, 5,000 envelopes, "embossing", no artwork): blind emboss or foil? how many ink colors? any artwork?

**What this changes:**
- Playbook 6.8 ("ask at most one question") and the "unclear or missing" line in section 8 are replaced by this doc whenever a request has a blocking gap. Up to **4** short questions are allowed in an intake message.
- Section 10's `needed_clarification = true` uses this doc.
- New: intake questions that get **no answer** are nudged, then turned into a best-guess quote, so nothing sits at `status='new'` going cold. (Until now, the section 11 follow-ups only covered `status='quoted'`, so clarify-only quotes had no follow-up at all.)

## A. Gap check (every new quote, after research in section 2, before pricing)

Read everything first: the request, `specs`, attachments, the linked chat (`chat_messages`), support ticket (`support_messages`), Inbox Agent email, Studio session, `customer_conversations`, and the customer's past quotes and orders. **Don't ask anything the data already answers** (a returning customer's last build, a size in the attachment, a ZIP code in their address).

Then list the gaps. Each one is **blocking** (the price could move by more than about 25%, or we can't pick a build) or **assumable** (we can pick the obvious default and say so).

| Gap | Ask it when | Simple question (lettered choices where possible) |
|---|---|---|
| **Artwork** | No file, no Studio concept, no website logo we can find | "Do you have artwork or a logo file? Even a phone photo or a rough sketch is fine. If not, we can design it." |
| **Quantity** | Missing, or a range wider than 2× ("2,500–5,000") and price-moving | "Roughly how many: A) 2,500 B) 5,000 C) something else?" |
| **Ship-to** | Unknown country and the name/email/phone doesn't settle it | "Are these shipping within the US or to Europe?" (EU = EUR + VAT, Berlin DHL; playbook 13) |
| **Names / people** (business cards, name badges, place cards) | Company request, team wording ("our staff", "the team"), or unclear | "Is this one set of cards, or several people? If several, how many names?" |
| **Art variants** (versions, SKUs, designs) | Any hint of more than one design, flavor, location or season | "Is it one design, or a few versions? If a few, how many and how many of each?" |
| **Decoration method** | Ambiguous words (see the list below) | "When you say embossing, do you mean A) blind emboss (raised, no color), B) foil-stamped and embossed (raised and shiny gold/silver/etc.), or C) printed ink with no raised effect?" |
| **Ink colors** | Ink printing with no artwork to read colors from | "How many colors in the design: A) 1 color B) 2 colors C) full color (photos, gradients)?" |
| **Size / format** | Not given and no standard default for the product | "What size are you after?" (offer the 2–3 common ones) |
| **Sides** | Business cards or postcards with no back mentioned | Assumable: quote front + back as the default and say so |
| **Deadline** | Never blocking | Assumable: state our timing (section 6.7); ask only if they hint at an event |

**Ambiguous words that always need a question or an explicit assumption:**
- "embossing" / "embossed": blind emboss, foil + emboss (registered), or "raised" in some other sense
- "raised": raised foil (Quick Ship), spot UV raised gloss, thermography, or emboss
- "gold" / "metallic": hot foil or metallic ink
- "letterpress": deep impression, or just the look
- "thick": which point weight (32pt, 48pt, duplex/triplex)
- "logo on it" with no file: ink, foil, or emboss

## B. Decide: ask, or quote with assumptions

- **Zero blocking gaps:** quote normally (sections 3–7). Put each assumption in one plain line ("I've priced it double-sided; if the back is blank it's a little less") and keep the single question rule.
- **One or more blocking gaps:** send the **intake message** (C) instead of a full quote.
  - If there's an obvious likely build, include a **ballpark range** for it. A range beats silence and beats "let's book a call".
  - Studio leads, returning customers and agent-origin quotes with a usable brief: lean toward quoting with assumptions instead.
- **Ask everything at once.** One message with all the blocking questions (max 4). Never drip questions one per message.
- **If a human (Austin, Francis, a designer) already asked the customer something** in the last 24 h and it's unanswered, don't send a second intake message on top. Go straight to the nudge clock (D), which counts from their message.
- **Collision guard:** right before sending, re-check that no staff message landed on the quote in the last 15 minutes. If one did, don't send; note `🤖 Intake: STOP · staff replied <time>` and move on. (QR-2026-1253 got the autopilot's reply and Austin's own reply 1 minute apart.)

## C. The intake message

- From Austin, first person, warm, **60–120 words** before the contact block. No exclamation marks.
- Structure:
  1. One line affirming the idea, with a specific detail.
  2. "To give you an exact price, a few quick questions:" then the questions as a short numbered list, with lettered choices so a one-line reply works ("1B, 2A, logo attached").
  3. The ballpark, if any: "For a sense of budget, 5,000 of the most likely build (blind-embossed flap, one-color return address) would land around $X–Y."
  4. "Or if it's easier, send whatever you have (a logo, a photo of something you like) and I'll take it from there."
- Don't use the **Send to Customer** drawer (there's no quote yet). Use the **Conversation composer** (playbook 7.8): it emails the customer and keeps `status='new'`. End with the follow-up contact block (11.4) and the fine-print tag (6.11).
- Record:
```sql
insert into quote_messages (quote_id, sender_id, message, is_internal, source)
values ('<id>', '1577f4c6-99f0-48e0-8e20-91d52406a2da',
        '🤖 Intake: asked · msg=<message uuid> · gaps=<artwork,qty,ship,names,variants,method,inks,size> · range=<$X–Y or none>', true, 'system');
```
- Loop the team when it helps (e.g. @Tom for dielines), as in 7.9.

## D. No answer: nudge, then quote on best guess

Run every hour, after section 1b. Same quiet hours as 11.0 (08:00–20:59 customer local; unknown = 11:00–20:59 America/New_York). The clock starts from the **latest staff message of any kind** (ours or a human's).

| Step | When | What |
|---|---|---|
| **Nudge #1** | 24 h after the last staff message | One or two lines. Repeat only the **single most important** question, in its simplest form, plus "or send whatever you have". No recap of the whole list. If a human asked the last question, nudge on theirs. |
| **Nudge #2 = best-guess quote** | 48 h after nudge #1 | Build the full quote on stated assumptions (the likely build from the ballpark), write `options`, and send it with the **Send to Customer** drawer (section 7) so it becomes `status='quoted'`. Open with: "I didn't want you waiting on me, so I've priced the most likely build. If any of these assumptions are off, tell me and I'll adjust: …" (2–3 assumption bullets). It then enters the normal section 11 follow-up sequence. |

- If a best-guess quote isn't possible (e.g. no idea of product or size at all), send a short final nudge instead ("Shall I keep this open for you?") and note `🤖 Intake: RESOLVED · no answer, parked`.
- **Stop** when: the customer writes anything (section 1b takes over: answer, then send the full quote with the drawer), an order exists, the quote is closed/archived, or a human staff message lands (the clock restarts from it).
- When the customer answers, the 1b reply is the **full quote** (section 7 drawer, `status='quoted'`), not another round of questions. Ask a second round only if their answer opened a new blocking gap, and keep it to one question.

**Due query** (read-only):
```sql
with staff as (select distinct user_id from user_roles where role in ('admin','order_processor','designer','owner')),
ik as (
  select m.quote_id,
    max(m.created_at) filter (where m.message like '🤖 Intake: nudge #1 sent%') as n1,
    bool_or(m.message like '🤖 Intake: nudge #2 sent%' or m.message like '🤖 Intake: STOP%' or m.message like '🤖 Intake: RESOLVED%') as done
  from quote_messages m
  where m.is_internal and (m.message like '🤖 Intake:%' or m.message ilike '%clarifying reply SENT%')
  group by m.quote_id),
last_staff as (select m.quote_id, max(m.created_at) as at from quote_messages m
  where not m.is_internal and m.sender_id in (select user_id from staff) group by m.quote_id),
last_cust as (select m.quote_id, max(m.created_at) as at from quote_messages m
  where not m.is_internal and coalesce(m.source,'')<>'system' and (m.sender_id is null or m.sender_id not in (select user_id from staff)) group by m.quote_id),
due as (
  select q.id, q.quote_number, q.name, q.email, ik.n1, ls.at as last_staff_at,
         case when ik.n1 is null then 1 else 2 end as next_step,
         case when ik.n1 is null then ls.at + interval '24 hours' else ls.at + interval '48 hours' end as due_at
  from quote_requests q
  join ik on ik.quote_id = q.id
  join last_staff ls on ls.quote_id = q.id
  left join last_cust lc on lc.quote_id = q.id
  where q.status = 'new' and q.deleted_at is null and q.archived_at is null
    and not ik.done
    and (lc.at is null or lc.at < ls.at)
    and not exists (select 1 from orders o where o.quote_id = q.id and coalesce(o.status,'') <> 'cancelled')
    and ls.at > now() - interval '14 days')
select * from due where due_at <= now() order by due_at;
```
- Claim with `🤖 Intake: nudge #<n> claim — <run timestamp UTC>`, send, verify one new message in the DB (as 11.6 step 4), then record `🤖 Intake: nudge #<n> sent · msg=<message uuid> · tz=<tz or unknown>`. For step 2, also log the build and assumptions in `internal_notes` as in section 9.
- The legacy marker `clarifying reply SENT` (used before v2.5) counts as `Intake: asked`, so quotes like QR-2026-1253 are covered.

## E. Report lines (append to section 9)

- `Intake: asked N · nudged N · best-guess quotes N · answered since last run N · waiting on quiet hours N`
- Each intake quote still waiting, with quote number, gaps and hours since our last message.

## F. Where requests come from

All of these become `quote_requests` at `status='new'` and flow through this doc the same way: the website quote form, Studio, live chats converted by the Inbox Agent, support tickets converted to quotes, Inbox Agent email conversions, and the Agent Quote Desk. An incoming email or chat that **hasn't** been converted to a quote yet is the Inbox Agent's job; this doc starts once a quote exists.
