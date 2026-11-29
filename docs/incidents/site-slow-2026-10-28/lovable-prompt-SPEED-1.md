# SPEED-1 · Make printpeppermint.com fast: find why every request is a cold start, fix it, and set hard speed budgets

BUILD only. Don't publish (Austin publishes). No AI calls, no cron, no migration (if one is truly needed, apply it only inside 06:00–12:00 UTC, otherwise park it in `.lovable/pending/speed-1.sql`). Respect the memory gate and the boot smoke test (ERROR-PAGE-1). Nothing at module top level may throw, generate random values, set timers or do I/O (lesson from the 29 Oct outage, `crypto.randomUUID()` in `src/lib/serverTiming.ts`).

## Why (Austin, 29 Oct 2026)
> "We really need to know why the site is loading slowly. It needs to be fucking rocket fast, especially the key pages, but really all the pages. With Lovable's infrastructure and everything, we should be able to accomplish that. If not, it may be time to go to our own dedicated server."

## Evidence (live, after the 29 Oct 17:26 UTC publish of PERF-SSR-1/1b + PROD-500-FIX-1)
Measured from a US vantage 17:32–17:46 UTC, 20 minutes after publish, steady traffic:
| route | TTFB | our handler (`Server-Timing total`) | HTML size |
|---|---|---|---|
| `/` | 6.1–10.0 s | 0.95–1.4 s | 151 KB |
| `/business-cards/foil` | 7.4–10.7 s | 0.9–1.2 s | **444 KB** |
| `/admin` | 5.3–8.2 s | 0.24–0.30 s | 20 KB |
| `/admin/orders/PP-2026-0886` | 4.9–14.5 s | 0.19–0.43 s | |
| `/api/health` | 5.4 s | 0.57 s | |
- **Every single request (30 of 30) landed on a brand-new isolate**: `x-pp-isolate: <uuid>:1` and `cold;desc="1"` every time, even back-to-back on the same URL. So 4–9 s per request is spent *before* our handler: worker boot of the server bundle. This is not "the server restarting after a publish"; it's every request.
- The Ops Bus worker's pg_net calls show **Cloudflare error 1102 (Worker exceeded resource limits)** before and after the outage (see `claude/command-center/inbox/2026-10-29-site-outage-1638.md`). Memory/CPU limits are the prime suspect for isolates being thrown away.
- 28 Oct measurements (`00-status.md` in this folder): server bundle 52 → 66 MB, ~1,700 modules, ~900 route files; public pages 62–88 MB heap after PERF-SSR-1b; the Studio engine chunk +46 MB when loaded; generated data modules 0.5–1 MB each. The Workers isolate limit is 128 MB, and startup CPU counts against limits too.
- Robots.txt/static assets answer in 0.2–0.6 s, so the network and Cloudflare edge are fine.

## Part 0 · Measure on the real runtime (report before changing anything)
Under workerd (`wrangler dev` on the production build, as in PROD-500-FIX-1):
1. Cold-start time of the server entry (module evaluation) and heap right after start.
2. Hit `/` 50 times in a row, then `/business-cards/foil`, `/studio`, `/admin`: does workerd reuse the isolate? Log heap per request. Find what pushes it over a limit (memory or CPU) or what makes the runtime discard it.
3. Top 30 modules in the server bundle by size and by evaluation time; anything imported eagerly by the server entry, root route or `src/start.ts` middleware.
4. Which code runs in the same worker as customer pages on a schedule (cron hooks, Ops Bus, Bob, inbox triage, i18n, edge-warm), and how much memory each pulls in.
Put the numbers in a table in your reply.

## Part 1 · Fix the cold start (the big one)
Goal: **isolates are reused** (`x-pp-isolate …:N` with N > 1 on repeat requests) and a cold start costs **< 500 ms**.
- Server entry and root route import only what every page needs. Every route module, loader and server function is lazy (code-split per route). No route-registry or SEO-registry object that pulls all ~900 routes' data at boot.
- Generated data (papers, foils, case studies, SEO head registry, catalogs, price ladders, i18n strings) must not live in the server bundle as giant modules. Serve it as static JSON from `/assets` (fetched lazily and cached in-isolate), or read the slice a page needs from the DB with a short cache. Only the one page that needs it pays for it.
- Heavy server-only work (Ops Bus engine, Bob, PDF/packet builders, Studio engine, translation, email rendering) loads only on its own `/api` routes, never on page routes. If they still bloat the shared isolate, propose (don't build) splitting them into a separate worker or Supabase edge functions, with the trade-offs.
- Keep `check-worker-memory.ts` and lower its budget to the measured safe level (target ≤ 60 MB heap for any public page route).

## Part 2 · Cache the storefront at the edge
Most storefront pages are the same for every anonymous visitor. Make them cacheable:
- Anonymous GET of public pages (home, product, finish, material, guide, case study, inspiration, glossary, paper/foil library) send `Cache-Control: public, max-age=0, s-maxage=600, stale-while-revalidate=86400`. Any personalisation (currency, VAT note, signed-in header, cart count) is done client-side after load or derived only from `cf-ipcountry` (list which pages vary and how).
- Never cache: `/admin*`, `/account*`, `/dashboard*`, `/login`, `/quote/*`, `/pay*`, `/checkout*`, `/vendor*`, `/api/*`, any request with a Supabase auth cookie or `Authorization` header, any non-GET. Those send `private, no-store`.
- A purge list of URLs per publish (the build writes it out) so Cowork can purge after a publish.
- The Cloudflare cache rule that honours these headers (PERF-3c, currently disabled) is turned on by Cowork with Austin's go after this ships. Don't touch Cloudflare.

## Part 3 · Page weight and front-end speed
- HTML budget ≤ 120 KB for any storefront page. `/business-cards/foil` is 444 KB: find what's in it (dehydrated loader data, inline JSON-LD, repeated SVG, full catalogs) and move non-above-the-fold data to lazy fetches.
- JS budget per route ≤ 200 KB gzip on first load; report the current per-route numbers.
- LCP image: preloaded, right-sized `srcset`, AVIF/WebP, `fetchpriority="high"`; everything below the fold lazy. Fonts: preload the 1–2 used above the fold, `font-display: swap`, subset.
- No render-blocking third-party scripts; analytics deferred.
- Add a build-time report (`scripts/speed-report.ts`) that prints HTML size, JS per route and heap per route for the key pages, and fails CI past the budgets.

## Part 4 · Verify and report
Key pages: `/`, `/business-cards`, `/business-cards/foil`, `/business-cards/letterpress` (or the live letterpress URL), `/wedding-invitations`, `/studio`, `/custom-quote`, `/paper`, `/case-studies`, `/login`, `/admin`, `/admin/orders/:id`, `/quote/:id`.
- Before/after table under workerd: cold start, warm TTFB, isolate reuse, heap, HTML size, JS size.
- Targets: warm TTFB < 200 ms for page routes, cold < 800 ms, isolate reuse on repeat requests, mobile LCP < 2.0 s on home and the top product pages.
- If, after Parts 1–3, isolates still can't be reused within Lovable's hosting limits, say so plainly with the measurements, so Austin can decide on hosting. Don't migrate hosting.
- Reply with files changed, tests, the reports, and the commit sha. No publish.
