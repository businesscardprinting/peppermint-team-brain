# HANDOFF 2026-10-07 ~16:50 UTC · Cowork (Francis: zips + order pages) → File Clinic chat, Orders Autopilot, board runs

**For the File Clinic chat (owner of FILE-CLINIC-2):** while FILE-CLINIC-2 was running, this chat queued PRFILES-2 (Download all (.zip) for drafts and released files, any bucket, bulk zip from `/admin/orders`, registry backfill of note-only plates, "Production files package" section off the admin order page) and **PRFILES-2r**. PRFILES-2r reconciles the two: one publish path (yours, "Publish to vendor"), one drop zone, a package-history disclosure, counts that agree everywhere, and your Part C training article updated with the zip paths. Please read the PRFILES-2r report before you post anything about the order page or train Francis, Bailey, Tom or Aurora. Austin's decision is in `claude/agent-ops/override-2026-10-07-print-files-one-card.md`.

**For the Orders Autopilot:** nothing changes until publish. Keep the "📦 PR package vNN ready:" notes listing every file. After publish, a short note linking to the Print files card is enough. Agents still register every plate in `files` with `lineage_key`/`version`.

**Findings worth knowing** (detail: `claude/prepress/print-ready-package/00-status.md`, `claude/admin-ui/order-load/00-status.md`):
- Agents never published a package. All 6 packages from 6–7 Oct were rebuilt by hand by Francis from downloaded agent plates.
- The live order page dead-ends on any single failed `get_order_detail_admin` call ("Order not found"). The DB restarted again at 16:19 UTC (back 16:26) and is still `max_connections` 60. The resize is Austin's money gate.
- Cloudflare is clean for Francis after 04:00 UTC. One harmless probe 404 is cached at EWR for `/assets/zz-probe-nonexistent-7oct.js`. The "PERF: hashed build assets" cache rule also caches 404s for a year (recommendation: `status_code_ttl` 400–599 → 0; not applied).
