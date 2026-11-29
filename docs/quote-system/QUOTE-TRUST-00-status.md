# QUOTE-TRUST · "the render is a starting point" · 00-status

Updated Thu 22 Oct 2026 ~06:18 UTC (Cowork, Austin chat). Rule: `claude/agent-ops/override-2026-10-22-render-is-a-starting-point.md`.

## Goal
Before paying, every customer understands: the AI render is a concept (guided by real photos from our materials library), a designer rebuilds the art as vector after payment, design rebuild + unlimited proof rounds are included (design is a loss leader), a call is there if email stalls, nothing prints until approval (or auto-approval after 7 days with a warning the day before), ship date comes after approval.

## Sent (build only, no publish; inside the 06:00–12:00 UTC window)
| Job | Lovable msg | Surfaces |
|---|---|---|
[line removed: company financials]
| QUOTE-TRUST-1b | `umsg_01m5h3mkmtft2tr0tjsxrn0nh9` | Payment success page; order confirmation email; proof-ready + revision emails; portal proof view + change-request placeholder; /how-it-works/proofing "From concept render to press-ready files" + 3 FAQ; copy sweep. |
| QUOTE-TRUST-1c | `umsg_01m5h3zg0efvjvrbq0515zzhcz` | Popover keeps the materials-library line, worded accurately ("guided by real photos from our materials library", not "trained on"). Austin confirmed removing the 2-rounds fine print. |
| PROOF-AUTO-7D-1 | `umsg_01m5h410h0f97bs5nf58nrgmk2` | Auto-approval 3 d → **7 d** (Austin: keep auto-approve, 5 or 7 days; 7 matches the published proofing page). Fixes the bug where the "auto-approves tomorrow" email went at day 7, four days after the 72 h auto-approval. Ladder: 24 h / 72 h / 6 d final warning, staff alert 6.5 d, approve at 7 d only after the warning. Migration goes live on save. |
Prompts: `claude/quote-system/lovable-prompt-QUOTE-TRUST-1.md`, `-1b.md` (1c and 7D are in the send log). Cost: $0 run cost; Lovable credits only.

## Pending
[line removed: company financials]
- **Austin: publish** (hard gate). The 7-day SQL change is live once Lovable saves it; the email ladder change in `send-reminders` deploys with the edge function.
- After publish: open a live quote at desktop and 360 px, light/dark; dry-run a quote-ready email; check one `awaiting_approval` order isn't auto-approved before day 7.

## Next step
Read the Lovable results; if builds pass, add them to the publish queue on the ACTIVE BOARD.
