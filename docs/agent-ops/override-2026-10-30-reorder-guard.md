# Override · 30 Oct 2026 · Reorder guard: flag every reorder, the vendor matches last time, no release with a missing or drifting spec

Source: Austin, 30 Oct 2026 (Cowork), after PP-2026-0545. Extends `override-2026-10-29-reorders-match-spec-of-record.md`. Fold into standing-overrides at the next board run.

Austin, verbatim: "It would be very smart to have some sort of obvious label or notification… that alerts our Peppermint team (and more specifically the vendor) that this is, in fact, a reorder. They should check the artwork and reference the previous production plan. They should assume that we will produce it in the exact same way unless specifically specified otherwise." / "These just end up wasting time and money, and they take a very profitable order and make it into a loss… it's going to be the issue that kills us if this thing keeps scaling."

## Rules (for humans and agents, now, before the build is live)
1. **Ask before you build.** Before proof v1 and before any vendor assignment, check whether the customer has an earlier shipped order (same account, email, phone or team). If they do, record the answer on the order: reorder of PP-…, same build with new artwork, or new design. Never leave it blank.
2. **Reorder = last time's build.** Copy paper, thickness, colour, foils, edges, size and corners from the last shipped order (its as-built record or vendor build sheet, not the order-line title). Any difference needs the customer's written request linked on the order.
3. **The vendor is told.** Every vendor packet for a reorder starts with "REPEAT of PP-…" and lists last time's thickness and edges next to this time's.
4. **Thickness is a number; edges are explicit.** No build sheet goes to a vendor without a caliper (pt/mm/gsm) and an edge value (none is a value).
5. **Customer asks in any channel go on the order.** An SMS, email or chat asking about edges, thickness, paper, foil, size or "like last time" is copied onto the order and resolved (applied or "not a change") before release.
6. **Agents never override these checks.** Only Austin can, with a written reason.

## System
REORDER-GUARD-1/2: `claude/production/spec-of-record/00-status.md`.
