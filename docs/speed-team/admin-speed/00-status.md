# Admin Speed (Speed Team lane): status

Started Tue 6 Oct 2026 ~06:00 UTC, Cowork (Austin chat). Updated 08:40 UTC.

## Where it stands
**Built, verified in the DB, waiting on Austin's publish** for the front-end half. The database half is already live.

### Verified 08:35 UTC (as staff, under RLS)
| Call | Before | After |
|---|---|---|
| get_admin_dashboard | 8.7–10.9 s (always timed out at 8 s) | **89 ms** |
| get_proof_desk | 2–50 s | **1 ms** (38 orders, 1 quote) |
| order items by order | 2,038 ms | 25 ms |
| archived orders | 2,239 ms | 17 ms |
| bell | 525 ms | 3 ms |
| user_roles | 913 ms | 26 ms |
| orders list page (Lovable) | ~20 requests | 3–4 requests, 30–120 ms |
| quotes list page (Lovable) | unbounded + 25–30 requests | ~4 requests, 40–180 ms |

- **Snapshot:** `dashboard_snapshot` is refreshed by pg_cron every minute. The 3 variants take 0.8–1.4 s, the payloads are not zeros, and Lovable checked parity with a live compute.
- **Silent-zero guard:** keeps the last good payload and raises one alert an hour.
- **RLS fixes:** intact after the Part 0 migration (the `zz_*` policies and the initPlan wraps are in the repo).
- **net._http_response:** VACUUM FULL run by Claude at 08:33, 133 MB → 824 kB.
- **pg_cron:** 41 failures between 06:54 and 08:10 (during load and builds), **none since 08:10**. Keep watching.
- **Connections:** 37 of 60 (were 48).

## Jobs
- **ADMIN-SPEED-1** `9a98cc92` (40.1 cr): COMPLETE.
  - Snapshot, set-based rewrites, front end (retry rules, no hot-table realtime, per-card errors, "Updated X s ago").
  - Side effects: designers now see the proof desk and counts (a payment check blanked them before); `dash_health` is staff-only.
  - Open: the designer "My proofs" counts still use the old check (a one-line fix, if wanted).
- **ADMIN-SPEED-2** `46c71199` (26.8 cr): COMPLETE.
  - Layout frame mounts once; one badges call; orders and quotes server paging; lazy proof, editor and PDF.
  - No ChatLauncher or cookie banner on /admin.
  - Dropped 5 duplicate indexes, added an email-log trigram index, cron history kept 7 days.
  - Realtime removed for ticket_associations, financial_transactions and support_tickets.
  - Open: one failing test (`admin-shell-coverage`); quotes board view not touched.
- **ADMIN-SPEED-2b** `umsg_01m485ag5gefe966ekes90g61r` (sent 08:38): fix that test, and make sure Money/revenue still refreshes within about 2 minutes now that financial_transactions has left realtime.

## Waiting on Austin
1. **Publish** after 2b reports, then hard-refresh /admin.
2. **Email log** (415 MB, never purged): Lovable proposes a nightly move of rows older than 180 days to an archive table. Default: do it after the publish unless he says no.
3. **Compute upgrade:** not needed now. Recheck in 48 h; upgrade only if cron connection failures come back.

## Next
- After the publish: real-browser check of /admin as staff (load time, requests per idle minute, no "Couldn't load").
- Recheck pg_stat_statements top list in 24 h.

Rollback for the 6 Oct RLS changes: `rollback-rls-2026-10-06.sql`.
