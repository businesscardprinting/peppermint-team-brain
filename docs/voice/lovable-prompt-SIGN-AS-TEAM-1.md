# Lovable Prompt: SIGN-AS-TEAM-1 — agents sign as Peppermint desks, humans sign as themselves

> **Context.** Austin (owner) wants Print Peppermint to stop looking like one founder personally answers every message. Two reasons: (1) the business must be sellable and fold into a bigger brand without founder dependency; (2) when an automated message gets something wrong, Austin has to be able to say "that wasn't me" and correct it. Today every agent message on quote and order threads is stored with Austin's `sender_id` and ends in `-Austin` (last 30 days: ~582 agent quote-thread messages and ~598 Orders Autopilot order messages signed "-Austin"; 18 `email_templates` and 6 `ar_templates` mention Austin). New rule: **automated messages sign as a team desk ("The Peppermint Team", "Peppermint Estimators", "Peppermint Prepress", "Peppermint Accounts"). Only a real human typing a message signs with their own name (Austin writes "-Austin", Francis "-Francis", Bailey "-Bailey").** This also finishes AI-TAG-OFF-1: `agent_settings.required_fine_print` is still `'Assisted by AI'` in the live DB, so that part has not landed yet.

**Design quality directive:** quiet and exact, like Linear's activity feed. A reader should know at a glance whether a person or a desk wrote each message, without any badge shouting "AI".

---

## What to build

1. A small desk registry (editable names) and an optional agent persona name (off by default).
2. One server-side signature stamper that every customer-visible agent message passes through, whatever path wrote it (edge functions, Ops Bus commands, direct SQL inserts from Cowork agents). It strips any human sign-off and any "Assisted by AI" line from agent messages and appends the right desk name.
3. Per-user human signatures for staff, defaulted for every staff user.
4. Author display: admin and customer portal show the desk name for agent messages and the person's name only for human messages.
5. Voice module, contact lines and templates rewritten from first-person Austin to "we".

---

## Part 0 — Verify first (report what you find before migrating)

- Find every code path that inserts a customer-visible row into `quote_messages`, `order_messages`, `support_messages` and `chat_messages` (Ops Bus executor, quote autopilot/closer/reply-responder functions, orders autopilot, concierge/live chat, follow-up engine, notification emails, proof/prepress senders, AR sender). List them.
- Confirm whether customer notification emails for thread messages are rendered from the **stored row** (after insert) or from the pre-insert payload. If from the payload, call the same TS normaliser (Part 2b) before rendering.
- Check `profiles` for an existing signature / display-name column before adding one. Check `agent_settings` shape (single row?) before adding columns.
- Check AI-TAG-OFF-1's state (`required_fine_print` gate, send-time strip, hide on stored messages, Privacy Policy sentence). Whatever is missing, build it as part of this job.

---

## Part 1 — Schema (additive only)

```sql
-- migration: sign-as-team-1
alter table public.agent_settings
  add column if not exists signature_desks jsonb not null default '{
    "team":       {"name": "The Peppermint Team"},
    "estimators": {"name": "Peppermint Estimators"},
    "prepress":   {"name": "Peppermint Prepress"},
    "accounts":   {"name": "Peppermint Accounts"}
  }'::jsonb,
  add column if not exists agent_persona_name text null;  -- null = no persona (default). Never a real staff name.

-- desk actually used, for display + audit. Values: team | estimators | prepress | accounts | null (human)
alter table public.quote_messages   add column if not exists sender_desk text null;
alter table public.order_messages   add column if not exists sender_desk text null;
alter table public.support_messages add column if not exists sender_desk text null;
alter table public.support_messages add column if not exists automation text null; -- only if it doesn't exist

-- human signature (verify profiles first; reuse an existing column if there is one)
alter table public.profiles
  add column if not exists signature_line text null,          -- e.g. '-Austin'
  add column if not exists signature_auto_append boolean not null default true;

-- AI-TAG-OFF-1, if not already applied
update public.agent_settings set required_fine_print = null;
```

Backfill (display only, never edit stored message text):
- `update ... set sender_desk = <desk by rule below> where automation like 'agent:%'` on the three thread tables.
- `profiles.signature_line = '-' || first_name` for every staff user (has_role staff/admin) where it's null. Austin → `-Austin`, Francis → `-Francis`, Bailey → `-Bailey`, etc.

RLS: no new tables. New columns inherit existing policies. `agent_settings` stays staff-read / admin-write via the existing SECURITY DEFINER helpers (`public.has_role`, `public.is_staff`). No inline EXISTS.

---

## Part 2 — The signature stamper

### 2a. Desk choice (one function, used by SQL and TS)

Explicit `sender_desk` set by the caller wins. Otherwise:

| Writer (`automation`) / content | Desk |
|---|---|
| `agent:quote-autopilot`, `agent:quote-closer`, `agent:cowork-estimating`, quote follow-up engine, quote cleanup, reply responder, staff-quote-desk AI sends, any agent message on `quote_messages` | `estimators` |
| proofs, proof revisions, text-check / file-clinic / preflight / Pantone messages, any message with a proof attachment or `revision_reasons` | `prepress` |
| invoices, balances, payment reminders, AR, proformas | `accounts` |
| everything else automated: order updates, shipping, Orders Autopilot, Concierge, system emails, generic `agent:cowork*` on orders/support | `team` |

### 2b. Normaliser `public.apply_desk_signature(body text, desk text) returns text` (+ identical TS helper in `src/lib/voice/signature.ts` and `supabase/functions/_shared/signature.ts`)

On agent bodies only:
1. Strip trailing sign-off blocks (HTML `<p>` and plain text): `-Austin`, `- Austin`, `Austin`, `Cheers,` + any staff first name, `founder /peppermint`, and any line that is just a staff member's first name (Francis, Bailey, Tom, Aurora, Michael, Everton…, read from staff profiles, not hard-coded).
2. Strip `Assisted by AI` / `<small>Assisted by AI</small>` anywhere at the end.
3. Fix the known first-person contact lines: `Reply here or text me at` → `Reply here or text us at`; `schreiben Sie mir an` → `schreiben Sie uns an`; `WhatsApp or text me at` → `WhatsApp or text us at`. Phone numbers stay exactly as they are ((214) 702-8404 default, +49 172 294 2938 for DE/EU).
4. Append the desk name as the last line, no dash, no "Cheers": `<p>Peppermint Estimators</p>` (plain text: `\n\nPeppermint Estimators`). The missing hyphen is deliberate: humans sign `-Name`, desks sign the plain desk name.
5. Idempotent: running it twice gives the same result.

### 2c. Where it runs
- **BEFORE INSERT trigger** on `quote_messages`, `order_messages`, `support_messages`: when `automation like 'agent:%'` (or the source is a system sender) and `is_internal = false`, set `sender_desk` and `message := apply_desk_signature(message, sender_desk)`. This catches Cowork agents that insert by SQL.
- **Ops Bus / edge send path:** call the TS helper before any email or SMS is rendered, so email body = stored body. Retire the `required_fine_print` gate.
- **Live chat (`chat_messages`):** AI messages get `sender_name = agent_persona_name ?? 'The Peppermint Team'`. Bubbles carry no signature. The concierge never presents as a named human and says it's AI if asked.
- **Human messages are never touched.**

---

## Part 3 — Human signatures (all staff users)

- Profile settings: "Your signature" field (default `-FirstName`) + "Add automatically" toggle.
- Admin thread composers (quote, order, support): show a faint signature preview under the box; on send, append it only if the message doesn't already end with it (case-insensitive, ignoring trailing whitespace) and the toggle is on. A per-message "no signature" option.
- Staff messages keep `automation = null`, `sender_desk = null`.
- Agents never use a human signature.

---

## Part 4 — Who-wrote-this display

- **Admin threads:** agent messages show the desk name with a small "Agent" chip and the Peppermint mark avatar, not Austin's avatar. Human messages show the person. Historic agent rows (backfilled `sender_desk`) display the same way even though their stored text still says "-Austin".
- **Customer portal / thread emails:** sender label = desk name + Peppermint mark for agent messages, the person's first name for human messages. Never show "Austin Terrill" on an agent message. Email From stays `Print Peppermint <info@mail.printpeppermint.com>`.
- `/admin/agents` and `/admin/voice`: a filter "Sent by: desk / human".

---

## Part 5 — Voice module and templates

- `src/lib/voice/voice-card.ts` / `voiceFor(role, channel)`: agents keep the house tone (short, direct, the Austin voice card's rhythm) but write as **"we"**, never "I" as Austin. Add to every writer's system prompt: "You write for a Peppermint desk, not as a person. Never sign a name. Never say 'I'm Austin' or speak as the founder. Use 'we'/'our'. The signature is added automatically."
- Escalation line: replace "let me check with Hank, my master pressman" (also a vendor-name leak) with "We'll check with our pressroom and come back to you tomorrow." Handoff to a human: "If you'd rather talk it through with a person, book a call at printpeppermint.com/book or text us at {zone number}."
- Voice gate: auto-fix the 2b strings; **soft flag** other first-person-founder phrases in agent drafts ("text me", "my pressman", "I'll personally"); **block** only "I'm Austin" / "this is Austin" / "Austin here" from an agent.
- Templates: rewrite Austin sign-offs and first-person Austin lines in the 18 `email_templates` and 6 `ar_templates` to the right desk ("we" voice). `email_templates` bump `version`, keep the old version in `email_template_versions`. If a template is clearly a personal founder letter, don't change it: list it in your reply for Austin.
- `agent_persona_name`: only used by live chat and the desk line if set ("Robert · Peppermint Estimators"). Default null. Admin setting in `/admin/voice` with a note: "Optional. Must never be a real staff member's name."

---

## Edge cases

1. Agent message that already ends in the right desk name → unchanged (idempotent).
2. Agent message ending `-Austin` + `Assisted by AI` → both stripped, desk appended.
3. Austin replying by hand in the admin → `-Austin` kept/added; no desk.
4. Austin replying by email (inbound `source='email'`, from info@) → untouched.
5. Bailey/Francis sending a saved reply (`/`) → their signature, not a desk.
6. Agent writes in German → desk names stay in English (brand names); contact line fixed with `uns`.
7. Customer replies quoting an old "-Austin" message → never rewrite inbound text.
8. Internal notes (`is_internal = true`) → untouched, no desk.
9. A Cowork agent inserts by SQL with `automation='agent:cowork-austin'` → still a desk (the label in `automation` doesn't make it human).
10. Message with a proof attachment from Orders Autopilot → `prepress`.
11. Body is plain text, not HTML → plain-text branch.
12. A sign-off name appears mid-message ("Austin, TX") → only strip trailing sign-off lines.

---

## Build sequence

1. Part 0 report (paths, email render source, existing columns, AI-TAG-OFF-1 state).
2. Migration `sign-as-team-1` + backfills (inside the 06:00–12:00 UTC DB window).
3. `apply_desk_signature` SQL function + desk-choice function + BEFORE INSERT triggers.
4. Shared TS helper; wire Ops Bus, every edge sender and email render through it; retire the fine-print gate.
5. Voice module, system prompts, escalation and contact lines, voice gate rules.
6. Template rewrites with versioning.
7. Profile signature settings + composer auto-append.
8. Admin + portal author display, filters, `/admin/voice` settings (desk names, persona).
9. Tests: the 12 edge cases as unit tests on both the SQL and TS normaliser (same fixtures, same output); one live test insert per desk into a test quote/order, then delete it. Report counts of messages backfilled per desk.

---

## Do NOT change

- Stored text of any historic message (display-only backfill).
- Inbound customer messages, internal notes, vendor-facing messages.
- Email From address/domain, Resend setup, phone numbers in contact lines.
- Pricing, quote builder, Stripe, checkout, TYPE-SYSTEM-1, TERMS-ACCEPT-1, ORDER-BRIDGE-1, DATA-LAYER-1 work queued ahead of this.
- `sender_id` on existing or new rows (keep it; display uses `automation` / `sender_desk`).
- BUILD only. Do not publish.

## Future (NOT building now)
- Per-desk From name on email ("Peppermint Estimators via Print Peppermint").
- A real non-human persona with its own avatar if Austin names one.
