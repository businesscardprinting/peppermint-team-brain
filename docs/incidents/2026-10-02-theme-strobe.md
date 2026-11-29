# ARCHIVED to Google Drive — stub

This doc was moved out of the project on 2026-10-05 (housekeeper run 22:47 UTC) to keep the project under its size cap. Nothing was lost: the Drive copy was checked byte-for-byte before this stub replaced it.

- **Original path:** `claude/incidents/2026-10-02-theme-strobe.md`
- **Drive id(s):** `1KnmAfy1plur52RbMVNl9PPx8cxi-PNYc`
- **Drive folder:** Peppermint Project Archive › 06 research, plans and status
- **What it was:** Incident record, light/dark theme strobe (2 Oct): likely cause a reload loop with no hard stop + light flash per load; fix commit 653158e6 (one theme writer in `src/lib/theme/`, head boot script, circuit breaker, ≤1 auto reload/minute, guard tests).
- **Open items at archive time:** fix was built on preview, waiting for Austin's publish; after publish, watch diagnostics for `theme_flap_blocked` / `theme_foreign_write` in the first week.

To read it: `mcp__Google_Drive__download_file_content` with the id (returns base64). To restore it: decode and `project_write` the full text back to this path. Index: `claude/housekeeping/index-2026-10-05.md`.
