# KICKOFF · Zendesk full extraction, archive and intelligence harvest

Paste into a new chat: **"Read claude/zendesk-archive/KICKOFF.md and run it."** Attach the folder `~/Downloads` (and `peppermint-brain`) to that chat.

Owner: this lane (zendesk-archive). Written 24 Oct 2026 by the call-recordings chat. Read the orientation docs (ACTIVE-BOARD, MESSAGE-BOARD, standing-overrides) first, as usual.

## Goal (Austin, 24 Oct)
Get **everything** out of Zendesk before we cancel: every ticket conversation, every client profile (names, emails, phones, orgs), attachments and uploads, and all other useful data (macros, CSAT, help center, custom fields, tags). Build:
1. a raw, complete archive we own;
2. a searchable customer-history archive (find any customer, their orders, files and conversations);
3. an intelligence harvest for the business and the agents:
   - Austin's true **writing voice**, and the team's reply patterns;
   - Austin's **speaking voice** and style from ~500 h of calls;
   - every client request **categorized**: most common questions, recurring themes, and how we helped, reassured and overcame objections to close deals;
   - how we kept orders moving so projects didn't go stale.

**Do not cancel or downgrade Zendesk until extraction is verified.** Earlier notes say 30 days' notice and a 90-day deletion window. Confirm with Austin.

## Already done / in flight
- **API token works** (admin, Austin, created 24 Oct). Stored on Austin's Mac at `~/Downloads/Zendesk Archive/_secrets/zd_auth` (format `email/token:TOKEN`, used as basic auth). Never paste it into docs, the project or git.
- **Call recordings:** a script on Austin's Mac (Terminal, started 24 Oct ~08:30 Berlin) is downloading **7,214 recordings** from 6,854 voice tickets into `~/Downloads/Zendesk Call Recordings/`, plus `index.csv` at the end. Per-ticket voice-comment metadata is cached in `_work/comments/`. Zendesk takes ~30 s per file and caps concurrency at ~0.8 files/s, so ~2.5 h. Old recordings may be gone (404 → "missing on Zendesk"). When it prints DONE it deletes `_work/.zd_auth`. For a mop-up re-run, copy the secrets file back to `_work/.zd_auth` and run `caffeinate -i python3 ~/Downloads/"Zendesk Call Recordings"/_work/download_recordings.py` again; it skips files it already has. Status: `claude/command-center/inbox/2026-10-24-zendesk-call-recordings.md`.
- **Gotcha:** device_bash background jobs die when the call ends. Long jobs run either in resumable ≤170 s chunks (`timeout 170 python3 …`) or as a script Austin starts once in Terminal under `caffeinate -i` (better for multi-hour jobs; zero polling tokens).
- **Not on our plan:** Talk incremental calls export (403).

## Sizing (measured 24 Oct)
| What | Count | API |
|---|---|---|
| Tickets (Dec 2013 → now) | **222,471** (28.6k before 2016, 17.6k since 2025; 21.7k chat, 10.6k web, 6.9k voice) | `incremental/tickets/cursor.json` ✅ (archived tickets are included here, not in `/tickets` or `tickets/count`, which says 5,921) |
| Comments / conversations | ~millions of events | `incremental/ticket_events.json?include=comment_events` ✅, or per-ticket `/tickets/{id}/comments` (~200 req/min → ~18 h for all) |
| Users (end users + agents) | **56,463** | `incremental/users/cursor.json` ✅ (+ `include=identities` for extra emails and phones) |
| Organizations | **890** | `incremental/organizations` / `organizations.json` |
| Tickets with attachments | **35,604** | `attachments[].content_url` on comments (token URLs; download with auth). Expect 100+ GB. The Mac has ~1.3 TB free. |
| CSAT ratings | **42,217** | `satisfaction_ratings.json` ✅ |
| Macros (canned replies) | **317** | `macros.json` ✅ (a gold mine for voice and process) |
| Help Center articles | **70** | `help_center/articles.json` ✅ |
| Also grab | ticket fields and forms, tags, groups, agents, views, triggers, automations, brands, side conversations if any | standard endpoints |

Rate limits are shared with the recordings job while it runs. The incremental exports allow ~10 req/min, at 1,000 records per page.

## Earlier plans (archived to Drive; restore and build on them)
- `zendesk-archive__00-plan.md`, Drive id `1eKkWMeyml4YDSzIs46YoyQJDGXC7koer`: the API route, cancel-vs-keep notes, **join keys to the 15,736 legacy `SP-` orders** (6-digit ticket refs in Shopify-era order items, Woo order IDs in Zapier tickets, Drive CUSTOMER FILES folders `{ticket} - {order #} - {customer}`), and the ZD-1 tables + ingest worker and ZD-2 history tab + legacy reorder.
- `zendesk-archive__01-knowledge-mining-plan.md`, Drive id `1ktflz6-wNf5gCAnrzxlMlzzvXFcwEDBI`: signal filter (≥2 substantive staff replies), Message Batches extraction, anonymisation, rough cost of tens to low hundreds of dollars.
- Related: `claude/reorders/legacy-reorder-pilot-00-status.md`, `claude/estimating-dept/consult-brain/00-status.md`, the Drive folder "ALL 2020 - Live Chat (Zendesk) Transcripts".

## Phases
**P1 · Raw extraction (no AI tokens).** One resumable script, run on Austin's Mac, writes JSONL to `~/Downloads/Zendesk Archive/raw/`: tickets (with sideloaded users, orgs and metric_sets), comments, users + identities, orgs, CSAT, macros, HC, config. Then attachments into `raw/attachments/{ticket_id}/` with a manifest (sha256, size, mime). The order is tickets → comments → users → small endpoints → attachments, since attachments are the biggest and slowest. Checkpoint the cursors so it can resume.
**P2 · Verify + searchable archive.** Counts must match the sizing table, and spot-check 20 random tickets against the Zendesk UI. Build a local SQLite + FTS5 index (`zendesk.db`) for instant search by email, phone, name, ticket #, order # or text. Then propose loading to our platform: ZD-1 tables + the ZD-2 "Zendesk history" tab on the customer and order pages, joined to `SP-` orders. Lovable prompts per the usual rules; publish is Austin's gate. Attachments go to a "Zendesk Archive (read-only)" Shared Drive or R2, with Austin's OK.
**P3 · Intelligence harvest.** Rule 12 applies: give Austin the model, volume and cost per run before spending anything. Filter to signal first.
- Writing voice: Austin's own replies plus the macros → exemplars for `austin-brand-voice` and the Reply Responder. Team reply patterns kept separately per person.
- Request taxonomy: categories, top questions, recurring themes, objections and the reassurances that worked, the closing moves, stall points and how orders were un-stuck. Outputs feed the estimating-dept casebook, quote-closer, the FAQ/guides and the SEO pages.
- Production lessons → candidate rules for `production-rules.md` (Austin approves).
- Customer profiles: enrich ours (first and last order, products, spend signals, assets on file, preferences).
- Calls: transcribe the 7,214 recordings. Quote both options: local Whisper on the Mac (free, slow) or ElevenLabs Scribe (paid, fast, diarized). Separate Austin's speaker turns from the customer's.
  - Speaking style: phrasing, how he explains finishes, how he closes, from the transcripts.
  - Voice clone: optional, ElevenLabs, built only from Austin's own clean segments. Never clone customers or staff without their consent.

## Guardrails
- Firewall: the archive is full of vendor names, costs and routes. It's internal only, and nothing from it goes to customers raw.
- Customer PII stays in private storage (the Mac, a private Drive, our DB). Anonymise before anything goes to batch mining, and send only to the Anthropic API.
- The token stays in the `_secrets` file. After cancellation, delete it in Zendesk Admin → APIs.

## Austin decisions needed (ask once via Needs you, with defaults)
1. Storage for the raw archive and attachments. Default: the Mac's `~/Downloads/Zendesk Archive` now, then a copy to a Shared Drive.
2. Zendesk plan and renewal date (sets the deadline).
3. Budget cap for transcription + mining. Default: quote first, nothing runs until he OKs it.

## Status
- 24 Oct: kickoff written; recordings download running; P1 not started.
