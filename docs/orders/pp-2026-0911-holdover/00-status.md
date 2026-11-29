# PP-2026-0911 / 0912 · Gillian Gagnard (Buttercake Bakery) · unneeded holdover · status

Owner: Cowork (Austin chat, 30 Oct 2026 ~07:40 UTC). Customer thread: Francis ("on it" 07:35 UTC).

## Finding
- **0911:** Flat Spot UV Business Cards, 1,000 × 2.5 in square, 16pt silk, spot UV front. $149, paid 25 Oct by cart checkout. 4-day product. Keyed at 4over J6699139247; window Oct 27–Nov 5; not shipped yet.
- **0912:** holdover child (1 set, 100 × 16pt matte, `holdover_meta.source = checkout`, $20/set per meta, `order_kind = holdover`), status awaiting_art. It was never keyed. The agents put it on page 2 of her proof and pinged Francis to key it on 26, 28 and 29 Oct.
- **Root cause:** `isHoldoverEligible(text)` in `src/lib/holdover/eligibility.ts` (and SQL `holdover_eligible`, `holdover_quote_offer`) only regex-matches "business card / cards". It never checks turnaround or Quick Ship. `holdover_settings.eligible_families` includes the catch-all "business card". This breaks the 18 Oct rule (holdovers only on 3-week custom).
- **Charge unclear:** `pending_checkouts` for session cs_live_b1ux… holds only the $149 line, and `total_amount` = 14900. So the $20 may never have been charged. Same pattern on PP-2026-0894 → 0895 (that one is a legit 15-day custom order). The Stripe receipt couldn't be fetched (robots), and no Stripe email turned up in info@.
- Holdovers to date: 0837 (test, cancelled), 0871 / 0877 (staff comps), 0895 (checkout, custom 15d, OK), **0912 (checkout, Quick Ship 4d, the bug)**.

## Shipped (30 Oct)
- Lovable **HOLDOVER-SCOPE-1** `umsg_01m65wkm3re1cvy7a7j4bk1scr` (build only).
- Rule: `claude/agent-ops/override-2026-10-30-no-holdover-on-quick-ship.md`.
- Email to Francis (Gmail `1a18bca47ee2d98b`): don't key 0912, cancel it, customer note draft, refund only if Stripe shows $20 (Austin).

## Blocked from this chat (DB writes refused by the permission check)
- Internal notes on 0911/0912 and the `agent_inbox_notes` to orders-autopilot / quote-autopilot / all. Next chat with DB write access: insert them. The text is in the override file.

## Pending
1. HOLDOVER-SCOPE-1 build report: the Stripe answer for 0911 and 0894; then Austin publishes.
2. If $20 was charged on 0911 → Austin refunds in Stripe; Francis adds "We've refunded the $20." to the note.
3. Francis cancels 0912 and posts the note to Gillian on 0911.
4. Tracking to Gillian when 0911 ships (by Nov 5).
