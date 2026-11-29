# Incident: Cloudflare 524s for staff (DB crash), 7 Oct 2026

Owner: Speed Team / Admin Speed lane. Opened 07:50 UTC from Austin's chat (Francis reported 5× Error 524 in an hour while working tickets, Manila).

## What happened (measured)
- **02:52 UTC:** pg_cron "job startup timeout" → DB out of connections (max_connections 60 = smallest instance, 1 GB RAM, shared_buffers 256 MB).
- **03:00–03:15:** "connection failed" on most cron jobs; nightly jobs (purge-cron-history DELETE 44k, aggregate-analytics-daily, trade-tier sweep, auto-archive) all fire in the same 15 min.
- **03:16:** Postgres crashed ("server restarted"; stats were wiped, so not a clean restart). **Back 03:38:31** (`pg_postmaster_start_time`). ~22 min down.
- **Cloudflare:** 524s 03:16–03:35 on every kind of URL from every country (admin orders PP-2026-0713 / 0595 from PH, /studio, /vendor, inspiration, /images). SSR waits on the DB until Cloudflare's 100 s limit.
- **Since 03:40:** no 524s. Francis's admin pages 0.3–2.4 s.
- **Chronic:** pg_cron "connection failed" every day since 30 Sep, worst on 6 Oct (76 in one hour). Admin Speed's rule was "upgrade compute if cron connection failures come back" — they did.
- **Bots:** AmazonSelectionExplorerBot sent ~155k requests 00:00–01:00 UTC (177k total that hour vs ~30k normal); a spoofed-Chrome scraper did 6.8k in 5 min at 03:10 (mostly edge cache hits).
- Not a Supabase platform incident (status history empty for 6–7 Oct).
- **Second blip, 16:19 to ~16:25 UTC (seen by the Taskmaster run):** Lovable `query_database` returned 504 even on `SELECT 1` (5 tries over ~6 min) and www.printpeppermint.com and /api/health timed out (>30 s, no bytes) from the cloud runner while other hosts answered. DB answered again at 16:26:12; /api/health then returned 404 in 3.7 s (RESILIENCE-1 not published yet). Not yet checked: `pg_postmaster_start_time` (restart or just saturation?), Cloudflare 52x for 16:15–16:30, cron failures in that window.

## Done
- **07:56 UTC Cloudflare:** WAF rule `5b279b72…` ("Block Russia & China") now also blocks `AmazonSelectionExplorerBot` (Free plan has no spare custom-rule slot). Rollback: remove the UA clause.
- **07:59 UTC Lovable RESILIENCE-1** `umsg_01m4anwa6we0vrvx8g1mgcspmm` (BUILD, wait=false, no publish): DB call timeouts (8 s / 20 s, 503 + retry banner instead of 524), /admin SSR without DB wait, slow staff APIs (/api/admin/ops 4.4 s, production-key 1.9 s, payment-summary 1.4 s), version.json polling ≤ 5 min, dash_refresh_snapshot < 1 s, stagger cron, fix 2 failing cron jobs (uq_admin_notif_dedup, auto-archive guard), `/api/health`, sitemap-inspiration 503.

## Waiting on Austin
1. **Resize the database (money gate):** Lovable → More → Cloud → Overview → Advanced settings → Database size → Manage → one step above the current size (pick: Small or the first with 2 GB+). Brief restart (~1–3 min): do it now or after Francis's shift (after 10:00 UTC). Rollback: resize back. The 16:19 UTC blip says this is still live risk.
2. **Publish RESILIENCE-1** once it reports and the diff is checked.
3. **Uptime monitor** (free UptimeRobot or Better Stack) on `https://www.printpeppermint.com/api/health` every 1 min, alerts to Austin; would have caught this in minutes.

## Next
- Speed Team: check the 16:19–16:25 UTC blip (postmaster start time, Cloudflare 52x, pg_cron failures) and add it above.
- Review RESILIENCE-1 report; re-check cron failures 24 h after the resize (target: zero "connection failed").
- Watch Cloudflare 52x hourly for 48 h.
