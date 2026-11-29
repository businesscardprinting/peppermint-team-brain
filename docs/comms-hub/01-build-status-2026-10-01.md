# Comms hub: what was built on 2026-10-01

## In the database (Lovable project 29d6005c…, written directly via SQL, all additive)

**`customer_conversations`** (staff-only RLS)
- One row per call, meeting or text, linked to the customer and the quote and/or order.
- Fields: headline, `outline` [{h, b[]}], `decisions` {aligned, open}, `next_steps`, `key_facts`, `body`, and `source_url` (Google Doc or Gmail message).
- Backfill:
  - 699 Google Voice texts (Apr–Oct): 680 matched, 405 on an order, 598 on a quote.
  - 37 Meet consultations, all matched.
  - 69 Voice "Take notes" calls: 67 matched.
- Wise, Stripe and bank verification codes are excluded.

**`customer_phone_aliases`**
- Maps a phone number to a customer for texters not in profiles.
- Seeded with 7, found from introductions in their texts: Mike Soto, Don Becker, Daniel Walker, Kaitlyn Judge, Nick Brinsko, Jordano's assistant Sierra, and Misha's second number (conf 0.6).

**Functions**
- `cc_digits10`
- `cc_resolve(phone, email, at)`: customer → order/quote matching. Priority: email, then alias, then phone across profiles/quotes/consultations. Picks the most recent order in progress, or one shipped in the last 45 days, and the quote from the last 120 days.
- `cc_sync_gv_sms(since)`: copies Google Voice SMS from `support_messages`.
- `cc_ingest_notes(jsonb)`: matches notes via consultation by name/phone ±3 days.
- `cc_relink_unmatched()`
- `cc_contacts_csv()`
- RPC `get_conversations_admin(quote, order, customer)`: single-RPC, staff-only, groups texts by day.

**Indexes:** `cc_digits10(phone)` on profiles, quote_requests and consultations.

**Rule:** don't post call notes as internal messages into `quote_messages`/`order_messages`. Their triggers fire the responder, follow-ups and agent webhooks.

## Sources
- **Meet:** Gemini notes emails from gemini-notes@google.com plus the Docs in Drive ("Consultation (Google Meet): NAME — reason … Notes by Gemini"). The full transcript lives in the Doc.
- **Voice calls:** "Take notes" emails from gemini-call-notes-noreply@google.com, subject "Notes from call with (xxx) xxx-xxxx". They carry the summary and next steps only; the transcript stays in the Voice app.
- **Texts:** Google Voice → Gmail → the inbound email handler → support tickets/messages (`*@txt.voice.google.com`). Inbound only: texts sent from Google Voice aren't emailed.

## Automation
- **Scheduled task "Conversations sync: calls, meetings, texts → quotes/orders"** (trig_01YMcgwG6a8zRC5jTCWz8Lgr): every 2 h, 07:41–23:41 Berlin, auto-approve.
  - Syncs texts and ingests new notes via Composio Gmail.
  - Relinks aliases.
  - Writes the daily contacts CSV to Drive folder "Peppermint Contacts Sync" (1BRDPkgSFFxS1de0N33EppD55ZLRzq0Nb).
- **Apps Script "PP Contacts Sync"** (info@, script.google.com project 1uFhf3UZMsAlEz2-FbZyPN8FUIVs-sEqPa05Qhi3EGTPiLiUYYtiyoO3f):
  - Upserts Google Contacts from the newest CSV batch into the label "Print Peppermint customers", so Google Voice shows names.
  - It creates contacts tagged `pp_owner=sync`. Hand-made contacts keep their names.
  - **Needs Austin to open it once, click Run (setup), then Review permissions → Allow.** That installs the hourly trigger.
  - First batch: 572 contacts with phones (customers active since Jan 2026, plus anyone who called or texted).

## Still to do
- **Lovable UI job:** `claude/comms-hub/lovable-prompt-conversations-panel.md`, a collapsed "Conversations" card on quote, order and customer, decisions first. Queued behind SEO 01 and Studio 09; a check-in is scheduled to send it.
- **Outbound texts:** test whether replying to a Google Voice notification email via the Gmail API sends the SMS. If it does, Claude can text from the 214 number.
- **Later:** WhatsApp coexistence on the 214 number, then a Twilio port. The table already takes `channel='whatsapp'`.
