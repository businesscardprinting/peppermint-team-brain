# HUMAN-FIRST-2a · Every Needs-you card gets one owner and a plain sentence; the old backlog moves out of the way

BUILD only, do NOT publish. One additive migration + a one-time backfill (reported). No cron, no AI, $0 run cost. Run after HUMAN-FIRST-1b. A NEW job.

## Why
- Bailey works the Agents tab one card at a time and can't tell which cards are hers.
- Audit (22 Oct):
  - `agent_commands` has no owner column, so all 190 open cards belong to nobody and everyone sees all of them.
  - 61 of 80 pending and 79 of 110 blocked cards are older than 3 days.
  - The text is generic, e.g. "Ask QR-2026-1435. Needs a person to review it.", while the real question sits in the payload.
- Austin's rule (`claude/agent-ops/override-2026-10-22-human-first-admin.md`): one owner per card, plain words, never a button the person can't press.

## 1. Owners (migration, additive)
- `agent_commands`: add `owner_user_id uuid null`, `lane text null`, `stale_at timestamptz null`.
- New table `agent_lane_owners (lane text primary key, user_id uuid not null, updated_at)`. Owner-editable, staff-readable. Seed:
  - `customer` → Bailey
  - `production` → Francis
  - `prepress` → Tom
  - `founder` → Austin
- BEFORE INSERT trigger `agent_commands_assign_owner`. It is a pure SQL rule; it does not call TypeScript `routeOwners()`. Rules in order, first match wins:
  1. `founder` lane, if any of these hold:
     - money (same test as `releaseGate`'s `isMoney`: `quote.set_discount`, `refund*`, `order.amend` over $700, `payload.money = true`);
     - action `ask` or `order.spec_drift_decision`;
     - a policy reason that is banned words, firewall or missing fine print;
     - any payload text matching refund / credit / chargeback / discount / Stripe.
  2. `production` lane: action starts with `order.`, `vendor.`, `ship`, `po.`, or the command concerns a stall or vendor readback.
  3. `prepress` lane: action starts with `proof.`, `plate`, `file`, `prepress`, `artwork` and there is no customer-facing text. If the order has a designer, that designer owns it instead of the lane default.
  4. `customer` lane: `thread.post`, `quote.*`, `ticket.*`, `chat.*`, follow-ups.
  5. Otherwise `founder`.
  - Set `lane` and `owner_user_id` from `agent_lane_owners`.
- Backfill every open (`pending_approval`, `blocked_by_policy`) row with the same rule.
- Report the mapping table you implemented (action pattern → lane) and the counts per lane.

## 2. Plain card text (no AI, templates)
`src/lib/agents/cardText.ts`: `cardText(cmd, linked) → { who, what, why, primary, secondary? }`.
- **who:** customer full name @ company (from the linked quote/order/customer), then the QR/PP number. Never just a number.
- **what:** the payload's question / title / pick first, then the bat-signal card title, then a present-tense template ("Reply waiting to send", "Quote waiting to send", "Proof waiting for approval").
- **why:** a plain map of reasons:

| Reason | Shown as |
|---|---|
| unopened files | "1 attached image nobody has looked at" |
| banned word | "uses the word 'margin', which customers must never see" |
| vendor readback missing | "the vendor hasn't confirmed, so we can't promise a date" |
| missing fine print | "missing the 'Assisted by AI' line" |
| anything else | "a house rule stopped it: <rule name>" |

- **primary:** the one button this viewer can press (from HUMAN-FIRST-1b's rules). If there is none, the card is not shown to them (it is Austin's).
- Use it on Needs-you cards, in action notifications and in the team email. Raw payload stays under "Technical details", visible to the owner role only.

## 3. Stale, not deleted
- One-time and ongoing rule: rows in `pending_approval` / `blocked_by_policy` older than 7 days get `stale_at = now()` and leave every person's list. A row is never marked stale when:
  - it's in the founder lane with money;
  - it's linked to an open MAYDAY stall signal;
  - the customer's message is the last one on the linked quote/order.
- Apply it on read: the list queries filter `stale_at is null`; a small SQL function sets `stale_at` when the list loads. No cron.
- Austin's view shows "Stale · N · review", where he can un-stale a row or dismiss it.
- Do NOT touch `order_stall_signals`. Stall MAYDAYs are live emergencies (59 open, all on open orders).

## Don't touch
Release rules from HUMAN-FIRST-1b, stall computation, RLS, customer-facing text, pricing, Stripe, publish.

## Tests + reply
- Tests:
  - each assignment rule plus the fallback;
  - money and `ask` always go to founder;
  - backfill idempotent;
  - `cardText` per reason;
  - a card with no pressable button is hidden for staff and shown for the owner;
  - the stale rule's three exceptions.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, migration, the mapping table, open counts per lane before/after stale, tests, and a one-line rollback.
