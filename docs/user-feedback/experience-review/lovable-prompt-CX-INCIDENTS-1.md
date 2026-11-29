# CX-INCIDENTS-1 · Lovable prompt (BUILD only, no publish)

Window: 06:00–12:00 UTC (migration + pg_cron). No AI calls. One job.

---

Build one thing: an **experience incident log** that notices when a customer has a bad moment with us, so staff can step in fast and we learn from it every week. SQL detectors only, no AI.

**Why (real case, QR-2026-1710, 30 Oct).** A founder:
- hit a Studio dead end;
- asked live chat three times for a real person and waited 2 h 22 m;
- got a staff reply auto-translated into Danish;
- received a voice-dictation fragment on his quote thread;
- never got our correction, because the send guard held it.

Nothing flagged any of it.

## 1. Table `cx_incidents` (staff-only RLS, same roles as `feedback_events`)
- **Columns:** `id`, `kind` (text), `severity` (`low`/`med`/`high`), `customer_email`, `customer_name`, `quote_id`, `order_id`, `chat_conversation_id`, `consultation_id`, `evidence` (jsonb: message ids, quotes of the customer's words ≤ 300 chars, timings), `detected_at`, `first_event_at`, `status` (`open`/`acknowledged`/`reviewed`/`fixed`/`dismissed`), `owner_user_id`, `root_cause` (text), `fix_ref` (text), `lesson` (text), `reviewed_at`, `reviewed_by`, `dedupe_key` (unique).
- One row per incident. `dedupe_key` = kind + entity id + day, so detectors can rerun safely.

## 2. Detectors: `cx_detect_incidents()`, SQL, pg_cron every 10 min
Each is a small insert … on conflict do nothing.

| kind | Rule | Severity |
|---|---|---|
| `frustration` | Customer message (chat, quote, order, support, inbound email) matching a phrase list in a table `cx_phrase_list`. Seed: "give up", "real person", "live person", "talk to a human", "somewhere else", "losing confidence", "really bad", "terrible", "ridiculous", "frustrat", "disappoint", "still waiting", "no one", "nobody", "unacceptable", "refund", "cancel my order". Case-insensitive. | med; high if the quote or order is ≥ $1,500 or opportunity tier A/B |
| `human_request_unanswered` | Chat customer message matching the human-request phrases with no staff (non-AI) reply within 5 min. | high |
| `chat_waiting` | Last chat message from the customer, no reply (AI or staff) for ≥ 10 min. Staff business hours only (setting `cx_business_hours`; default 07:00–23:00 Berlin). | med |
| `studio_dead_end` | A Studio intake (`studio_clarify_events` / `studio_signal_events` cleared) with no visualizer/Studio session holding concepts for the same visitor within 15 min, or a session that ends `failed`. If no visitor key links them, log it per intake and add the missing link (see 4). | high when an upload was attached |
| `language_switch_thin` | `chat_conversations.customer_language` ≠ `en`, `customer_language_source` = `detected`, and the customer's text so far is under 12 words or plain ASCII English (simple heuristic). | high (staff replies are being translated) |
| `send_blocked_stale` | `agent_commands` customer-facing sends with status `blocked_by_policy` for more than 60 min, where the author is a human or the message is a correction. | high |
| `slow_first_reply` | New quote request with no customer-facing message after 2 business hours. | med |
| `thumbs_down` | Customer `feedback_events` with a negative rating. | med |

## 3. Live alert for `high`
Use the existing attention / Needs-you path. No new channel, no email storm.
- One item per incident: "Andres @ Dreamer Doer asked for a person 6 min ago in live chat. No one has answered." It links to the record.
- At most one alert per customer per 30 min.

## 4. Small plumbing
- Stamp `session_id` on `studio_signal_events` and `studio_clarify_events` (the column exists but is always null). Add a visitor key if needed, so an intake can be tied to its session.

## 5. Admin: `/admin/agents` → new tab "Experience"
- A list of open incidents (newest first), a severity pill, the customer's words, and a link.
- Buttons: Acknowledge / Dismiss / Mark fixed (with a text box for root cause, fix and lesson).
- A small weekly chart of counts by kind (last 8 weeks).

## 6. Backfill
Run the detectors once over 1 Oct → today, without alerts. Report counts by kind, and confirm QR-2026-1710 / chat `3b62eb66` produce `studio_dead_end`, `human_request_unanswered`, `frustration`, `language_switch_thin` and `send_blocked_stale` (cmd `602e087e`).

## Tests
- Each detector: one positive and one negative fixture.
- Rerunning creates no duplicates.
- Alert throttle.
- RLS: customers can't read the table.

No AI, no customer-facing change. Run the full build and fix until it passes. BUILD only, do not publish.
