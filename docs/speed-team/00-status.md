# Speed & Performance Team: status

Updated: Mon 19 Oct 2026, ~06:15 UTC (third weekly measurement; healthy run). Charter: `claude/speed-team/charter.md`.

## Now
- **19 Oct, third weekly measurement** (`claude/speed-team/weekly-2026-10-19.md`, read-only, nothing sent to Lovable). Lighthouse 13.5.0, 2 vCPUs (same as 12 Oct), 8 pages, 32 runs, no 503s and no retries. Live build `mver1iii` (12 Oct saw `mv4s59nd`).
  - **Scores:** mobile 34-47 (12 Oct 36-47; down 2-9 points on 7 of 8 pages), desktop 68-88 (was 76-91). All 16 below the 85/95 targets. CLS ≤0.03 everywhere.
  - **Worst page: `/paper`.** Still 18.6 MB mobile / 28.9 MB desktop: 222 of 283 `<img>` use raw `refs/paper/**.jpg` originals. Second week unfixed; small Lovable job (Austin-gated send).
  - **New: homepage desktop weight 3.06 → 5.76 MB (+88%)** from a 2.6 MB `loop_16x9.mp4` (minor-figures-barista-chai case-study video, `cache-control: no-cache`) that loads on `/`. Likely also the unexplained DataForSEO weight jump last week. Home mobile LCP 11.8 s (was 8.3 s; lazy hero `<img>`).
  - **Request and JS growth continues:** modulepreloads 85-105 per page (12 Oct 70-80, 5 Oct 37-54); requests +14% to +21% on 7 of 8 pages (217-283); JS +11% to +18% on `/business-cards`, case study, `/paper`, `/studio` (entry chunk unchanged at 200 KB gz); mobile TBT +19% to +52% on four pages. No bundle-budget gate yet.
  - **HTML TTFB (curl 40 loads):** all `DYNAMIC`, `no-cache`; bimodal 0.7-1.0 s vs 3-5 s; 26 of 40 over 1.5 s, 3 of 40 within 0.6 s. Letterpress desktop LCP 1.06 → 1.84 s and foil guide desktop TTFB 0.17 → 2.96 s are TTFB-driven. PERF-3c (edge HTML cache) still not live. Apex still a 302.
  - **Better:** DB healthy (no outage), AW gtag now loads once on six of eight pages (still twice on `/studio` and `/paper`; tags 454 KB / 607 KB), `/inspiration` grid renders (first clean baseline: 1.66 MB mobile, 249 requests, LCP 6.47 s, TBT 1.60 s).
  - **No CrUX field data again:** PageSpeed 429, CrUX API 403 without a key, Search Console (Adspirer) has no CWV action, DataForSEO has none.
  - **Top 5:** (1) `/paper` swatches through the transform helper; (2) ship PERF-3c edge cache + purge-on-publish, add `stale-if-error`; (3) homepage: no autoload of the 2.6 MB video, hero image not lazy + preload; (4) stop preload/JS growth + bundle-budget gate; (5) one Google tag, fonts to 4 files / ~100 KB, shrink CSS.
  - **Waiting on Austin:** go-ahead to send the `/paper` and homepage-video Lovable jobs; the free Google Cloud API key (CrUX + PageSpeed); Sunday-window slot for PERF-3c + purge Worker.
  - **Next:** re-measure within the hour of the next publish; confirm letterpress and foil TTFB next week; check Cloudflare Web Analytics for first field LCP data.

### Log, 12 Oct (kept, condensed)
- Second weekly measurement (`weekly-2026-10-12.md`). Database outage during the run: dynamic pages returned 503 \"Back in a moment\" (`x-pp-db-unavailable: 1`) after 25-27 s from ~05:53 UTC; recovered ~06:17 UTC; pool-exhaustion notes 6 Oct and 11 Oct. TTFB that week not comparable. `/paper` 38 KB → 17.4 MB mobile (raw JPG swatches). All other pages +24% to +28% mobile weight, +23% to +44% requests, +120 to +470 KB JS after build `mv4s59nd`; fonts self-hosted (TYPE-1) but 6 files / 184-262 KB. Mobile scores 36-47, desktop 76-91. HTML raw improved: `/business-cards` 433 → 192 KB, letterpress 385 → 162 KB, `/paper` 509 → 310 KB. Cloudflare Web Analytics beacon present.

### Log, 3-5 Oct (kept as written)
- **PERF-1 (images + homepage hero SSR):** sent ~18:50 UTC, message `umsg_01m41hdfzhfkqt5p4430fqgag0`. Queued behind the recovery queue (DASH-A etc.), UF-*, A11Y-1 and INSP-G2. BUILD, no publish.
- **PERF-2 (runtime diet):** sent ~18:51 UTC, message `umsg_01m41he7nze4rt6wrk92bh9bmh`. Queued behind PERF-1. BUILD, no publish.
- **PERF-3 (edge cache + bundle split + fonts + CSS):** drafted as PLAN MODE, not sent. Send after the PERF-2 report; build in the Sunday window.

- **21:50 UTC check:** both still queued (PERF-1 at position 4, PERF-2 at position 6). The live-chat lane's LC-1 to LC-4 queue after PERF-2; LC-2 builds on PERF-2's lazy chat widget (agreed in their prompts). Next check at ~23:50 UTC.

- **~23:55 UTC check:**
  - **PERF-1 partly built** (`3b2b23a`, 7.8 cr):
    - `src/lib/img.ts` reviewed and OK: customer-bucket guard, width-only transforms, one-shot fallback.
    - Homepage hero is server-rendered (deterministic per day, the 1,000-row fetch is gone).
    - Bands, case-study cards, `RenderTile`, the product well (duplicate srcset fixed), metal and NFC are migrated.
    - Open: the hero is still 346–438 KB, there's a duplicate preload, and paper/foil/mega-menu/guides aren't migrated. Foil chips were skipped (no `sharp`).
  - **PERF-2 partly built** (`0924956`, 2.9 cr): router preload on intent, React Query staleTime 60 s, version check every 15 min + on tab focus. Everything else is still open.
  - Lovable's agent is scoping each job down to its per-turn budget. Follow-ups were sent with measurement dropped from Lovable's side:
    - **PERF-1b** `umsg_01m422z5pkfqq9k1reka3j1xvv`: hero capped at 1080w and q75, one preload, remaining migrations, `sharp` retry.
    - **PERF-2b** `umsg_01m422zhchedyavhnb3evn6ddw`: hydration, idle loops, gated queries, case-study payload, homepage precompute, chat presence. It defers to LC-2 if LC-2 already made the chat lazy.
  - The queue is about 36 jobs long, so expect them Sunday.
- **Sunday window check-in** scheduled for 07:05 UTC: apex 301 via Cloudflare, plus a PERF review.

- **4 Oct, 07:05–07:20 UTC (Sunday window):**
  - **PERF-1b built `53631b6` and LIVE in publish #3:**
    - Hero is 1080w/q75: 82 KB at 1080w, 61 KB at 800w, down from ~1.5 MB. One preload.
    - Mega-menu, paper, hubs and product images migrated.
    - Foil chips are WebP (`sharp` installed; 592 WebP copies plus `foilDisplay()`).
  - **PERF-2b built `44622a5`** (maybe not in #3; ships in publish #4):
    - An anonymous `/` makes 0 Supabase requests and 0 Realtime sockets.
    - Embedded data is 249 KB → 3.4 KB; homepage HTML 386 → 186 KB.
    - Migration 0230 adds `og_width`/`og_height` (backfilled 144).
    - Homepage precompute, hydration fixes, idle loops, `client_issues` cap.
    - Test debt: 8 cart-drawer tests fail (mock missing).
  - **Live homepage, desktop Lighthouse (DataForSEO):**

    | Metric | Before | Now |
    |---|---|---|
    | Score | 62 | 64 |
    | LCP | 4.47 s | 3.29 s |
    | Weight | 4.45 MB | 3.83 MB |

    TTFB is still 2.56 s: uncached HTML is now the dominant cost.
  - **Apex 301 attempt: rolled back.**
    - The Cloudflare single redirect was created and the apex proxied, but the requests still got Lovable's 302 (`x-content-type-options` from origin). Lovable's custom-hostname layer answers before our zone rules.
    - Reverted the apex to DNS-only. Redirect rule `fb6d9028…` is kept but **disabled**.
    - Fix options:
      - (a) Austin removes the apex from Lovable's domain settings (keep www primary); then re-enable the rule and proxy the apex.
      - (b) PERF-3a checks whether a Lovable setting or app middleware can return a 301.
    - The post-rollback health curl was blocked by the session's safety classifier. The API confirmed proxied=false and the rule disabled. www returned 200 in every check before that.
  - **PERF-3a sent** `umsg_01m42w60f5ettre03yf68kxvmn`: Part A fixes the cart-drawer tests (build). Part B is investigate-only: HTML caching feasibility, assets surviving a publish, entry bundle top 15, fonts, CSS split, the 186 KB HTML, apex 301. It's sent as report-only, not plan mode, so it can't park and be superseded.

- **4 Oct 07:45 UTC:** turned on Cloudflare Smart Tiered Cache (free). Origin hits drop because edge cities pull from a nearby upper tier.
- **Traffic (Lovable analytics, 4 Sep–4 Oct):**
  - 15.4k visitors and 38.4k pageviews; 85% desktop.
  - Countries: US 54%, CN 26% (odd given the Cloudflare China block, so likely bots or beacons; flag for the Security Team), DE 2%.
  - Top pages: `/`, `/business-cards`, `/studio`.
- **Real-user Core Web Vitals:** Google's keyless PageSpeed/CrUX quota is exhausted. Asked Austin for a free Google Cloud API key, and noted that Search Console has a Core Web Vitals report.
- **Apex 301 verdict:** low value. The canonical tag already points to www, and Google treats a long-standing 302 as permanent. Parked until both of us are online. Austin removes the apex in Lovable; then we re-enable rule `fb6d9028` and proxy the apex within a minute.
- **Don't publish PERF-2b** until PERF-3a Part A (the cart test fix) lands.

- **4 Oct 10:20 UTC: PERF-3a done** (`a6b3de2`, 9.9 cr). Cart tests pass 9/9; it was a test-mock issue, not a regression.
  - **HTML cache header** comes from the platform layer, not our code. App-set `Cache-Control` does reach the edge (proved on `/llms-full.txt`), so a `start.ts` middleware can override it.
  - **Old `/assets` are DELETED on publish.** They survive only in Cloudflare's cache (the 1-year asset rule plus tiered cache help). Edge HTML caching therefore REQUIRES purge-on-publish.
  - **Never-cache list:** `/q/choice` (token in the loader), `?preview=1`, `/quote`, `/pay`, `/proof-access`, `/dashboard`, `/admin`, `/studio`, `/sn`, `/unsubscribe`. Use an allowlist only.
  - **Entry 1.73 MB:** the culprits are `head()` content imports and the `seo/*Head` registries (bcShared 57 KB, product content files, ~30 more). The live `/` has 144 modulepreloads, including `guides` (685 KB).
  - **Fonts:** Inter italic 500/600 and Instrument Serif roman are never used.
  - **CSS split** saves only ~9% (low priority).
  - **Live homepage HTML is 397 KB**; the preview build is ~137 KB in production.
  - **Apex:** no Lovable setting (always 302). The fix is the Cloudflare proxy + 301 rule, the same one we tried. Retry with a 10-min propagation wait when both of us are online.
- **10:22 UTC: PERF-3b sent** `umsg_01m436m3jfek1an4yafz0yq879`:
  - head-snapshot guard test;
  - font trim;
  - head-only generated data modules, with content imports out of root/Footer/productNav;
  - loader splitting.

- **4 Oct 14:20 UTC: PERF-3b done** (`71e74e3`, 12.3 cr). Head snapshot over 150 public pages is byte-identical.

  | Measure | Before | After |
  |---|---|---|
  | Entry script (raw / gzip) | 1.73 MB / 451 KB | 879 KB / 203 KB |
  | Modulepreload on `/` | 142 | 54 |
  | Preloaded JS on `/` (gzip) | 1.14 MB | 395 KB |

  - Fonts trimmed and loaders split.
  - Tests: same 16 pre-existing failing files, nothing new.
  - `head()` now uses on-demand `await import()` (131 route files) instead of generated head modules.
  - Preview only; ships in publish #5.
- **4 Oct ~13:39 UTC: the apex returned Cloudflare 421** (board run) while it was proxied, with the rule enabled for the cutover.
  - **Rolled back at 14:18 UTC:** apex DNS-only, rule `fb6d9028` disabled.
  - Waiting on Austin: confirm `printpeppermint.com` lands on www again. If he removed the domain in Lovable, re-add it via Connect domain; DNS already points at 185.158.133.1.
  - Lesson: a proxied apex in front of Lovable's Cloudflare-for-SaaS hostname gives 421 or Lovable's 302, never our zone's rule. Don't retry without Lovable support confirming \"domain behind proxy\" mode.

- **4 Oct 21:20 UTC: publish #5 is LIVE** (deployment `psr2.2d13346e…`). Confirmed in production: 54 modulepreloads (was 142), homepage HTML 142 KB, trimmed Google Fonts URL.
  - **Bare domain healthy:** `printpeppermint.com/business-cards` (http and https) → 302 to www. The 14:18 rollback worked. Apex 301 stays parked.
  - **Lighthouse 12.8, local headless Chrome.** Same tool and machine as the 3 Oct baseline JSONs. Mobile is the median of 3 runs; desktop is 1 run.

    | Page | Mobile score | Mobile LCP | Mobile weight | Desktop score | Desktop LCP | Desktop weight |
    |---|---|---|---|---|---|---|
    | `/` | 27 → **40** | 22.8 s → **6.45 s** | 4.8 → **2.47 MB** | 45 → **81** | 6.42 → **1.61 s** | 6.8 → **2.94 MB** |
    | `/business-cards` | 28 → **41** | 9.86 → **4.59 s** | 2.39 → **1.49 MB** | 53 → **75** | 3.09 → **1.53 s** | 2.4 → **1.86 MB** |
    | `/inspiration` | 28 → **44** | 9.08 → **4.97 s** | 2.26 → **1.15 MB** | 39 → **88** | 4.59 → **1.53 s** | 8.8 → **1.32 MB** |

  - Mobile FCP is about 9.2 s → 4.2 s everywhere, and requests fell from about 245 to 164.
  - **Still over budget:**
    - **TTFB 0.7–3.8 s.** HTML is uncached; PERF-3c fixes it but needs the token.
    - **Mobile TBT 0.7–1.8 s** (main-thread JS).
    - **Mobile LCP is the hero TEXT** (h1 / intro), so it's render-blocked by the CSS + Google Fonts chain, not by images.
    - **Homepage desktop is 2.9 MB** against a 1.0 MB budget.
  - **CLS flag:** 1 of 3 mobile home runs had CLS 0.361. The `.pp-hero-in` hero text block shifts, most likely on the late Google Font swap. The median is 0.005.
    - Fix: **PERF-3d fonts**, i.e. the self-host + size-adjusted fallback part of the PERF-3 plan (Part C). PERF-3b only trimmed weights.
  - **Next:**
    1. PERF-3c, once the token arrives.
    2. PERF-3d: self-hosted fonts with matched fallback, which kills the CLS risk and the render-blocking chain.
    3. A TBT pass: hydration cost of the homepage bands and the header.
    4. The homepage desktop weight audit: what's in the 2.9 MB.

- **4 Oct ~21:45 UTC correction: the Cloudflare token is NOT needed from Austin.** Tested through the Composio `peppermint-cf` OAuth connection:
  - Zone cache purge works (purged `/version.json` only; harmless).
  - Listing workers works. The account has 4 existing Workers, including `main` and `snowy-cell-982f`; don't touch them.
  - Token permission groups are readable, and `Cache Purge` is `e17beae8b8cb423a99b1730f21238bed`.
  - Plan: mint a Cache-Purge-only token for this zone at Worker deploy time and write it straight into the Worker secret. Never print it.
  - PERF-3c is unblocked; build it in a low-traffic window.

- **5 Oct ~06:30 UTC: first weekly measurement** (`claude/speed-team/weekly-2026-10-05.md`, now archived to Drive). 8 pages, Lighthouse 13.5.0, read-only.
  - **Comparability warning:** this container has 1 vCPU (3–4 Oct runs had 2). A control run with Lighthouse 12.8.2 gave the same inflated TBT, so it's the CPU, not the tool. **Scores and TBT are not comparable with publish #5; don't read them as regressions.** DataForSEO desktop `/` (no CPU slowdown): score 77, LCP 2.42 s, 2.82 MB, TTFB 3.2 s (was 64 / 3.29 s / 3.83 MB on 4 Oct before #5).
  - **Mobile (median of 3):** scores 29–39, LCP 4.2–6.9 s (home worst at 6.85 s), weight 1.3–2.3 MB, JS 1.1–1.6 MB in 121–173 requests. CLS ≤0.03 everywhere.
  - **Desktop:** scores 43–64, LCP 1.4–1.6 s everywhere except `/` at 2.49 s (TTFB 2.47 s), weight 1.5–3.0 MB.
  - **HTML TTFB (curl):** all 40 loads `cf-cache-status: DYNAMIC`, `no-cache`. 12 of 40 over 1.5 s (baseline 17 of 36); the 2.2–2.6 s mode hits home, hubs, letterpress and studio, not the case study, guide or paper.
  - **Apex is still a 302** (https and http). `http://www` → https is a 301.
  - **Over budget:** every marketing page over 1.0 MB and over 200 KB JS; HTML raw `/paper` 509 KB, `/business-cards` 433 KB, letterpress 385 KB, `/inspiration` 195 KB, `/` 139 KB (budgets 120–150 KB).
  - **Regressions >10% vs #5:** `/business-cards` mobile weight +11%, `/inspiration` weight +14% (mobile and desktop), `/` desktop LCP +55% (TTFB). Likely cause of the weight jump: the Google Ads gtag `AW-968679619` is fetched twice on those two pages (+151 KB). Needs confirming with TRACK-1.
  - **Google tags are 452–603 KB of every page's JS.** First-party JS is still 500 KB–1.2 MB gz.
  - **Field data (CrUX/GSC): not reachable.** Adspirer Search Console isn't connected; keyless PageSpeed/CrUX returns 429; DataForSEO has no CrUX endpoint. Needs Search Console connected in Adspirer or Austin's free Google Cloud API key.
  - **Top 5:** (1) PERF-3c edge HTML cache + purge; (2) one Google tag, kill the duplicate Ads tag (PERF-5/TRACK-1); (3) bundle diet: lazy `studies`/`guides`/`pdf`, entry 199 KB gz, bundle-budget gate; (4) homepage data diet on the hubs (`/paper`, `/business-cards`, letterpress); (5) self-host fonts and fix the hero-text LCP (PERF-3d / TYPE-1).
  - Nothing was sent to Lovable from this run.

- **5 Oct ~07:10–07:25 UTC (Austin's go-ahead, interactive): Web Analytics on, three Lovable jobs sent, cache rule staged.**
[line removed: personal]
  - **Lovable project:** `29d6005c-819c-4a6e-8805-422ccd239572` (Print Peppermint Studio, workspace `xNqqGVCFtsu9ZVA6SH5J`). Three BUILD messages, preview only, wait=false, all accepted behind the queue (VOICE-3 running; LC-6, POLISH-1 part 2, TYPE-1, TRADE-1, FIN-3 part 2, CUR-1 continue ahead of us; nothing paused):
    - **PERF-3c** `umsg_01m45erkkbebsvwhzmy72gz45z`: app-side edge-cache header for an allowlist of anonymous marketing pages. Obeys the CUR-1 rule in `src/server.ts` (header only when USD, no `pp_currency` cookie, no `?currency=`, `CF-IPCountry` = US, no `sb-*` cookie). One-line switch to turn off. Prompt: `claude/speed-team/lovable-prompt-PERF-3c-edge-cache-headers.md`.
    - **PERF-7** `umsg_01m45erx77fkhrfk4dmmkm8grd`: JavaScript and motion diet. Audit first (every effect, ten biggest initial modules), then: Lenis removed (it wraps every public page on desktop via `SmoothScrollProvider`), gsap/ScrollTrigger/tippy off public routes, heavy libraries (pdfjs, xlsx, jspdf, tiptap, recharts, ag-psd, heic2any, jszip) kept off the public path, CSS-only effects kept. GTM/gtag untouched. Prompt: `claude/speed-team/lovable-prompt-PERF-7-js-motion-diet.md`.
    - **FOCUS-1** `umsg_01m45es3t8eyst43nz9caw71zf`: pilot of the focused first screen on `/` and `/business-cards` (one promise, one proof, one action), picker straight after the hero, depth collapsed or turned into teasers that stay in the server HTML, and the 246 KB blob out of the hub (`loadCaseStudyIndexSeed` seeds every published case study although the page shows about a dozen; its comment says \"first eight\"). Targets: HTML ≤120 KB, DOM ≤1,000 (home) / ≤1,200 (hub). No copy rewrite (VOICE-3 owns wording), tracking ids kept. Prompt: `claude/speed-team/lovable-prompt-FOCUS-1-first-screen-pilot.md`.
  - **Cloudflare cache rule staged, DISABLED:** rule `d7173dde398347c0994aada3644f40e2` in ruleset `8edb8b6b…` (\"PERF-3c: anonymous US HTML\"). Eligible for cache with edge TTL = respect origin, so it only caches what the app marks `public, s-maxage`; guarded on www, GET, US country, no `pp_currency` or `sb-` cookie, no `currency=` query, and the private paths. The two existing rules are untouched. Rollback: keep it disabled.
  - **Not done yet (deliberately):** the purge-on-publish Worker. It has nothing to purge until PERF-3c is published, and it needs the Cache-Purge token minted at deploy time. Plan: deploy it with the rule in the next Sunday window (09:00–11:00 Berlin), check headers on 6 URLs, enable the rule, and watch `cf-cache-status` for an hour. Do not touch Workers `main` and `snowy-cell-982f`.
  - **Order of publish:** Austin publishes after the queue settles; the board says HOLD until STUDIO-POLISH-1c reports. Re-measure within the hour of any publish.
  - **Still waiting on Austin:** the free Google Cloud API key (Chrome UX Report API + PageSpeed Insights API); test it on arrival, never store it in project docs.

## Cloudflare (Claude has write access)
- Access is through Composio's `peppermint-cf` OAuth connection (Super Administrator) to zone `printpeppermint.com` (`369e623755f5d9a82dcb123903b369e3`, Free plan). Use the workbench `proxy_execute(..., \"cloudflare\")` for the rulesets API.
- **Done 3 Oct, 21:56 UTC:** ruleset `8edb8b6b7805438481d46c4dc1e74041` \"Speed Team cache rules\" (phase `http_request_cache_settings`):
  - `/assets/*` and `/__l5e/assets-v1/*`: edge cache 1 year.
  - `/foil-chips/`, `/images/`, `/og/`, `/email/`: edge and browser cache 1 day.
  - Verified: entry JS went from BYPASS to HIT; HTML is untouched (still DYNAMIC). Rollback: disable the rule.
- **Already on:** Brotli at the zone, HTTP/3, 0-RTT, Always HTTPS. Assets arrive as gzip because Lovable's origin pre-compresses them. Early Hints is off; it's low value.
- **Apex:** the A record points to `185.158.133.1` (Lovable), DNS-only, and Lovable sends the 302.
  - The fix is to proxy the apex and add a Cloudflare 301 redirect rule to www.
  - Do it in the Sunday window: check Lovable's domain status after the change. Rollback is to switch it back to DNS-only.
- **Sunday window:** the HTML Cache Rule (bypass on auth cookie and private paths) plus purge-on-publish, after PERF-3 confirms old assets survive a publish.

## Next
1. `/paper` swatch images through the transform helper (small Lovable job; Austin-gated send because Lovable sends are not made from the measurement run). Second week open.
2. Homepage: stop autoloading the 2.6 MB `loop_16x9.mp4` (poster only, load on view/interaction, re-encode, long cache header) and un-lazy the hero LCP image with `fetchpriority=\"high\"` + preload.
3. PERF-3c: confirm it is published, deploy the purge Worker in the Sunday window, enable the staged cache rule `d7173dde…`, add `stale-if-error`. PERF-4 (upload guard + storage cache metadata).
4. Bundle-budget gate and a preload/JS cut (85-105 modulepreloads, back to ≤50); PERF-5 one Google tag (with TRACK-1), including the second AW gtag on `/studio` and `/paper`.
5. Austin: Google Cloud API key for CrUX/PageSpeed.

## Found along the way (hand-offs)
- **Inspiration detail pages render client-only.** The SSR title is the homepage's and there's no h1. Headless Chrome showed \"Design not found\" (a Supabase 401 on retry). This is owned by INSP-G2, which already asks for an h1, recipe and JSON-LD in the server HTML. Verify on publish.
- **Privacy:** the public `ai-visualizer` bucket holds customer artwork and logos (`uploads/` 1,516, `logos/` 1,390, `quotes/`). Recommend moving them to a private bucket. Security lane.
- **Tracking:** GTM plus a separate gtag (GA4 + Ads) means a possible double count. The second `AW-968679619` config still loads on `/studio` and `/paper` (19 Oct). Tell TRACK-1 / Google Ads lane; consolidate in PERF-5.
- **Scale:** every visitor opens a Supabase Realtime socket (chat presence). Fixed in PERF-2.
- **Apex redirect is a 302** (should be a 301). Austin's Cloudflare.
- **19 Oct:** homepage case-study video `loop_16x9.mp4` (2.6 MB, `no-cache`) and `/paper` raw-JPG swatches, see \"Now\". DB unavailable 503s seen 12 Oct did not recur.
