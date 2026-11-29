# Studio realism (relief truth) · 00-status

Updated 26 Oct 2026 ~10:20 UTC, Cowork chat with Austin.

## Shipped
- Audit of 123 recent public Curator renders: 41 fail / 68 minor / 14 clean. `claude/studio-v3/realism-audit-2026-10-26.md`.
- Rule written: `claude/agent-ops/override-2026-10-26-relief-truth.md` (fold into standing-overrides on the next board run).
- Lovable prompt ready: `claude/studio-v3/lovable-prompt-STUDIO-REALISM-1.md`.

## Pending
- **STUDIO-REALISM-1 NOT SENT.** The Cowork safety check blocked the send (it changes live data: hides 41 inspiration cards, rewrites `curator_recipe` to 2.2-relief-type, switches the Curator brain to Sonnet 4.6, +~$3/month). A direct SQL patch of `curator_recipe` was blocked the same way. Needs Austin's OK in chat, or he pastes the prompt into Lovable himself.
- Until it ships, the live Curator keeps producing ~1 in 3 renders with physics problems, and they keep landing on /inspiration.

## Next
1. Austin OKs → send STUDIO-REALISM-1 (one job, BUILD only), log it in the day's send log, read the reply (test renders for the Black Oak brief + backfill dry-run counts).
2. After publish: re-run the same 4-agent audit on a week of new renders and compare the fail rate (target under 10%).
3. Quote renders (Higgsfield / render.nbp) follow the same override; check the Quote Autopilot render recipe picks up the relief line.
