# Override · 23 Nov 2026 · changes after approval / vendor release (Austin)

Source: Austin in chat, after PP-2026-0906 (Roberto). Hank printed an old package while the customer was still changing the art. RCA: claude/quality/version-drift-rca-2026-11-23.md.

## Rules (in force now, before the build ships)
1. **No print files to a vendor before the customer approves the proof.** No exceptions for rush jobs.
2. **Last call:** after approval, tell the customer when the files go to press. If a message comes in before release, hold the release.
3. **Any customer change after files reached the vendor is a change order:**
   - **Within 1 h:** Francis (or whoever owns the order) WhatsApps the vendor "STOP, do not print, reply printed / not printed". Email alone doesn't count; Hank doesn't read it reliably.
   - **No new files and no GO** until the vendor answers in writing. Log the answer on the order.
   - **Tell the customer:** "may already be on press; if not printed the change is free; if printed it's a reprint at the 40% whoops rate; we confirm within 24 h."
4. **Every GO repeats the exact file names + versions.** The vendor must repeat them back before printing.
5. **Every reprint gets a fault tag:** customer change after approval / our file error / vendor error / shared.

## Build
VERSION-LOCK-1 part A + B (CHANGE-AFTER-APPROVAL):
- last-call window;
- auto HOLD + vendor STOP buttons + a one-tap WhatsApp link on Francis's Today board;
- standard customer change-order message;
- approval disclaimer;
- fault tag on reprints.

Build-only tonight. Austin applies the SQL and publishes after 06:00 UTC 24 Nov.
