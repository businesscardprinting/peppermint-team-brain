# Vendor release + routing: status (8 Oct 2026 ~09:00 UTC)
Owner: Austin. Rule: `claude/agent-ops/override-2026-10-08-vendor-routing-and-release.md`. Policy: `claude/policies/vendor-release-and-proof.md`. Files manifest: `claude/prepress/print-ready-package/manifest-2026-10-08.md`.

## Shipped today (live)
- `agent_settings.orders_package_autopublish` → **true** (08:34 UTC). 50 `order.publish_print_package` commands (`prf-import-publish-*`, notify_vendor false) published Hank/CLF packages; 0482 and 0678 were still retrying at 09:00 (DB "too many connections").
- 233 Drive files imported to the `files` registry (35 orders); 0645 (20 rows) and 0783 (7 rows) re-labelled as print files; 0766 W retrace v04.
- **Hank email** (info@, cc Francis) Gmail `1a11aa927240c44a`: full job list (automated vs designer), disclaimer, pre-plate check, CANCEL 0761 + 0730. **CLF email** `1a11ab07be4c5255`. **Francis summary** `1a11ab0514357023`. Vigor: none (no open jobs).
- 0761 items + header moved Hank → 4over; 0730 header fixed to 4over; portal CANCEL message for 0730; notes on both orders.
- `curation_knowledge` routing rule (source `austin-cowork-2026-10-08-routing`), `feedback_events` 805c32a1.

## Building (Lovable, BUILD only)
- VENDOR-NOTIFY-1 `umsg_01m4dar1yhetvbgke94t3d5pey` · VENDOR-ROUTE-1 `umsg_01m4datbm2fn6r4b3zktpfn7yy` (queued behind it).

## Pending
1. Read both Lovable reports; Austin publishes; then flip `vendor_auto_release.enabled` (default: lead flips 24 h after publish if the dry run looks right).
2. Watch Hank's reply ("which jobs still lack files") and his pre-plate screenshots: answer GO/FIX within ~2 h.
3. Francis: 0761 4over keyed 16PT Velvet vs 20pt soft touch (check); 0730 4over job #; 0783 Axiom by 16:00 UTC.
4. Designers: 0671 + 0643 laser file (Tom, Thu 16:00 UTC), RRPP-0469 (Tom, Fri 08:00), 0634 25 names (Aurora, Thu 12:00).
5. Austin: 0740 (20pt soft touch, flat + raised copper foil seal) sits at Hank. Pick: keep at Hank (same copper across both sets). Default: keep.
6. Security: some Drive folders still show an "anyone" organiser permission at shared-drive level (e.g. 0642 Print Ready Files) plus ex-staff accounts — Austin to finish the lockdown.
