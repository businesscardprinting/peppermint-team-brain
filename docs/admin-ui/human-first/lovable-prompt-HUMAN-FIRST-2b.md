# HUMAN-FIRST-2b · Agents sign their own notes; technical notes fold into an Agent log

BUILD only, do NOT publish. Code + one small additive migration (trigger) + a 30-day backfill of one column (reported). No cron, no AI, $0. A NEW job.

## Why
Bailey: "Did AI do this or am I doing it?" "The way the AI writes their notes… what does this mean?"

Audit (22 Oct):
- In the last 7 days, 1,516 internal quote notes and 498 order notes were posted under Austin's user with no `automation` tag.
- The Ops Bus handlers already tag their own posts (`threadPost` / `orderPostMessage`, `engine.server.ts` ~451). The untagged ones are `source = 'system'` inserts made elsewhere (scheduled agents and SQL helpers posting as Austin).
- `AgentPill` (`src/components/admin/AgentMarks.tsx:12`) only catches notes starting with 🤖. `OrderTeamThread.tsx:114` prefers the sender name, so these read "Austin".
- About 4 in 20 notes read clearly. Example: "🤖 Follow-up #2 sent · msg=f323b9d2-… · variant=2A · tz=unknown · quote-closer".

## 1. Find and tag every agent insert path
- Search code, SQL functions and edge functions for inserts into `quote_messages` / `order_messages` that set `source = 'system'` or post as the owner's user id without `automation`.
- Make each one set `automation = 'agent:<name>'` with a meaningful name (e.g. stall watchdog, follow-up timer, responder shadow).
- List every path you changed.

## 2. Safety-net trigger (migration)
- BEFORE INSERT on `quote_messages` and `order_messages`: when `is_internal`, `automation` is null, and the body starts with an agent marker, set `automation = 'agent:unknown'`.
  - Markers: 🤖 🤝 🧭 🏭 📦 🎨 🗄️ 📞 🖼 ↪, or "POSTURE", or "Stall Mayday".
- Backfill the same rule over the last 30 days. Report the counts per table.

## 3. Show who did it
- Every thread that shows internal notes (quote, order, `OrderTeamThread`, ticket timeline): a row with `automation LIKE 'agent:%'` shows the agent's display name with an "Agent" tag in light indigo, never "Austin".
- One name map in `src/lib/agents/agentNames.ts`:
  - `quote-autopilot` → "Quote Autopilot"
  - `quote-closer` → "Quote Closer"
  - `responder` → "Responder"
  - `plate-room` → "Prepress"
  - `orders-autopilot` → "Orders Autopilot"
  - `cowork-*` → "Austin's Claude"
  - `unknown` → "Agent"
  - other → title-cased name

## 4. Agent log (display rule only, no data change)
- In quote and order threads, internal notes are split:
  - **Shown to people:** notes by humans, plus agent notes with fewer than 3 technical tokens. Technical tokens are: uuid-like strings, `key=value` pairs, `msg=`, `inbox=`, `variant=`, `tz=`, run ids, and multiplier maths like "~3.0×".
  - **Agent log:** everything else, as one collapsed row, "Agent log · N technical entries". Open by default for the owner role; one click opens it for others.
- Customer-visible messages are never hidden or moved.

## Don't touch
What customers see, send paths' content, pricing, Stripe, publish, the sidebar.

## Tests + reply
- Tests:
  - each changed insert path sets `automation`;
  - the trigger tags a marked note and leaves human notes alone;
  - the name map;
  - the Agent log split (human note stays; the sample above goes to the log);
  - customer messages never move.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, the list of insert paths changed, the backfill counts, tests, and a one-line rollback.
