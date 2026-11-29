# STAFF-AI-NOW-1: staff AI requests start within a minute (BUILD only, no publish)

## Why
Austin, 18 Nov: when a team member asks the AI for something (New AI quote, Bob's "Requote this quote", Bob/File Clinic "request files" / print-ready files, an @mention to an agent), it must start right away, and they must see that it started and when it's done. Today these hand-offs wait for the next scheduled Claude run (Quote Autopilot every 2 h, Plate Room / Orders Autopilot every 3 h). Francis's three New AI quotes took 2.5 h, 4 h and 9 h to reach "draft ready". Bob's in-app actions (proof_draft, revise_layout, edit_image, chat) are already immediate; leave them alone.

The plumbing half exists: `agent_wake_lanes` has `routine_id` + `token_secret` per lane (quote-autopilot, plate-room, orders-autopilot, quote-closer), and `src/lib/agents/wake.server.ts` is observe-only (never fires). Do NOT change the 10-minute observe tick or `agent_gate*` functions (Cowork owns those). Build a separate, narrow "fire now on a staff request" path.

## Schema-first (law in force)
Apply the migration first and confirm every new column/table/RPC is live before any code references it.

## 1. Data
- Table `agent_fire_requests`: id uuid pk, lane text not null (FK-ish to agent_wake_lanes.lane), ref_type text ('quote'|'order'|'file'|'other'), ref_id uuid null, ref_label text (QR-/PP- number), reason text (short, staff-facing, no customer PII beyond name), requested_by uuid (staff user), status text check in ('queued','fired','failed','no_token','capped','disabled') default 'queued', fire_id uuid null (groups requests sent in one fire), http_status int, session_url text, error text, created_at, fired_at. Indexes on (status, created_at) and (ref_id). RLS: staff read (`is_staff()`), writes via SECURITY DEFINER RPC / service role only.
- `agent_settings`: add `agent_fire_enabled boolean default true`, `agent_fire_max_per_lane_hour int default 6`, `agent_fire_max_per_day int default 60`.
- `agent_inbox_notes`: add `wake_now boolean not null default false`.
- RPC `request_agent_now(p_lane text, p_ref_type text, p_ref_id uuid, p_ref_label text, p_reason text) returns uuid` (SECURITY DEFINER, staff only via `is_staff()`, inserts a queued row, never throws on a cap: it records the row and lets the sweep decide).
- AFTER INSERT trigger on `agent_inbox_notes` `WHEN (NEW.wake_now)`: insert a queued `agent_fire_requests` row for `NEW.to_agent` if it is one of the lanes. Wrap the body in `BEGIN … EXCEPTION WHEN OTHERS THEN RAISE WARNING … END` so a note insert can never fail because of this.
- In `staff_create_ai_quote(jsonb)`: after the quote + brief note insert, insert a queued fire request (lane quote-autopilot, ref = the new quote) unless mode = 'hold'. Same exception guard. Do not change anything else in that function (it was hotfixed: brief note `source='portal'`; keep it).

## 2. Where `wake_now` / `request_agent_now` is set (staff-initiated paths only)
Find every code path where a signed-in staff human hands work to an agent and set `wake_now: true` (or call the RPC). At minimum:
- `src/lib/staff-assist/quoteChange.server.ts` (Requote this quote → quote-autopilot)
- `src/lib/file-clinic/clinic.server.ts` both plate-room inserts, and `src/lib/production/vendorSafeFiles.server.ts`, **only when the caller is a staff user** (not customer-portal or agent/service-role flows)
- Bob's `request_files` tool path and any Bob card that inserts an agent note
- `src/components/admin/mention/AgentTags.tsx` (@agent mentions by staff) and `NeedsYou.tsx` notes to an agent
Never set it from: customer actions, concierge/engine, bat-signal, call-notes import, prepress review, cron jobs, or any service-role/agent writer. (Agents write as Austin's user id; that must never trigger a fire, so key off the code path, not the user id.)

## 3. Firing (server, no AI calls)
- `src/lib/agents/fire.server.ts` → `runFireSweep(db)`:
  - Kill switch `agent_fire_enabled`; take a lease like `agent_wake_take_lease` (own lease row/key so it never blocks the wake tick).
  - Group queued rows by lane (oldest first). Per lane: skip if the lane fired in the last 90 s (rows stay queued, picked up next minute) or the hourly/day caps are hit (mark `capped`, show it in the UI).
  - Token: read the secret named in `agent_wake_lanes.token_secret`. Missing → mark rows `no_token` (keep them; the scheduled run still handles them) and log once per lane per hour.
  - `POST https://api.anthropic.com/v1/claude_code/routines/{routine_id}/fire` with `Authorization: Bearer <token>` and the headers Anthropic's routine fire API documents (include `anthropic-version: 2023-06-01`; if the API needs a beta header, add it). JSON body `{ "text": <priority message> }`. If a 4xx says `text` isn't accepted, retry once with no body.
  - Priority message (plain text): `STAFF PRIORITY, fired by the platform at <UTC time>. <First name> asked: <reason>. Refs: <labels>. Skip the STEP 0 quiet check. Handle these refs first, end to end, at your normal quality bar (same rules as your playbook), post your normal notes so staff see it, then end the run. The regular schedule handles everything else.` One fire per lane per sweep covers every queued row for that lane.
  - Store http_status, session_url (if returned), fire_id, fired_at; on 429/5xx mark `failed` with the error and leave a retry for the next sweep (max 3 tries per row).
  - Record each fire in `agent_wake_log` too (action `fired_staff`; extend that table's action CHECK).
- Route `/api/public/hooks/agent-fire` (same auth pattern as `/api/public/hooks/agent-wake`) calls `runFireSweep`.
- pg_cron `agent-fire-sweep` every minute → that route via net.http_post. The route must return fast when nothing is queued (one indexed count). $0 AI.
- Also call `runFireSweep` directly (fire-and-forget, never awaited by the UI) at the end of the server actions in section 2, so the common case fires within seconds instead of waiting for the minute tick.

## 4. Staff can see it worked
- Small `AgentRunStatus` component: for a ref (quote/order/file request) show the latest fire request: "Queued…" → "AI started 17:42 · usually ready in 10–20 min" (+ "Open run" link if session_url) → the existing "draft ready" / result notification takes over. `no_token`/`capped`/`failed` show honestly: "Queued for the next AI pass (~2 h)".
- Put it on: the New AI quote status pill / AI draft card / "My AI requests" list (replace the "Usually within the hour" copy), Bob's requote and request-files cards, the File Clinic request row, and the quote/order thread header when a fire request is open. Realtime subscription so it updates without refresh.
- /admin/agents → Health: "Staff fires" table (last 50: when, who, lane, refs, status, http, run link) + the three settings.

## 5. Secrets
At the end, check whether `CLAUDE_ROUTINE_TOKEN_QUOTE_AUTOPILOT`, `CLAUDE_ROUTINE_TOKEN_PLATE_ROOM`, `CLAUDE_ROUTINE_TOKEN_ORDERS_AUTOPILOT`, `CLAUDE_ROUTINE_TOKEN_QUOTE_CLOSER` exist. Report which are missing; request them with the secure secrets form so Austin can paste them. Everything must work (as `no_token`) without them.

## 6. Safety for live traffic
Nothing customer-facing changes. No change to quote submission, checkout, or the customer quote page. All new triggers have exception guards. No new AI model calls in Lovable.

## 7. Tests
Unit: grouping/debounce/caps, no_token path, text-rejected retry, priority message format. DB: insert a staff note with wake_now → one queued row; a note without wake_now → none; `staff_create_ai_quote` in a rolled-back transaction creates the quote + one queued row (prove the RPC still works end to end). Do NOT fire a real routine in tests.

Run the full build and fix until it passes. BUILD only, do not publish. Report: migration number, files changed, which secrets are missing, and the exact fire API request you send (headers redacted).
