# Prepress Desk: status

Set up 2026-10-03 ~17:05 UTC (Cowork, from Austin's voice brief on PP-2026-0755). Peppermint Pause added at ~17:20 UTC. Last checked 2026-10-05 02:55 UTC.

## Done
- Charter `claude/orders-autopilot/prepress-desk-charter.md`:
  - §2: the files-missing protocol
  - §3: the Creative Design Team upsell
  - §3b: the Peppermint Pause / Studio Notes
  - §5: cloud-first
  - §6: the Ask card
- Decision log: `claude/orders-autopilot/austin-decisions.md`.
- `claude/agent-ops/standing-overrides.md` top section: the Peppermint Pause.
- Orders Autopilot scheduled task prompt: overrides, then charter, then decisions. Cart orders are in scope, and it's bus-first.
  - Since 2026-10-05 it starts with the gatekeeper step.
- **Orders Autopilot no longer requires Austin's Mac.** Checked 2026-10-05: no bound device, no folders, runs in the cloud. Last run 01:54 UTC succeeded.
- **PP-2026-0755, Levi Flores / Eyevel:**
  - Proof v1 posted at 17:12 UTC Oct 3.
  - Studio Note sent as QR-2026-1282 at 17:14 UTC ($425 / $549 / $775, follow-ups stopped).
  - The order is now in production; artwork received.
  - QR-1282: still "quoted"; no reply from Levi yet.
  - Vendor RFQ raised Oct 3 17:27 UTC and still pending.
- **Lovable PRE-1 BUILT** (commit 41d509c). It covers:
  - the artwork_status lifecycle
  - the portal "We need your artwork" card, badge and pop-up
  - the safety-net email (cron live)
  - admin pills
  - `order.set_artwork_status` and `order.amend`
  - Studio Notes: table, command, card, tracking and admin, plus the 0755 → QR-1282 row

  There's no customer bell (skipped).
- **Lovable PRE-1b BUILT** (commit 71dcc56):
  - sample kits and gift cards excluded
  - proofs and production files count as artwork
  - an email guard
  - 11 tests passing
- **DB side is live and verified:**
  - 0 reminder emails ever sent
  - every paid order since Oct 1 has the correct artwork status
  - PP-2026-0761 (Dustin Colgate) has files: received

## Open
- [ ] **Austin: publish.** As of 2026-10-05 02:55 UTC the front end is NOT live: `www.printpeppermint.com/api/public/agent-upload` still returns the homepage. Until he publishes, these can't be seen or used on the live site:
  - the portal artwork card and badge
  - the Studio Note card
  - the admin pills
  - the agent upload route
- [ ] After the publish:
  - point the Orders Autopilot at `order.set_artwork_status`, `order.amend` and `order.studio_note`
  - run one live end-to-end test order

  None of these commands have been used yet.
- [ ] Backups: confirm the Lovable Cloud/Supabase backup level, and add a nightly off-site dump.
- [ ] Fold charter §2/§3b into playbook v0.
