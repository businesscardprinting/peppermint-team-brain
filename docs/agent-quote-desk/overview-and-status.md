# Agent Quote Desk: overview and status

Built 2026-09-29 (Lovable project `29d6005c-819c-4a6e-8805-422ccd239572`). Lovable build prompt: `claude/agent-quote-desk/lovable-prompt-agent-quote-desk-2026-09-29.md`.

**Next phase (written 2026-10-04, not sent):** `lovable-prompt-AGENT-DESK-2-studio-trade-limits.md` (Studio for agents, Peppermint Trade keys, render limits) and `lovable-prompt-AGENT-DESK-3-ucp-google-checkout-PLAN.md` (Google UCP, plan mode). See the 2026-10-04 section at the end.

## What it is
A public, no-login quote desk for other people's AI agents. An outside agent finds us, talks to our studio desk agent (Claude, Anthropic direct), gets spec advice checked against our production rules, attaches artwork, and submits a real quote for its human. After that it follows the thread (options, tiers, the render, the checkout link) and can reply.

## Endpoints (on www.printpeppermint.com once published)
- MCP (Streamable HTTP): `/api/public/agent-desk/mcp`, server `print-peppermint-quote-desk`
- REST: `/api/public/agent-desk/v1/<operation>`
- OpenAPI: `/api/public/agent-desk/openapi.json`
- Index: `/api/public/agent-desk/`
- Discovery: `/.well-known/agent-card.json`, `/.well-known/mcp.json`, and the "For AI agents" section in `llms.txt`
- Human docs: `/agents` (footer link "For AI Agents"; one-line pointer under the /custom-quote submit button)
- Webhook dispatcher: `/api/public/agent-desk/webhook-dispatch` (cron every 2 min, private key)

The existing customer MCP server (`/functions/v1/mcp`, OAuth, `print-peppermint-studio`) is unchanged.

## Tools
`get_studio_capabilities` · `talk_to_studio` · `attach_artwork` · `submit_quote_request` · `get_quote_status` · `send_quote_message` · `check_spec`

## How it plugs into the Autopilot
- A submission becomes a normal `quote_requests` row: `quote_origin='agent'`, `status='new'`, `source_page='agent-quote-desk'`, `flow_type='other'`. The structured brief goes in `specs`, and artwork in `file_urls`.
- The Quote Autopilot processes it like any other quote. See section 10 of `claude/quote-autopilot-playbook.md`.
- The human receives the normal confirmation email, plus a line saying their assistant sent the request.
- Their agent reads customer-visible messages, options and attachments through `get_quote_status`, and gets a signed webhook if it gave a `callback_url`.
- Tables: `agent_conversations`, `agent_conversation_messages`, `agent_webhook_deliveries`. RLS: staff read only; all writes are server-side.

## Guardrails
- Access is a per-conversation token (only its hash is stored). Rate limits run through `sn_rate_limits`.
- Consent flag is required to submit.
- SSRF-hardened fetch for artwork and callbacks.
- zod validation shared across MCP, REST and OpenAPI.
- Intake agent: no custom pricing (Quick Ship "starting from" anchors only), never mentions vendors or margins, treats agent input as untrusted, flags injection attempts. A conversation is blocked at 3 flags, with an admin notification.

## Status (2026-09-29, late)
- **Live on www.printpeppermint.com** (deployment fdcef146). Checked from outside:
  - the agent card, mcp.json, the index and openapi.json all return JSON
  - `/agents` returns 200
  - llms.txt has the "For AI agents" section
  - MCP `tools/list` returns all 7 tools
  - `check_spec` blocks a foil QR code and edge paint on rounded corners
  - `talk_to_studio` gave expert advice and asked sensible questions
- Test quote QR-2026-1210 is archived. The live verification conversation is closed.
- The first publish attempt didn't go live; the second one did. Lovable was also asked to look into why publishes sometimes fail silently.
- Open follow-ups:
  - The backend still has `EDGE_TREATMENT_MIN_PT = 32` in `supabase/functions/_shared/production-rules.ts`, and `wedding-intelligence.ts` tells people edge painting needs 32pt+. Both contradict the house law "edge paint has no 32pt minimum". The desk itself is fixed.
  - Agent uploads skip the browser-only image conditioner. Originals are kept, and conditioning happens when staff open the file.
  - Ad attribution isn't recorded on agent quotes.
  - Confirm the admin Agent pill and filter visually.
- Usage audit 2026-09-30: 13 conversations / 39 messages, all testing on 9/29; no real outside traffic yet.

## Future (not built)
- Studio concepts for agents → **AGENT-DESK-2**
- Agent checkout (payments protocols) → **AGENT-DESK-3** (Google UCP)
- API keys for repeat B2B procurement bots → **AGENT-DESK-2** (Peppermint Trade keys)
- Reorders over the desk.
- Link to the sourcing-broker idea.

---

## 2026-10-04: AGENT-DESK-2 and AGENT-DESK-3 written (not sent)

Austin's brief (in Cowork chat):
- Be one of the first printers with a free public MCP that gives outside agents the full creative pitch: materials, recipes, Studio concepts, mockup renders and a link the human can pay from.
- Merge the trade program into it.
- Support Google UCP.
- Get listed in the Claude directory.
- "We don't want to open it up to a million robots using our stuff and burning my credits."

**AGENT-DESK-2** (`lovable-prompt-AGENT-DESK-2-studio-trade-limits.md`): build, no publish.

Access levels:
- **L0 Open:** text and library only.
- **L1:** the human confirms email by code or link → 1 concept round and 2 mockups.
- **L2:** a quote submitted → +1 round and +3 mockups, plus 1 vector rebuild.
- **L3:** a paying customer → 10 mockups a day.
- **Trade keys:** 15, 40, 100 or 250 mockups a month by tier.

Limits:
- Per-human ceiling: 6 mockups per 24 h and 15 per 30 days.
- Daily budgets: $20 public and $30 trade, also counted inside Studio's $150 cap.
- Agent renders pause when Studio passes 80% of its cap.
- Four kill switches.

What else it builds:
- One `agent_desk_take` / `agent_desk_settle` gate on every paid call.
- New tools: materials and recipe library, `create_concepts`, `render_print_mockup`, `refine_concept`, the board, usage and limits, the trade application, and a vector rebuild tool (off until Plate Room exists).
- The `/board/:token` page (built on `sn_shares`).
- The `/trade` page and staff approval.
- `/admin/agent-desk`.
- Directory readiness: annotations, no instructions in tool descriptions, privacy section, no redirect.

Worst-case AI spend is about $50/day.

**AGENT-DESK-3** (`lovable-prompt-AGENT-DESK-3-ucp-google-checkout-PLAN.md`): plan mode only.
- UCP native checkout for `merchant_products` marked `ucp_eligible`.
- Google Pay token processed through Stripe; orders created by the existing order-creation function (status: awaiting artwork); order lifecycle webhooks.
- $400 order cap, because the clickwrap evidence is weaker.
- **Austin must fill Google's UCP interest form** (Merchant Center 129103448) to get the sandbox.

**Directory policy findings (2026-10-04):**
- Anthropic's Software Directory Policy §4 excludes connectors that execute financial transactions or generate AI images/video/audio. The exception is design software creating design assets and mockups, as long as standalone image generation isn't its primary service.
- AGENT-DESK-2 keeps payments on our own checkout, pressed by the human on the board, and makes renders print mockups that only run from a spec that passed `check_spec`. Approval still isn't guaranteed.
- The public desk is authless (allowed). Trade keys are fine for API and custom connectors; a directory-listed trade connector would need OAuth (future).
