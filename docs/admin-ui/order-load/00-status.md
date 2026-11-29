# Order page reliability (ORDER-LOAD-1): status 2026-10-07

Owner: Austin. Lane: Admin Speed / incident. Started from Francis (Manila), 7 Oct 16:18 UTC: "Every time I open an Order number it failed to load and I need to refresh it. Most of the time it happens."

## Diagnosis (3 parallel investigators: code+DB, edge/network, print files)
- **Not the unpublished builds.** Today's migrations (0335 resilience_1, 0336 indexes, 0337 file_clinic_1) only add things. The published code still matches the DB: `get_order_detail_admin(text) → jsonb` and `get_order_files(uuid)` are unchanged and run fine as Francis.
- **Not Cloudflare.** After 04:00 UTC, all 76 of Francis's order-page HTML loads were 200: every server fn, `/api/orders/payment-summary` (622) and `/api/production-key` (319). There were no stale-chunk 404s and no WAF events for PH. The 524s and 499s at 03:17–03:35 were the DB crash.
- **Root cause = no retry + a starved DB.**
  - The live `OrderDetail.tsx` makes one `get_order_detail_admin` call, made directly to Supabase and out of Cloudflare's sight. Any error shows "Order not found", and a hung call leaves an endless skeleton. A refresh "fixes" it.
  - The DB hit "connection failed" windows at 22:10–00:55, 03:00–03:15, 06:10–06:50, 08:12–08:22, 09:23, 09:49 and 10:49–10:59. It **restarted at 03:16 and again at 16:19 (back 16:26:08)**, one minute after Francis's message. It is still `max_connections` 60.
  - `client_issues` shows 13 `get_order_files` 5xx, `order_stage` ×3 and failed version.json fetches.
- **His habit:** he opens every order in a new tab (a full cold start each time). In `staff_events`, 11 of 49 tabs show a quick first view, then a reload 40–100 s later.

## Shipped (BUILD, not published)
- **ORDER-LOAD-1** `umsg_01m4bknk6yftersxmmrzfg0hhh` → commit `bb8f63eb` (17:10 UTC). Prompt: `lovable-prompt-ORDER-LOAD-1.md`.
  - The main load uses react-query: 3 retries (1/3/8 s), a 15 s time limit per try, and a session refresh first. It refetches on focus/online.
  - States:
    - "Still loading… slow connection" after 4 s;
    - "Reconnecting (2 of 3)…" while retrying;
    - a "Couldn't load PP-…" card with Retry (R), Back to orders and Details;
    - "Order not found" only when it's real.
  - Each card fails on its own (files, stage, payment summary, Production Key, strip, Print files) and loads after the main order. Conversations cards were **not** moved (follow-up).
  - Roles are cached 24 h per user, the in-flight lookup is no longer aborted, and the permissions error appears only after 3 failures with no cache.
  - Root loader skips SEO/BuyNow on /admin. BuyNow: 1.5 s time limit + 60 s memo.
  - Orders list prefetches on hover/focus.
  - `reporter.ts` flushes on pagehide. `client_issues.user_id/attempt` columns are live now; logging covers kinds, final failures, root error screens and roles failures, plus successful opens with load time and tries.
  - The "Order page reliability (24 h)" block is on the Runtime issues page.
  - Tests 1–7 pass. One unrelated stale SEO head snapshot test fails (public label/gift-tag pages).
- Also on main and helping this: **RESILIENCE-1** (`be6d9562`): admin pages without SSR DB wait, 8/20 s server timeouts, 503 + retry page, reconnect banner.

## Waiting on Austin
1. **Resize the DB (money gate), the real fix for the restarts.** Lovable → More → Cloud → Overview → Advanced settings → Database size → one step up (2 GB+). 1–3 min restart; rollback: resize back.
2. **Publish** (it ships everything on main: RESILIENCE-1, FILE-CLINIC-1/2, GROUPQTY-1, V1-SPEC-1, V3-HONEST-1, case-study drafts, ORDER-LOAD-1, PRFILES-2/2r). Smoke test `/admin/orders/PP-2026-0765` in a new tab after.
3. Optional edge hardening (recommendation only; the auto-mode permission check refused the change from chat): in the Cloudflare cache rule "PERF: hashed build assets" (`e4fa6b0f797f4ec88de9c48505539c92`, ruleset "Speed Team cache rules"), add `edge_ttl.status_code_ttl` 400–599 → 0, so a chunk 404 during a deploy race can't be cached for a year. Rollback: remove that entry. Also purge the probe URL `/assets/zz-probe-nonexistent-7oct.js`.

## Next
- After publish: watch the reliability block for 48 h (first-try %, hard failures). Target ≥ 98% first-try success and 0 hard failures for Francis.
- Follow-up job: move the conversations cards to the retry pattern; root error screens are covered.
