# PERF-SSR-1 (URGENT) · The live site is slow because the worker restarts constantly. Stop the i18n retry loop, measure cold starts, and cut per-request cost

BUILD only, do NOT publish (Austin publishes). One small data write now (step 0), one small migration (step 1b, 06:00–12:00 UTC window, or park it as `.lovable/pending/perf-ssr-1.sql` if you reach it after 11:30 UTC), the rest is code. No AI, no cron, $0. A NEW job.

## Evidence (Cowork, 28 Oct 11:00–11:30 UTC)
- **Real visitors wait 4–6 s for every page.** From Austin's Mac in Berlin, every page takes 4–6 s to the first byte: home, /business-cards, /foil, /business-cards/cotton, and even the `/reviews` 301. From a US vantage point some requests take 35–60 s or return 502/499.
- **The database isn't the bottleneck.** `/api/health` takes 4.4–6.1 s in total, but its own `db_ms` is only 297–430 ms. So about 4 s happens before our handler runs. DB load is normal, `pg_stat_statements` shows nothing new, and static files are fast.
- **The worker is restarting all the time.** `i18n_onsave_runs` gets one `static` row per new worker isolate (`i18nBootMiddleware` in `src/start.ts` kicks once per isolate): **1,820 in the last hour, against 78 page views and 102 cron calls in the same hour**. It has run at 35–42k rows a day since at least 20 Oct, every one ending with `status=pending`, `error="static snapshot 403"`.
- **The loop sustains itself:**
  1. A new isolate calls `i18n_static_kick()`.
  2. The kick inserts a run and pg_net POSTs `/api/public/hooks/i18n-onsave` on `project--…lovable.app` (a `PUBLISHED_HOST`).
  3. That hook request lands on another new isolate, which kicks again.
  4. `syncStatic()` fetches `${origin}/i18n/static-sources.json` over the public internet and gets 403. Then `i18n_static_done(false)` clears `extracting_build`, so the next isolate claims the same build again, forever.
- **Isolates almost never get reused.** Nearly every request appears to land on a cold isolate, which fits a fixed ~4 s cost per request. The loop alone is about 90% of all worker requests. The other likely contributor is a heavy cold start: a large server bundle with big generated data modules, possibly near the isolate memory limit, so isolates are thrown away after a request.
- **The pg_net "wait" column shows the bad windows.** In `i18n_onsave_runs`, `started_at - created_at` (pg_net to worker) is normally 0.5 s (p90 1 s). Its p90 was 32–35 s on 28 Oct 04:00–07:00 and 12–35 s on 26 Oct 05:00–09:00, both right after a publish.

## 0. Stop the loop now (data write, do it first)
- `update public.i18n_build_state set last_extracted_build = '<the current STATIC_BUILD from src/lib/i18n/staticBuild.gen.ts>', extracting_build = null, extracting_since = null, updated_at = now() where id;`
  - Today's live build is `30f362660a1cfbd39e370e15`. Use the value in the code you build too, and report both.
- Report the `static` row count for the 10 minutes before and after this write.
- This is safe: static-string translation for this build has failed every time for 8 days, so nothing that works is lost.

## 1. Fix the loop for good
- **a. Kick from one place only.** `i18nBootMiddleware` kicks only for `www.printpeppermint.com`, and never for `/api/*`, `/_serverFn*`, `/lovable/*` or `/__l5e/*` requests.
- **b. Back off after a failure (migration).**
  - On failure, `i18n_static_done(p_build, false)` records `failed_build = p_build` and `retry_after = now() + interval '6 hours'`.
  - `i18n_static_claim` / `i18n_static_kick` refuse while `retry_after > now()` for the same build.
  - After 3 failures for one build, stop retrying that build and raise one `operational_alerts` row.
- **c. Don't fetch our own site over the public internet.** Read the static snapshot from the bundled asset: the ASSETS binding, a build-time import, or a same-origin request carrying the cron secret that the 403 layer allows. Explain which one, and why the 403 happened (Cloudflare bot rule on the custom domain? `project--` host protection?).
- **d. Same check for `i18n_edge_warm_kick`.** It's once per build today, so just confirm it can't loop.
- **e. Sweep for the same pattern elsewhere.** List every other place where a request handler or a pg_net hook starts work that sends another request to our own worker. Confirm none of them can loop.

## 2. Measure: Server-Timing on every response (`src/server.ts`)
- Add `Server-Timing` and `x-pp-isolate` headers to every response, HTML and /api:
  - `cold;desc="1|0"`: first request in this isolate or not;
  - `iso;dur=<ms since isolate start>`;
  - `entry;dur=` (the `getServerEntry()` import), `rates;dur=`, `vat;dur=`, `app;dur=` (`handler.fetch`), `total;dur=` (from entry into `fetch`);
  - `x-pp-isolate` = a random id made at module start, plus a per-isolate request count.
- No body changes. No DB writes per request. Never put personal data in these headers.
- This lets us measure cold vs warm, and our time vs the platform's, from outside once it's published.

## 3. Cut cold-start and per-request cost (no behavior change)
- **`src/server.ts`:** start `getServerEntry()`, `loadRates()` and (EU visitors only) `loadEuVatOnTop()` in parallel, not one after another.
- **Root loader (`src/routes/__root.tsx`):** run `readBuyNowLive()` in the same `Promise.all` as SEO, content and notes, not before it.
- **`readClientNotes()`** (`src/lib/reviews/public-notes.server.ts`): add a 5-minute per-isolate memo, like `loadRates`. It runs on every product page with no cache today (130k calls).
- **Cold start, measured on a local production build:**
  - report the server bundle's total size;
  - report the 20 largest modules that load at isolate start;
  - report the cold module-evaluation time (`import()` of the built entry, best of 3) and heap/RSS after it.
  - Move anything over ~200 KB that isn't needed on every request behind dynamic `import()`. Examples: `ssr-head-registry.json` (1.0 MB), `papers.generated.ts` (0.9 MB), `foils.generated.ts` (0.8 MB), `foils/catalog.generated.ts` (0.56 MB), `case-studies/studies.ts`, `guides.ts`, `pageCopy.generated.ts`.
  - If `ssr-head-registry.json` must stay, split it so a request loads only its path's entry (for example sharded by first path segment).
  - Report before/after for size, cold eval time and heap.
- Customer pages must render the same HTML before and after. Snapshot-test 10 key pages (home, /business-cards, /foil, /paper, /business-cards/cotton, /business-cards/metal, /luxury-business-cards, a guide, a case study, /client-notes).

## Don't touch
Prices, currency/VAT logic, checkout, Stripe, customer emails, SEO tags (same output), publish.

## Tests + reply
- Tests:
  - boot middleware kicks only for www and never for /api or hook paths;
  - `i18n_static_*` backoff: one failure blocks retry for 6 h, 3 failures stop retries and raise one alert;
  - Server-Timing present on HTML and /api responses;
  - client-notes memo;
  - the root loader still returns identical data;
  - HTML snapshots unchanged.
- Run the full `bun run build`; fix until it exits 0.
- Reply with:
  - commit, files, the migration (or the parked SQL path);
  - the step-0 counts before/after;
  - the cause of the 403;
  - the bundle/cold-start table before → after;
  - the list from 1e;
  - a one-line rollback.
