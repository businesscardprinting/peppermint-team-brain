# BOB-400-FIX-1 · Bob is down for everyone: three tool names with a dot make Claude reject every request (400)

URGENT, small. BUILD only, do not publish (Austin publishes). Code only: no migration, no cron, no new edge function, no AI calls added.

## What's broken (diagnosed by Cowork, 28 Oct ~08:50 UTC)
Every Bob (staff assistant) run since this morning fails before the model reads a token: `staff_ai_runs` rows 08:41–08:42 UTC (Francis on PP-2026-0888) have `status='error'`, `input_tokens=0`, error "Claude had a problem (400)". Last good run 04:23 UTC.

Cause: Anthropic's Messages API only accepts tool names matching `^[a-zA-Z0-9_-]{1,64}$`. Three tools in `TOOLS` (`src/lib/staff-assist/engine.server.ts`) contain a dot, so the whole request is rejected with `invalid_request_error`:
- `vendor.find` and `vendor.request_quote` (added by VENDOR-ROSTER-1)
- `order.hub_eta` (added by HUB-TRACK-1)

## Fix
1. **Rename the Claude-facing tool names** to `vendor_find`, `vendor_request_quote`, `order_hub_eta`. Update every place that refers to the Claude tool name: the `TOOLS` array, the `switch (name)` cases in the tool runner, the dry-run preview branch in `runCalls` (`c.name === "vendor.request_quote"`), `needsGo` in `src/lib/staff-assist/core.ts`, the `ToolName` type, `FREE_TOOLS`/`STAFF_ASKABLE` lists if present, `stepSentence` in `answer.ts`, the `SYSTEM` prompt text (it says "call vendor.find" / "vendor.request_quote"), cost/estimate tables, tool-mode defaults, Go-card rendering, and the training docs (`src/data/training/assistant.md`, `admin.md`).
   - Do NOT rename the Ops Bus actions (`vendor.request_quote`, etc. in `src/lib/ops/*`, `agent_commands.action`). Those aren't sent to Claude and stay as they are. Only the Claude tool names change.
   - Saved Go cards / `staff_ai_runs.pending_state` may hold the old dotted names: when resuming, map `vendor.find`→`vendor_find`, `vendor.request_quote`→`vendor_request_quote`, `order.hub_eta`→`order_hub_eta` before running.
2. **Sweep every other Claude call in the repo** (Quote Autopilot routes, live chat, Studio, recipes, `supabase/functions/**`, anything passing `tools:` to Anthropic or `aiChat`) and fix any tool name that doesn't match the pattern the same way. List what you found in your reply.
3. **Guard so this can't ship again:** add a unit test that imports `TOOLS` (and every other exported Claude tool array you found) and asserts every `name` matches `/^[a-zA-Z0-9_-]{1,64}$/` with no duplicate names. Also add a runtime check in `streamTurn` (and the non-streamed call) just before the request: if any offered tool name fails the pattern, drop that tool, `console.error` it, and carry on, so one bad tool can never take Bob down again.
4. **Make the error diagnosable:** on a non-OK response in `streamTurn`, store the API's actual message in `staff_ai_runs.error` (e.g. `Claude 400: tools.21.custom.name: String should match pattern…`, first 300 chars). Staff-facing text: for 400 say "Bob hit a setup problem on our side, not your request. The team has been told." (no "try again in a minute", since a retry can't help); keep today's text for 429/5xx/overloaded.

## Smoke test (required before you reply)
- Run the new test.
- One live Bob call in the preview as an admin on order PP-2026-0888 with "What files are on this order?" → must return an answer (status ok, input_tokens > 0). Then one call that offers `vendor_find` ("who can make letterpress cards?") → tool runs.
- Reply with: commit sha, every file changed, the list from step 2, and both smoke results (run ids).
