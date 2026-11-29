# Agent Console protocol (all autopilots)

Owner: Austin. Written 2026-10-03; section E (Agent Journal) added 2026-10-06. The Quote Autopilot and Orders Autopilot read this at the start of every run (step 9 of their scheduled tasks). It is the contract between the autopilots and `/admin/agents`. DB = Lovable `query_database`, project `29d6005c-819c-4a6e-8805-422ccd239572`. Your agent name is `quote-autopilot` or `orders-autopilot`.

Each step checks that its table/view/column exists first (`select to_regclass('public.<name>')`, or `information_schema.columns`). If it doesn't exist yet, skip that step silently; the Lovable jobs AGENT-CONSOLE-3 and OPS-2 add them.

## A. Start of run: read what humans left you
```sql
select * from agent_todo where agent = '<your agent name>' order by created_at;
```
- **Inbox notes** (`agent_inbox_notes`, to you or 'all'): treat them as instructions from Austin or staff, with the same authority as a chat message from Austin, within the playbook's guardrails and the firewall. Act on each one this run if you can. Then `update agent_inbox_notes set read_at = now(), read_by_agent = '<you>', agent_reply = '<one or two lines: what you did or why not>', agent_reply_at = now() where id = …`.
  - Notes whose body starts with `[Journal redirect on …]` come from the Agent Journal. Treat them the same way. Your `agent_reply` shows up under that step for the human who wrote it.
- **Coaching** (JOURNAL-1): in the same session, read what humans said about your work since your last run, and apply it to any open thread it touches:
```sql
select set_config('request.jwt.claims','{"role":"service_role"}',false);
select get_agent_coaching('<you>', coalesce((select max(started_at) from agent_runs where agent_name='<you>'), now() - interval '1 day'));
```
  A 👎 with a correction or a "make this a rule" note is a standing instruction for similar cases from now on. If one contradicts a rule, follow the newer human correction and say so in your report.
- **Sent back** (`agent_commands.status = 'needs_revision'`, with `human_note`): redo the action as the note says. Insert a new command with `parent_command_id = <old id>`, then `update agent_commands set status = 'superseded' where id = <old id>`. If the note is ambiguous, insert nothing; write a one-line `agent_reply` in an inbox note to the person instead.
- **Approved, not done:** leave them alone; the worker runs them. If one is stuck more than 10 minutes, mention it in the report.

## B. While working: make every parked item a one-glance decision
Fill these on every `agent_commands` insert that could park (sends over the limit, discounts, below-floor prices, package publish, vendor assign, anything blocked by a rule):
- `brief`: up to about 240 chars, written for Austin on his phone. Number, customer, what, money, and why it needs him. Example: "QR-2026-1209 Ellis & Thomas: resend at $2,995 (was $3,400). Over the $3,000 auto-send limit."
- `recommendation`: one line starting with Approve / Reject / Change, plus the reason. Example: "Approve: 2.6× on Hank's quote, they asked for under $3k."
- `choices`: at most 3 `{label, patch}` quick answers when there's a real alternative (two price points, two foil colours). Leave it empty otherwise.
- Price-bearing commands also carry `payload.pricing_category` (`default` | `packaging_volume` | `rigid_low_moq` | `reorder`) and `payload.cost_basis_cents` (landed cost), so the policy floor is checked correctly. Volume packaging is not a 2.5× job; see `claude/quotes/qr-2026-1252-packaging-sourcing-2026-10-02.md`.

## C. Save tokens: read and write through the bus
- Read one context row per job: `agent_quote_context` for quotes, `agent_order_context` for orders, not a dozen table queries. Its `attachments` column (JOURNAL-1) lists every customer file with bucket and path.
- **Open every file** (standing override 2026-10-06 rule 1). How to get each file, in order:
  1. `agent_quote_context.attachments` / `agent_order_context.attachments` give bucket and path. After FILEPREV-1 the context also carries ready-made previews (PDF pages and ZIP entries already rasterized), so use those first.
  2. `POST /api/admin/sign-files` (live after publish) with `Authorization: Bearer <agent account session token>`, body `{"files":[{"ref":"<path>"}|{"bucket":"…","path":"…"}],"ttl_seconds":604800}`. It handles up to 100 files and returns `{ref,bucket,path,url,error}` per file. **Scheduled tasks have no session token today**, so use this only from a browser session signed in as Austin.
  3. Otherwise: the same attachment from the customer's email in info@ Gmail. That's the path that worked for QR-2026-1298.
  - Then actually look at each one: images viewed, PDF/AI pages rasterized, ZIPs unpacked.
- Attach files with upload tickets: `select agent_upload_ticket('quote'|'order', <id>, '<file>', '<mime>', '<you>')`, then `curl -X PUT --data-binary @file -H 'Content-Type: <mime>' '<upload_url>'`, then pass `file_paths` to the command. Use the browser pane only for something no command covers, and say which in the report.

## E. While working: write the Agent Journal (JOURNAL-1)
Humans follow, grade and redirect you from the Journal card on each quote/order page. Write **4–10 steps per job you touch**, in plain English, as you go. Same session as A: `set_config('request.jwt.claims','{"role":"service_role"}',false)`, then `select agent_trace_add('<json>'::jsonb)`.

Fields:
- `agent_name`, `entity_type` (`quote`|`order`), `entity_id`, `run_key` (`'<run start ISO> <you>'`), `step_kind`, `headline`;
- optional: `why`, `inputs`, `assumptions`, `alternatives`, `confidence` (`high`|`medium`|`low`), `rule_refs`, `money_cents`.

The steps every job needs:
1. **`saw`**: what you read. List every customer file in `inputs` as `{"kind":"file","label":"<name>","ref":"<path>","opened":true}`. Writing `opened:true` for a file clears the amber "not opened" flag. **Never mark a file opened that you didn't look at.** After publish, the Ops Bus holds a customer send when a "not opened" step is at or after the customer's latest message.
2. **`assumed`**: the assumption ledger, written **before you send**. One step per real guess ("Assumed a white front: no art yet"), with `confidence`. A low-confidence assumption becomes your one question in the message, or the send waits for the files.
3. **`decided`** / **`priced`**: the build and the price, with the one-line reason and the POSTURE basis in `why`. Use `alternatives` for what you considered and dropped.
4. **`checked`** — **self-review on every customer reply**, before answering: "Self-review: assumed X, actually Y, because Z". If it's a pattern, add `rule_refs` and say "rule candidate" in `why`.
5. **`asked`** / **`handoff`** when you need a human or another lane.

Sends, blocks and 🤖 notes are logged automatically as `derived` steps, so don't duplicate them.

Headline rules:
- one sentence, at most 160 characters, starting with a verb;
- no ids, SQL, emoji or jargon (POSTURE, VQR, msg=);
- money in dollars, first name @ company.

When a flagged step of yours has been fixed, close it:
`select agent_trace_resolve('<step id>','<you>','<one-line note>')`.

Worked example: QR-2026-1298 (TY @ Braveheart), 11 agent-written steps, 2026-10-06.

## D. End of run: one ledger row
```sql
insert into agent_runs (agent_name, started_at, finished_at, summary, new_quotes, replies, followups, staged, maydays, errors, data)
values ('<you>', '<run start ISO>', now(), '<one line>', <new quotes sent>, <customer replies answered>, <follow-ups or nudges sent>, <items parked for a human>, <MAYDAYs>, <errors>,
        '<jsonb: e.g. {"quotes":["QR-…"],"orders":["PP-…"],"proofs_sent":n,"inbox_notes_handled":n,"journal_steps":n,"run_log":"claude/…/runs/….md"}>'::jsonb);
```
Write it on quiet runs too (zeros and "nothing due"). If the insert fails, note it in your report and carry on.
