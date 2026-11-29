# Plan · 7 Nov 2026: CEO dashboard, accountability, curation, Bob, team handoff

Austin, 7 Nov (Claude chat): asked for a daily prioritised CEO dashboard (Lovable or Cowork?), whether the team uses Today, a team email plus WhatsApp copy, curation and art-direction flows, a better Bob, a team handoff package mindful of tokens, Calendar for promises, and accountability for clients, vendors, team and Austin himself. "Give me a plan."

## 0. Facts (7 Nov 12:40 UTC)
- Today board: Francis uses it hard (306 views, 89 ticks). Bailey stopped ticking on 4 Nov. Tom and Aurora open it but work the queues directly. Daily ticks: 46 → 30 → 28 → 11. Details: `claude/command-center/today-board/00-status.md`.
- The 7 Nov board is flooded: 862 items, 709 of them old-ticket `lead_sla` rows. Fix written (TODAY-BOARD-LEADSLA-CAP-1); the send was blocked by the session permission check.

## 1. CEO dashboard: build it in Lovable, not as a Cowork task
**Pick: `/admin/today#austin` grows into the CEO view (server-side, $0 tokens/day), plus an optional short AI note.**
- What it shows, in this order:
  1. Money at stake today (quotes ≥ $1k awaiting decision, orders at risk).
  2. Promises due or broken (§2).
  3. Your decisions (Needs you).
  4. Calls today, with prep links.
  5. Who's waiting on whom.
  6. Yesterday's ticks per person.
- Why Lovable: the numbers already live in the DB, it refreshes every 30 min, the team sees the same truth, and there's no recurring tokens (rule 10).
- A Cowork morning task would cost tokens every day, run blind to the 30-min refresh, and live only in Claude.
- Optional AI layer: one "what matters most today" paragraph, written by the existing 01:17 UTC Taskmaster run (it already sets `next_best_action`). Sonnet, about $0.05–0.15/day ($2–5/mo). No new task.
- Build: one Lovable job (CEO-VIEW-1), about 5 credits, after the lead_sla fix.

## 2. Accountability: one "Promises" ledger
Every promise gets a row: who owes it (client / vendor / team member / Austin), what, to whom, due date, source (quote, order, call, email).
- Created automatically from:
  - quote follow-up dates (`followup_revisit_on`)
  - vendor ship and read-back dates
  - call action items (Meet notes)
  - staff typing "I'll send it Monday"
- Due today → Today board row for the owner. Overdue → chase:
  - client: friendly nudge drafted
  - vendor: Francis chase
  - team: their board plus Desk push
  - Austin: top of the CEO view
- Weekly scorecard per person and per vendor: promises kept on time %. That's the accountability number.
- Google Calendar: calls, ship dates, Hank deadlines and client promises are mirrored to Austin's calendar as 15-min "free" events with the link back. Server-side sync, no AI. One-way to start.
- Build: PROMISES-1 (table + rules + calendar mirror), about 6–8 credits. $0/day.

## 3. Human curation and art direction
- **Review Desk** in the admin (one queue):
  - Agents drop proofs, renders and visual pitches there instead of in chats.
  - Austin or Bailey reacts per image: ✓ send, ✗ redo + one-line note, ★ portfolio.
  - Notes are stored per decision and fed back into the art-director and finish-curation skills as examples ("Austin rejected: gloss over whole card; wanted dimpled thermo only on the S").
- Rule: nothing visual goes to a customer without a ✓, except low-value reorders.
- Heavy creative work (logo redraws, renders) stays in Cowork with Austin. The desk is only the approve-and-feedback surface.
- Build: REVIEW-DESK-1, about 6 credits.

## 4. Bob (the admin assistant)
Bob is weak because it has little context and few tools, not because of the model.
- Give Bob read tools: quote, order, customer history, catalog, price rules, and the standing overrides.
- Give it a retrieval index of ~40 canonical docs (policies, casebooks), not the whole project.
- Route it through our own API key:
  - Haiku for lookups
  - Sonnet only for drafts
  - daily cap $3, with an alert at 80%
- Scope: answer staff questions, draft replies for a human to send, find files. No sending, no pricing changes.
- Est. cost $0.50–2/day at the current team size.

## 5. Team handoff package
⚠️ This reverses the 1 Nov rule ("no Claude seats for staff, ever"). **Austin to confirm.** Then the override gets written.
- If yes, the package:
  - a Team-plan project "Peppermint Team" holding ~25 curated docs (brand voice, firewall, quote builder, QC, one-voice, finish curation), not the 891-doc project
  - 5 skills: brand voice, quote-builder, print-QC, art-director, firewall check
  - three 30-min trainings: Francis on ops, Bailey on calls and creative, Tom and Aurora on queues
- Token guardrails:
  - Sonnet by default; Opus only for art direction
  - the Team plan's per-seat usage limits act as the cap
  - no scheduled tasks on staff seats
- Default if Austin is silent: no seats; push the value into Bob (§4) and the Review Desk (§3).

## Order
1. Today: Austin approves the lead_sla fix. Then the team note goes out (draft in chat 7 Nov).
2. Mon 9 Nov: Soniquence check-in (calendar event + internal note set). CEO-VIEW-1.
3. Tue–Wed: PROMISES-1, then REVIEW-DESK-1.
4. Next week: Bob upgrade. Austin decides on team seats.
5. Fri 13 Nov: tick-rate review per person.
