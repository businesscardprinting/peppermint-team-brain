# Override 2026-10-28 · Claude tool names: letters, digits, `_` and `-` only. Never a dot.

Applies to: every Lovable prompt and every chat that adds or names a tool the model can call (Bob / staff assistant, Quote Autopilot routes, live chat, Studio, recipes, any `tools:` array sent to Anthropic).

## What happened
28 Oct 2026: Bob (staff assistant) failed every request with "Claude had a problem (400)" (Francis on PP-2026-0888, 08:41–08:42 UTC; last good run 04:23 UTC). Cause: VENDOR-ROSTER-1 added Bob tools `vendor.find` and `vendor.request_quote`, and HUB-TRACK-1 added `order.hub_eta`. Both builds named the tools after the Ops Bus actions. Anthropic's API only accepts tool names matching `^[a-zA-Z0-9_-]{1,64}$`, so one bad name rejects the whole request: 0 tokens, every user, every page. HUB-TRACK-2 (queued) adds `order.upgrade_advice`, which has the same problem. Fix: BOB-400-FIX-1 (`claude/team-agent-desk/lovable-prompt-BOB-400-FIX-1.md`).

## Rule
1. **Model tool names use snake_case:** `vendor_find`, `vendor_request_quote`, `order_hub_eta`. Ops Bus action names (`vendor.request_quote`, `quote.send`…) keep their dots. They're different namespaces. A prompt that says "Bob tool `x.y`" means the tool `x_y` that calls the Ops Bus action `x.y`.
2. **Every Lovable prompt that adds a model tool** must name it in snake_case and require the smoke test: one live model call that offers the new tool (status ok, input_tokens > 0). "Tests pass" doesn't mean "the API accepts it".
3. After BOB-400-FIX-1 lands, the unit test (every tool name matches the pattern, no duplicates) and the runtime guard (drop a bad tool and log it, never fail the run) are permanent. Don't remove them in later jobs.
4. **Diagnose Bob outages from `staff_ai_runs`:** `status='error'` with `input_tokens=0` across several users or records means the request itself is malformed (tool schema or system prompt), not the user's ask. Look at the last Lovable build that touched `src/lib/staff-assist/*`.
