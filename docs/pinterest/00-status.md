# Pinterest: status

Owner: social poster lane (`trig_01Y7DK2aqmBx2k73hzae6iZ8`, 13:07 UTC daily, Sonnet) posting from `publish_queue` via Composio `pinterest_resist-anat` (@printpeppermint, BUSINESS). Strategy: `claude/pinterest/pinterest-engine-playbook-2026-09-29.md`. Cadence rule: `claude/agent-ops/override-2026-11-01-social-bots-one-per-day.md`.

## 1 Nov 2026 (~22:40 UTC 31 Oct, Cowork; Austin: "pinterest reconnected now, make sure those are posting each day at an appropriate volume")
**Shipped**
- Site OAuth (`pinterest_oauth`) reconnected by Austin 31 Oct 22:27 UTC: access to 30 Nov, refresh to 30 Dec.
- Gap 30–31 Oct: the poster's runs succeeded but posted nothing although 5 pins were due with attempts 0. Composio connection active, links 200, images 200, and a manual test post worked (pin 543106036340865321, row 361d274d, posted 31 Oct 22:30 UTC). Run logs aren't readable, so the exact skip reason is unknown; the new prompt removes any reason to skip ("must post when the gate returns due rows").
- Fixed row 635b053f (pin_video) destination `feed` → board 543106105003299127 (from its payload).
- **Cadence: 2 pins/day** in the one 13:07 run (gate counts per channel per UTC day). Low-queue warning when < 10 left.
- **Re-grade of the 71 held pins (Austin's 23 Oct hold):** links (55 unique) all 200, all images fetched and checked on contact sheets, copy scanned for banned words / "Print Peppermint", boards numeric.
  - **64 released** to cc_queued, payload.regrade note, error_detail `regraded 2026-11-01: released`.
  - 7 notecard titles/descriptions rewritten for search (they read "Illuminated initial, cobalt Notecard" / "The ref was…"); 3 run-on descriptions fixed (1f7ee335, 2bbc363f, ac0d31d9); product_family fixed on 3 (289aab0d posters, fb8de422 + b51ac3ab boxes).
  - **4 rejected → cc_blocked** (`error_class regrade_reject`): f909aac7 (AI-looking person, Backrooms), 140bce26 (AI gaming-desk scene), 47df4583 (AI-looking poster line), abec5930 (empty box interior, weak).
[line removed: personal]
- **Schedule:** 69 rows (5 already queued + 64) at 13:00 / 13:05 UTC daily, 1 Nov → 5 Dec, families interleaved, same case study never back-to-back. Seasonal: Hanukkah wrap 21 Nov, Lunar New Year pieces through Nov.
- Backup before changes: `publish_queue_pinterest_backup_20261101` (171 rows; taken after the 361d274d post + 635b053f board fix). Rollback: restore status/scheduled_at/hold_until/payload/product_family/error_detail by id.
- **Analytics sync broken since 9 Oct:** cron `pinterest-sync-daily` calls the function with apikey only; `requireCaller` staffOnly → 401 `sign_in_required` (manual run 22:37 UTC). No metrics ever written. Also the function only reads the old `pinterest_pin_queue`, not `publish_queue`. Sent **PINTEREST-SYNC-FIX-1** (umsg_01m6a1rhe2ewxs616j489t05ck): scheduler auth, sync publish_queue pins too, only bump last_sync on success, run once and report.

**Pending**
- Austin: post the 3 wedding-exploration pins or not.
- PINTEREST-SYNC-FIX-1 reply / deploy; then confirm `pinterest_pin_metrics` fills after the 05:40 UTC run.
- Old site drip `pinterest-publish-drip` cron stays inactive (posting is the Cowork poster now).

**Next**
- Refill before ~25 Nov (queue runs out 5 Dec at 2/day): weekly creative batch per the playbook (real photography first; AI concepts a minority and labelled).
- Once metrics flow: Sunday read of top pins by outbound clicks/saves; winners get new variants.
