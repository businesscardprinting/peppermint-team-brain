# Agent Console (/admin/agents): status

## What it is
The human face of the Ops Bus (built in OPS-1, 2026-10-01). Agents (Quote Autopilot, Orders Autopilot) don't click admin buttons; they insert rows into `agent_commands`, and the ops worker runs the same code path the admin buttons use. The console is where staff:
- **Needs you:** approve or reject anything held (quotes over the auto-send limit, discounts over the cap) and see actions blocked by a rule (banned words, staff-written evidence for a proof approval).
- **Activity:** every agent action, with what was sent and what came back.
- **Runs:** one row per autopilot run (`agent_runs`).
- **Settings:** the kill switch and the guardrails (auto-send limit $3,000, 2.5× floor, 15% max discount, follow-up owner/mode, quiet hours, banned terms, fine-print line).
- **Health:** stuck, failed, sent-without-email-receipt.

## Why it looked broken (audit 2026-10-03 ~02:35 UTC)
1. Rendered outside `AdminLayout`: no sidebar, no padding (same bug on `/admin/reply-responder`).
2. Two stale Oct 1 E2E cards in Needs you (QR-2026-1243), with no way to clear blocked items.
3. Blank dark email-preview box; raw action names, idempotency keys, JSON dumps; `window.prompt`.
4. Runs empty: `agent_runs` has 0 rows. The autopilots log to project docs, never to this table.
5. Settings exposed 6 of 12 fields.
6. OPS-1 was never finished (Lovable stopped and asked a question on Oct 1): the one-code-path refactor of admin buttons, "Agent" labels and "Draft ready" banners are still open. OPS-2 (orders commands, `order_stage`, Stages board) never started; it's on the board as waiting for Austin's go.
7. `agent_settings.worker_url` points at the `-dev.lovable.app` host (asked Lovable to explain, not change).

## Log
- 2026-10-03 02:40 UTC: AGENT-CONSOLE-1 sent to Lovable (`umsg_01m3zt4h12fpcaqf972g6h5hc9`, wait=false). Prompt: `claude/admin-ui/agent-console/lovable-prompt-01-agent-console-polish.md`. Build only, no publish.
- 2026-10-03 ~02:45 UTC: tried to add a step 9 "run ledger" (insert one `agent_runs` row per run) to the Quote and Orders Autopilot scheduled tasks. The app's permission check refused editing scheduled tasks from this chat. **Needs Austin's OK** (or he edits the tasks himself). Proposed text: see section below.

- 2026-10-03 ~02:52 UTC: **AGENT-CONSOLE-1 built** (commit `50668e8`, 13.3 credits). AdminLayout on /admin/agents and /admin/reply-responder; header autopilot pill + Refresh; 4 summary tiles; shadcn Tabs with `?tab=`; plain labels, QR/PP links, status badges; Needs-you cards with Approve / Open / Reject / Dismiss dialogs; Activity table with filters, dry-run toggle, Load more; readable Runs + empty state + last seen; Settings in 6 cards (all 12 fields, admin-only edits, Saved tick, validation); Health cards with Dismiss. Migration 0175 adds `'dismissed'` (reason in `rejected_reason`, actor in `approved_by`). Sidebar count now = pending_approval + blocked_by_policy. 5 test/probe rows dismissed (verified by SQL: 31 done, 5 dismissed, 0 waiting).
  - Approve no longer kicks the worker from the browser; the DB trigger `agent_commands_kick` does (on insert and on status → queued/approved).
  - Lovable couldn't sign in as staff, so clicks/responsive layout are unverified by eye.
- 2026-10-03 ~03:06 UTC: **AGENT-CONSOLE-1b** (commit `67e80dc`): email previews on a forced white surface; loads newest 500 commands + 200 runs + all waiting items, server-side Load more; worker-address note.
- **Not published.** Austin publishes, then checks /admin/agents as staff.

## Open items
1. **worker_url → production.** `agent_commands_kick` posts every command to `agent_settings.worker_url` = `https://project--29d6005c-…-dev.lovable.app/api/public/ops-worker`, i.e. the unpublished preview build executes live agent actions. After the next publish, switch it to `https://www.printpeppermint.com/api/public/ops-worker` (one SQL update) and watch the next autopilot command complete.
2. **Run ledger** (step 9 below) needs Austin's OK; editing scheduled tasks from chat was refused by the permission check.
3. **OPS-1 leftovers:** one-code-path refactor of admin Send/Resend/composer/options/proof upload; "Agent" labels and "Draft ready" banners on quote/order pages.
4. **OPS-2** (orders commands, `order_stage`, Stages board, orders settings): waiting on Austin's go. Proof upload is the Orders Autopilot's bottleneck.

## Proposed step 9 for both autopilot tasks
> 9. RUN LEDGER (Agent Console, Austin 2026-10-03): as the last step of every run, including quiet runs, insert one row with Lovable query_database (project 29d6005c-819c-4a6e-8805-422ccd239572): `insert into agent_runs (agent_name, started_at, finished_at, summary, new_quotes, replies, followups, staged, maydays, errors, data) values ('<quote-autopilot|orders-autopilot>', <run start>, now(), <one-line summary>, <new quotes sent>, <customer replies answered>, <follow-ups or nudges sent>, <items staged for a human>, <MAYDAYs>, <errors>, <jsonb details>)`. If the insert fails, note it in the report and carry on.
