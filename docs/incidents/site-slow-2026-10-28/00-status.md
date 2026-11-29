# Incident · live site slow (28 Oct 2026) · 00-status

Owner: Cowork chat "Bailey call: admin interface…" (Austin asked 28 Oct ~11:15 UTC: "Is the slow speed not due to the live code development? Can you diagnose and fix that as well and put a patch in Lovable").

## Symptoms (measured 11:00–11:30 UTC)
- **From Austin's Mac (Berlin):** every page has a 4–6 s time to first byte: home, /business-cards, /foil, /business-cards/cotton, even the `/reviews` 301.
- **From a US vantage point:** 5–7 s typical, with some 35–60 s hangs, 502s and 499s.
- **`/api/health`:** 4.4–6.1 s in total, but its own DB ping (`db_ms`) is only 297–430 ms. So about 4 s happens before our handler runs.
- **Ruled out:** static files are fast, DB load is normal, and `pg_stat_statements` shows nothing new.

## Diagnosis
1. **A self-sustaining retry loop.** Since at least 20 Oct it has run at 35–42k rows a day; in the last hour it ran 1,820 times, against 78 page views and 102 cron calls.
   - `i18nBootMiddleware` (`src/start.ts`) calls `i18n_static_kick()` on every new worker isolate.
   - The kick has pg_net POST `/api/public/hooks/i18n-onsave` on `project--…lovable.app` (also a "published host").
   - That request lands on another new isolate, which kicks again.
   - The run fetches `/i18n/static-sources.json` over the public internet, gets **403**, and `i18n_static_done(false)` clears the claim, so it repeats forever.
   - The loop is about 90% of all worker requests.
2. **Isolates are almost never reused.** Every new isolate pays a cold start: a large server bundle, about 900 route files, and generated data modules of 0.5–1 MB each (`ssr-head-registry.json` 1.0 MB, `papers.generated.ts` 0.9 MB, `foils.generated.ts` 0.8 MB…). That fits the fixed ~4 s per request.
3. **Publishes made it worse.** pg_net-to-worker wait times (p90) went from 1 s normally to 32–35 s on 28 Oct 04:00–07:00 and 12–35 s on 26 Oct 05:00–09:00, both right after a publish.
4. **Per-request extras.** `loadRates` + `loadEuVatOnTop` run one after another before the handler. The root loader runs `readBuyNowLive` before its parallel group. `readClientNotes` has no cache (130k calls).

5. **Memory, measured** (Cowork, 11:40 UTC, local production build of `b9f9d44`, Node 22, heap after gc).
   - The server bundle is 52 MB across 1,718 modules.
   - Customer pages sit at ~70 MB of heap (68 MB after `/`, 92 MB after 20 pages).
   - **The `eld` language detector adds +62 MB on its own.** It was added 23 Oct (`a394032`, `src/lib/messages/detect.server.ts`) and is pulled in through `translation.server` by the Ops Bus and Bob engines, reply email, inbox triage and actions. Those run in cron hooks every few minutes inside the same worker that serves customer pages.
   - 70 + 62 MB is over the 128 MB Workers isolate limit, so isolates are thrown away and visitors get cold starts. Smaller `eld` variants still cost 29–46 MB.

So, to Austin's question: yes, it is the code. The site has grown heavy (cold start), and an i18n feature built about 20 Oct keeps restarting the worker.

## Fix
- **PERF-SSR-1** (sent 28 Oct ~11:32 UTC, `umsg_01m614ce7ce8rs4qz9jspw5cr4`). Prompt: `claude/incidents/site-slow-2026-10-28/lovable-prompt-PERF-SSR-1.md`.
  - Step 0: stop the loop with a data write.
  - Step 1: fix the loop for good (www-only kick, 6 h backoff, no public self-fetch).
  - Step 2: Server-Timing headers, to measure cold vs warm.
  - Step 3: parallelise pre-handler reads, memoise client notes, lazy-load data over 200 KB, before/after table.
- **PERF-SSR-1b** (sent ~11:45 UTC, `umsg_01m614qrdffszagemc2ccgn84w`), run right after PERF-SSR-1. Prompt: `lovable-prompt-PERF-SSR-1b.md`.
  - Replace `eld` with a tiny stopword/script detector and remove the package.
  - Move heavy modules (translation, pdf-lib, heic2any, Studio engine, words-en, svix, tiptap) behind dynamic imports.
  - Add `scripts/check-worker-memory.ts`, which fails the build above 90 MB of heap.
- Cowork tried the step-0 write itself (one row in `i18n_build_state`: `last_extracted_build = '30f362660a1cfbd39e370e15'`); the session's permission check refused it. With Austin's OK it can run at once, ahead of Lovable's queue.

## Next
- Read the PERF-SSR-1 reply.
- After Austin publishes, measure Server-Timing from Berlin and the US (target: under 1 s time to first byte on warm pages).
- Check that `i18n_onsave_runs` static rows drop to about 0 an hour.
