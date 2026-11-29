# HUMAN-FIRST-1b · Needs-you cards stop lying, and people only see buttons they can press

BUILD only, do NOT publish. Code + one additive migration (one SECURITY DEFINER function). No cron, no AI, $0 run cost. A NEW job.

## Why (Bailey, 22 Oct)
"It says the order is being held, release it. And I go to check on it and I don't understand what needs to be released and how I release it."

Audit:
- `approve_agent_command` succeeds, then the worker throws `unknown action` for `ask` and `order.spec_drift_decision`. Neither has a handler in `src/lib/ops/registry.server.ts`; the throw is in `src/lib/ops/engine.server.ts` ~1270.
- 7 of 7 staff approvals in 14 days failed that way while the toast said "Approved — sending now" (`src/components/admin/AgentMarks.tsx:76`, `src/pages/admin/AgentConsole.tsx:246`).
- `releaseGate()` (`src/lib/agents/release.ts`) makes Release admin-only, so Bailey sees a greyed-out "Release and send" on most cards.
- 76 of 110 blocked cards say "Customer sent files the agent hasn't opened". `evaluatePolicy` checks `agent_unopened_inputs` (unresolved `agent_trace_steps`) before `approved_at` (`engine.server.ts` ~1182), so a released child is blocked again unless those steps are resolved.

## 1. No button for an action nobody can run
- Add a static, client-safe list `src/lib/ops/handledActions.ts` (plain string array) of every action that has a handler. Don't import `registry.server.ts` into client code. Add a test that the list equals the registry's keys, so they can't drift.
- On Needs-you cards (`src/components/admin/agents/NeedsYou.tsx` and anywhere `AgentMarks` renders approve/choice buttons), render Approve/choice buttons only when the action is in the list. Otherwise show one line, "Needs Austin · this needs a decision the system can't carry out yet", with the payload's question/title in plain text above it.
- `ask` and `order.spec_drift_decision` stay unhandled in this job: they show as "Needs Austin" cards in Austin's view only. Several of these carry refunds, credits, add-on billing or vendor cost text. Do NOT re-queue or re-run any old failed rows.

## 2. Toasts tell the truth
- In `AgentMarks.tsx:76` and `AgentConsole.tsx:246`, replace "Approved — sending now" with "Approved · queued".
- Then watch that command row's `status` for up to 60 s and update the same toast:
  - **done** → "Done: <plain result, e.g. 'reply sent to Georgia'>";
  - **failed** or blocked → "Didn't go through: <reason in plain words>", and leave the card in place.
- Never claim "sent" before the row says so.

## 3. Hide what you can't press
- If `releaseGate()` says the viewer can't release, don't render a disabled Release button. Show one line instead: "Needs Austin · <the reason in plain words>". Add a quiet **Ask Austin** link that posts a mention note on the linked record through the existing mention/notify path.
- Banned-word holds (e.g. "margin"): show the word in its sentence and a button **Edit the text** that opens the record's composer with the draft. Release stays admin-only.

## 4. "Unopened files" can be cleared by any staff member who actually looked
New migration: `staff_open_and_release(p_command_id uuid, p_file_ids uuid[])`, SECURITY DEFINER.
- Requires `_agent_is_staff(auth.uid())`.
- Loads the command. Allowed only when the ONLY policy reason is the unopened-files reason: no money (`releaseGate`'s money test, mirrored in SQL), no banned words, no firewall flag, no missing fine print, no other reason. Otherwise raise "needs Austin".
- Marks the matching unresolved `agent_trace_steps` / `agent_unopened_inputs` rows for those files as opened by this user (the same columns the agent's own "open" step sets), at `now()`.
- Then calls the existing `release_blocked_command` path with a note: "Files opened by <name>".
- Writes an audit row: who, which files, when.
- The client can't stamp this itself: no direct UPDATE of `policy_result` from the UI.

Card UI for this reason:
- A thumbnail strip of the attachments. Clicking one opens it (signed URL) and records it locally as viewed.
- Once every attachment has been viewed, the button **Looked at it · send the reply** enables and calls the RPC.
- Secondary: **Edit reply first**, which opens the record's composer with the draft.

## 5. Card titles in the present tense, for open cards only
For cards that are still pending or blocked, derive the title from the state: "Quote waiting to send", "Reply waiting to send", "Proof waiting for approval". Leave `labels.ts` history labels unchanged, so finished items still read "Quote sent".

## Don't touch
Customer portal, send paths' content, pricing, Stripe, publish, the assistant, the sidebar, RLS on `agent_commands`.

## Tests + reply
- Tests:
  - `handledActions` equals the registry keys;
  - no Approve on an `ask` card;
  - the toast doesn't say "sent" until status `done`;
  - a non-admin sees "Needs Austin" instead of a disabled button;
  - `staff_open_and_release`:
    - refuses money, banned words, and a mixed reason list;
    - refuses a non-staff caller;
    - resolves the trace steps, so the released child isn't re-blocked;
    - writes the audit row.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, migration, tests, how many open cards now show "Needs Austin" vs a working button for Bailey, and a one-line rollback.
