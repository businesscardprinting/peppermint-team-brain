# Firewall leak to a customer · PP-2026-0604 Weston · 13 Oct 2026

Owner: Cowork (Austin chat). Thread hold on the order until 14 Oct 15:00 UTC (internal note `8d6d47fe`).

## What happened
- 12 Oct 21:07 UTC, Orders Autopilot run 214: told Weston the box was "clearing its last customs check (duties are already paid on our side)" and ships "the moment it reaches us".
- 13 Oct 14:57–14:59 UTC, run 231: two attempts blocked by policy (unopened customer image, not the firewall), third sent: "waiting on its customs release... production partners we manage".
- 15:04 UTC, Weston: wants 500 remade now and expressed; "if I knew I was dealing with a third party, I could have just found the source myself." He's at a law firm (weston@tmlinjurylaw.com). Stall MAYDAY fired 14:44 (alarm words).

## Shipped
- 13 Oct ~15:10 UTC: 42 terms added to `agent_settings.banned_terms` (now 50), live for every agent message. Thread hold on 0604. Inbox notes to orders-autopilot `91730a12` and all `57c63873`. curation_knowledge `7c8a105a`; feedback_events `02752593`. Canonical policy `claude/policies/customer-status-updates.md`.
- FIREWALL-STATUS-1 sent to Lovable `umsg_01m4tx5h0ye0kree5941gyrmb6` (BUILD, no publish).
- 18:01 UTC: no answer from Austin on ask `627d358b` → default applied: **reply B sent** (portal msg `1eff8b3d`, cmd `bcfb3bfb`; the portal post logged no email, so also emailed from info@ in Gmail thread `1a131f1d3db47aea`, msg `1a1366e0aaab87e6`). Ask marked dismissed with the note; internal notes `7e2eb88b`, `aade26d5`.

## Promise on record to Weston
Update on Thu 15 Oct. If the cards aren't on their way to him by Fri 16 Oct: remake 500 and Next Day Air, on us. No discount, no sourcing explanation.

## Pending
- Thu 15 Oct update to Weston, firewall-neutral, from the thread owner (hold expires 14 Oct 15:00 UTC; Orders Autopilot owns it after that, per the policy).
- Fri 16 Oct: if box not at hub, tell CLF to start the rerun (vendor message only).
- Austin publishes FIREWALL-STATUS-1 once built; any migration/edge parts in the 06:00–12:00 UTC window.
- Fold the standing-overrides block (inbox `claude/command-center/inbox/2026-10-13-firewall-status-updates.md`).
- Gotcha for the orders lane: `order.post_message` on 0604 didn't email the customer on 12 Oct 21:07 or 13 Oct 18:01 (no email_send_log row), while 14:59 did. Check why before relying on portal posts to reach him.

## Next step
Thursday 15 Oct update to Weston with box status, in the neutral format.
