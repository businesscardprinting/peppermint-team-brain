# Cowork UI/UX teardown → Peppermint (6 Oct 2026)

Source: 5 screenshots of the Claude desktop app (Cowork chat "Reducing $1000/day Claude costs") that Austin shared. Goal: steal what makes agent work feel calm and legible, apply where it pays off most in the Lovable app. Ties to Austin's standing ask that Peppermint's AI surfaces feel like a familiar extension of Claude.

## What Cowork does well (keep)
1. **Collapsed run summary.** One quiet line: "Ran 7 commands, updated tasks, loaded tools · 1 note". Detail is one click away, never in your face.
2. **Action cards with state.** Each agent step is a row: state icon (spinner → done clock; red triangle only on failure), plain verb + object ("Updated scheduled task: Taskmaster…"), right-aligned meta in muted text ("Every 2 hours"), chevron to expand.
3. **Live status with elapsed time.** "Working on it… · 52s", "Running a command… · 1m 8s". Human verbs, a ticking clock, and a stop button that replaces send while running. Waiting feels finite.
4. **Progress rail.** Right panel: numbered plan steps, then Outputs, then Context (project chip, connectors). Collapsible, toggled from the header.
5. **One side panel at a time.** Progress, browser and file previews share the same slot, so the main column never gets crushed.
6. **Neutral notice above the composer.** "Now using credits · resets Oct 8 at 7:00 AM" with an ×. Informative, not alarming, sits exactly where the next action happens.
7. **Composer anatomy.** One rounded field; + for attach; mic; footer meta row (Add folder · Auto · model/effort). Settings live next to the action instead of a settings page.
8. **Sidebar triage.** Unread (blue dot) vs Read groups, filter icon, "Show 13 more" collapse, account + plan pinned bottom.
9. **Breadcrumb title with switcher.** "Project / Chat title ▾" doubles as navigation.
10. **Hover-only metadata.** Timestamp + copy appear under a message on hover ("9 minutes ago").
11. **Restraint.** Near-monochrome dark, one warm accent, colour only for state. Matches Austin's rule: alerts only as loud as the real urgency.

## What Cowork gets wrong (don't copy)
- Rows stuck on "Updating scheduled task…" after the run moved on, and a warning icon with no reason text. Every state must resolve, and every failure says why in one line.
- Truncated titles ("Updated scheduled task…") hide the one word that matters. Truncate the meta, not the subject.
- Unlabelled icon clusters in the top bar. Fine for power users, bad for a first-day hire: give icons tooltips + an accessible label.
- Layout jumps when the side panel opens. Reserve the column or animate width.

## Where it lands in Peppermint (ranked by impact)
| # | Pattern | Peppermint surface | Status |
|---|---|---|---|
| 1 | Run summary + action cards + resolved states | `/admin/agents` Activity (group by run) and agent events inside admin quote/order threads | **UIX-1 built** (preview) |
| 2 | Live status + elapsed + stop | Admin agent runs in flight; later Studio V3 generation | UIX-1 built (no Stop on Activity: no cancel exists yet); Studio parked until PF-LIVE-6 settles |
| 3 | Neutral notice bar above composer | Admin quote/order composer (quiet hours, "customer last replied 3d ago", hold by another agent = one-voice) | UIX-1 built |
| 4 | Composer footer meta row | Admin composer: "Sending as Austin · info@mail.printpeppermint.com · email + portal" | UIX-1 built |
| 5 | Progress rail (steps · outputs · context) | Customer portal project/order page: stages, proofs/files, your specs | **UIX-2 parked**: ProjectDetail just changed in AUTH-LOCKOUT-1; send after publish |
| 6 | Unread/Read sidebar groups + "Show N more" | Admin quotes/orders lists, Mentions | Later (UIX-3) |
| 7 | Breadcrumb switcher | Admin record header "Customer · Company / QR-… ▾" | Later (UIX-3) |

Storefront is not touched: BN-6/7/7b own ProductDetailPage until BN-8.

## Log
- 2026-10-06 01:33 Berlin: teardown written. UIX-1 sent wait=false (`umsg_01m476kqarera97f57fxq4wg3x`), queued behind AGENT-WAKE-1.
- 2026-10-06: **UIX-1 done**, commit `45e77977`, 10.4 credits, preview only. New: `src/lib/admin-agent-ui.ts`, `components/admin/agent-ui/{AgentUi,ComposerNotices,ThreadEvents}.tsx`, tests, dev sample page `/dev/agent-ui` (noindex). Edited: AgentConsole, QuoteDetail, OrderDetail. 6 new tests + 52 contrast tests pass.
  - Not done: screenshots are from the dev sample page (Lovable can't sign in as staff); thread hold inferred from a running agent command (10-min window), no real hold record; quiet hours on quotes only (orders lack customer timezone); no Stop on Activity steps; step labels = action name + customer + number, not full sentences.

## Next
1. After Austin publishes: check `/admin/agents` Activity and one real quote thread by eye (light + dark).
2. Follow-up UIX-1b (small): real thread-hold record tied to one-voice protocol; customer timezone on orders; consider hiding `/dev/agent-ui` from production.
3. After AUTH-LOCKOUT-1 is published: send UIX-2 (portal progress rail).
4. UIX-3 (sidebar triage + breadcrumb switcher) when the admin quote page is quiet.
