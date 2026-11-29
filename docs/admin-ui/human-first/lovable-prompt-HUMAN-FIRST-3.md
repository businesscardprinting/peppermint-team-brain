# HUMAN-FIRST-3 · One page pattern for every quote, order and ticket: Next step → one timeline → facts

BUILD only, do NOT publish. Front end + one read-only SQL view/function. No cron, no AI, $0 run cost. A NEW job. Run after HUMAN-FIRST-1a/1b/1c and HUMAN-FIRST-2a/2b/2c (it reuses `admin_ticket_timeline`, `cardText`, `owner_user_id`, the agent name map and the Agent log rule). If those aren't in the code, stop and say so.

## Why
Austin: "every interface should let a human or an agent quickly see what has happened, what needs to happen next, and which buttons to press to move it forward." Today the quote page stacks about 30 panels:
- 7 agent panels sit above the customer's request: AgentDraftBanner, AiDraftCard, IntentMismatchBanner, BoardStrip, PrecedentsCard, AgentCommandsCard, pinned rules shown twice.
- There are three separate histories: History, Agent activity, Agent journal.
- The Request has a raw JSON panel.

The order page has the same problem: three histories, the ship window shown three times, and raw `final_specs` JSON. Order detail is the team's most-used page (4,941 staff visits in 16 days).

## 1. `NextStepBar` (shared component, top of QuoteDetail, OrderDetail, TicketDetail)
- One dark rounded bar under the page title. It shows:
  - an avatar of the owner;
  - an eyebrow, "Next step · <your move, Name | Name's move | waiting on the customer | waiting on <vendor lane>> · due <time>";
  - one sentence;
  - a sub-line: what happens if nobody acts (e.g. "Quote Autopilot sends at 14:00; Hold stops the timer");
  - **one** primary button, plus "Hold" and "Hand to…" (pick a teammate; posts an internal note and sets the owner).
- Compute it in `src/lib/admin/nextStep.ts` from data already on the page, with deterministic rules, no AI. First matching rule wins:
  1. open MAYDAY or human-only hold;
  2. customer's message is the last one and unanswered → "Reply to <first name>" (owner from HUMAN-FIRST-2a's lane rule);
  3. owned Needs-you card → its `cardText`;
  4. quote drafted and not sent → "Check and send the quote";
  5. proof awaiting approval;
  6. order paid but not released → "Release to production";
  7. vendor readback missing;
  8. shipped → "Nothing to do · tracking <link>".
  - Each rule returns `{owner, sentence, due, primary:{label, href|action}, ifNobody}`.
- The primary button reuses existing actions (open composer with draft, open proof, release, etc.). It never adds a new action path.

## 2. One timeline
- New `RecordTimeline` component used on all three pages. It merges, in time order:
  - customer and our messages (all sources, as in HUMAN-FIRST-1a's `admin_ticket_timeline`; on quote/order pages include the linked ticket's `support_messages`);
  - call summaries from `customer_conversations` (Meet notes) linked to the customer, with "Open transcript";
  - human internal notes;
  - key events from `QuoteEventTimeline` / order activity (sent, paid, proof sent, approved, shipped);
  - agent actions as one-line entries, each with the agent name and an "Agent" tag;
  - the HUMAN-FIRST-2b Agent log row, collapsed.
- Each entry has: avatar, name, tag (Customer / Team / Agent / Internal note), time · channel, the text, and an optional "→ next" line when the entry handed something to someone.
- Filter chips: All · Customer · Team · Agents · Notes.
- The composer stays at the bottom: "Reply to <name>… (they see this)", Internal note, "Ask Bob to draft".
- This replaces, on these pages: History, Agent activity timeline, Agent journal, Conversations card, Activity log. Their components stay in the code. JournalCard and the gating audit move into the Agent log row (open by default for the owner).
- Rows from the customer portal are never changed: this is the admin page only.

## 3. Facts column, then More
- Right column, in this order:
  - Customer (who, company, one line of context, past jobs count);
  - What they want (specs in plain lines: no JSON);
  - Options / line items with prices;
  - Files and proofs (thumbnails).
- Everything else moves into one collapsed "More" accordion, in this order:
  - production plan, deadlines, vendor pricing, trade cost basis, production renders, financial history, print files, linked tickets, past jobs, pinned rules.
  - The founder-only items in it follow ADMIN-NAV-2 visibility.
- Remove from the top of the page:
  - AgentDraftBanner + AiDraftCard: the state moves into the NextStepBar sub-line.
  - IntentMismatchBanner: it becomes a timeline entry plus a NextStepBar rule if blocking.
  - BoardStrip, PrecedentsCard, AgentCommandsCard: moved under More / the Agent log.
- Raw JSON panels ("Raw data", vendor `final_specs`) are owner-only, under More.
- The ship window appears once.

## 4. Look and feel
- Match the "Quote page" artboard in Austin's canvas:
  - Inter;
  - soft 16–18 px radii;
  - black primary buttons with 44 px targets;
  - indigo only for agent entries, amber only for internal notes;
  - no colour used for decoration alone.
- Light and dark themes must pass contrast.
- Works at 1280, 1440 and phone width (Desk app): on phones the facts column stacks under the NextStepBar, before the timeline.

## Don't touch
Business logic, pricing, Stripe, send paths, customer portal, storefront. This is layout and reading only; every button calls an action that exists today.

## Tests + reply
- Tests:
  - `nextStep` rules, one per rule + priority order;
  - timeline merge order and de-dup;
  - filter chips;
  - every removed panel is still reachable under More or the Agent log;
  - owner-only JSON hidden for staff.
- `/desk-preview?view=record` frames: QR-2026-1553 (quote), the busiest open order, ST-261016-096 (ticket), as Bailey and as Austin.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, tests, a list of every panel and where it went, and a one-line rollback.
