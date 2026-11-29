# Speed & Performance Team: charter

Started 3 Oct 2026. Owner: Austin. Run by Claude (Cowork) as an agent swarm; it builds through Lovable.

## Mission
Make printpeppermint.com feel instant on every page, for every visitor, from Berlin to Brisbane, and keep it that way as we scale to millions of users. Speed is ranking (Core Web Vitals), conversion, and AEO/LLM crawlability, all at once.

## What Google actually measures
- **Google ranks on real-visitor data**, not lab scores. That's Chrome UX Report (CrUX) data at the **75th percentile**, scored separately for mobile and desktop.
- The "good" thresholds are:
  - **LCP ≤ 2.5 s** (when the main image or text appears)
  - **INP ≤ 200 ms** (how quickly the page responds to a tap or click)
  - **CLS ≤ 0.1** (how much the layout jumps)
- "1.5 s" isn't a Google rule. We use it as our own stretch goal for desktop.
- Since Chrome 151 (July 2026), page switches inside the site are also reported.
- Lighthouse is our diagnostic tool, not the scoreboard.

## Our targets (stricter than Google)
| Metric (p75, field) | Mobile | Desktop |
|---|---|---|
| LCP | ≤ 2.0 s | ≤ 1.5 s |
| INP | ≤ 150 ms | ≤ 100 ms |
| CLS | ≤ 0.05 | ≤ 0.05 |
| TTFB (HTML) | ≤ 0.6 s (edge hit ≤ 0.2 s) | same |
| Lighthouse Performance (lab) | ≥ 85 | ≥ 95 |

## Page-weight budgets (first load, transferred bytes)
| Page type | Total | JS (gzip) | CSS | Fonts | Above-fold images | LCP image | HTML (raw) |
|---|---|---|---|---|---|---|---|
| Marketing: home, hubs, product, guides, case studies, materials | ≤ 1.0 MB | ≤ 200 KB | ≤ 40 KB | ≤ 100 KB, ≤ 4 files | ≤ 300 KB | ≤ 150 KB | ≤ 120 KB |
| Galleries: /inspiration, /work | ≤ 1.5 MB first view | ≤ 220 KB | ≤ 40 KB | ≤ 100 KB | ≤ 600 KB | ≤ 150 KB | ≤ 150 KB |
| Studio (app) | ≤ 2.0 MB | ≤ 450 KB | ≤ 60 KB | as needed | — | — | — |
| Admin / portal | not SEO-scored; JS ≤ 600 KB gzip, single-RPC detail pages (for the SE Asia team) | | | | | | |

Per-image rules:
- A grid tile is ≤ 60 KB.
- A full-width hero is ≤ 180 KB at 1600 px.
- No PNG or JPG original is ever served to a storefront visitor.

## Baseline, 3 Oct 2026 (before any fixes)
- **Mobile Lighthouse:** 20–36 on every page tested. Desktop: 39–59.
- **Homepage:**
  - Mobile LCP is 22.8 s.
  - Desktop is 6.8 MB, 4.3 MB of it images.
  - HTML is 386 KB, 253 KB of that embedded data.
- **/inspiration:** 8.8 MB on desktop.
- **Every page:** 2.0–2.4 MB of JS in 217–282 requests.
- **Uncached HTML:** server-rendered fresh every hit. TTFB 1–3.5 s, and 17 of 36 loads took over 1.5 s.
- The full reports are in `baseline-2026-10-03.md` and `code-audit-2026-10-03.md`.

## The team (agents)
1. **Measurement agent.** Weekly Lighthouse on the 9 key pages plus CrUX/Search Console Core Web Vitals. It compares against the budgets above and flags any regression to Austin. Runs as a scheduled task on Mondays.
2. **Image agent.** Owns the image pipeline: transform URLs, srcset, LCP preloads, foil chips, upload guard, cache headers on storage.
3. **Bundle agent.** Owns the JS/CSS diet: code splitting, the root layout, fonts, third-party tags. It also owns the bundle-budget gate in `prebuild`, so the build fails if the entry chunk exceeds budget.
4. **Edge agent.** Owns caching: Cloudflare Cache Rules, `s-maxage`, purge-on-publish, redirects (apex 302 → 301), Brotli, asset cache headers.
5. **Data agent.** Owns what pages fetch: loader payloads, duplicate fetches, Realtime connections, N+1s, indexes.
6. **QA gate.** Every change must show zero visual change (screenshots at 1440/390, light and dark) and zero customer-file contact.

## Image policy (Austin's Squoosh question)
- **Squoosh** (squoosh.app) has no API or MCP, and its Node library was abandoned in 2023. The bulk version (bulk-squoosh.vercel.app, `Arvin-xc/bulk-squoosh`, Apache-2.0) runs only in your browser. It's great for manual one-offs; keep using it for those.
- **For the site, we don't pre-squash originals.** We keep the full-quality master in storage and let a transform CDN cut the exact size each screen needs:
  - WebP (AVIF later via Cloudflare) at 320–2000 px.
  - Up to 2× the display size, so Retina and 4K stay crisp.
  - This beats a single squashed file: a phone gets 40 KB, a 4K desktop gets the sharp 2000 px version, and nobody gets the 6 MB PNG.
- **Today:** Supabase Image Transformations. It already works on our project (a 1.47 MB PNG became a 44 KB WebP). It costs about $5 per 1,000 origin images per month beyond 100 included, so roughly $30–45/month at our volume.
- **Later option:** Cloudflare Image Transformations on Austin's zone. 5,000 free a month then $0.50 per 1,000; it adds AVIF. Switch if the Supabase bill grows.
- **Customer print files are never touched:** no transform, no re-encode, no overwrite. A hard allow-list covers marketing paths only.
- **Upload guard (PERF-4):** when staff upload marketing images in the admin, compress in the browser (jSquash/WebP in a Web Worker, max 2560 px, q85) before upload. Customer uploaders are excluded by code path, not by a checkbox.
- ⚠️ **Privacy flag found during the audit:** the public `ai-visualizer` bucket also holds customer artwork and logos (`uploads/`, `logos/`, `quotes/`). Those should move to a private bucket. This is a separate job for the security lane.

## Release rules: zero outage
- Lovable builds land on **preview only**. Nothing reaches visitors until Austin publishes.
- Risky infra changes (HTML edge caching, CDN rules, font swap, tag consolidation) ship in the **Sunday window: 09:00–11:00 Berlin** (03:00–05:00 New York, 00:00–02:00 LA). Traffic is lowest then. Each change gets a written rollback: one toggle or one Cloudflare rule off.
- No database migrations that lock big tables in the window; index builds use `CONCURRENTLY`.
- After every publish, the measurement agent re-runs the key pages within the hour.

## Roadmap
| Job | What | Risk | Status |
|---|---|---|---|
| PERF-1 | Responsive images everywhere (Supabase transforms + srcset), homepage hero rendered on the server with preload, headshot preloads removed, foil chips → WebP | low (no visual change) | sent 3 Oct ~18:50 UTC |
| PERF-2 | Runtime diet: case-study payload 144 → 3 rows, duplicate 624 KB fetch removed, chat lazy + no Realtime socket per visitor, gated queries, hydration fixes, prefetch on hover | low | sent 3 Oct ~18:51 UTC |
| PERF-3 | **Plan mode.** Edge caching of public HTML (s-maxage + Cloudflare Cache Rule + purge on publish), JS entry split (452 KB → <150 KB gzip), self-hosted variable Inter + Instrument Serif with preload, Tailwind admin/studio CSS split, bundle-budget gate in prebuild | needs care, Sunday window | drafted, send after the PERF-2 report |
| PERF-4 | Marketing upload guard (browser WebP), storage cache-control metadata fix (1,100 objects on `no-cache`, malformed `max-age`), WebP siblings for Studio renders | low | queued |
| PERF-5 | One Google tag: GTM only, delayed until idle; GA4 + Ads moved inside GTM. Coordinate with TRACK-1 so conversions don't break | needs care | after TRACK-1 ships |
| PERF-6 | /inspiration server-rendered page 1 + detail pages (currently client-only: the SSR title is the homepage's and there's no h1) | in progress via INSP-G2 | owned by Inspiration lane |

## Austin-only actions (Cloudflare dashboard, ~10 min)
1. **Apex redirect:** `printpeppermint.com` → `www` is a **302**. Make it a **301** (Rules → Redirect Rules, or the Lovable domain setting). That saves about 0.2–0.5 s per hit and sends the right SEO signal.
2. **Speed settings:** turn on Brotli (Speed → Optimization) if it's offered. Assets are gzip-only today.
3. **Cache Rule for static files:** `/assets/*`, `/foil-chips/*`, `/images/*` → Eligible for cache, Edge TTL 1 year. The entry JS currently shows `BYPASS`.
4. **(Sunday, with PERF-3) Cache Rule for public HTML:**
   - Eligible for cache, Edge TTL 10 min, serve stale while revalidating.
   - **Bypass** when a Supabase auth cookie is present, and for these paths: `/admin*`, `/dashboard*`, `/vendor*`, `/api/*`, `/_serverFn*`, `/login`, `/signup`, `/auth/*`, `/pay/*`, `/payment-*`, `/quote/*`, `/p/*`, `/proof-access`, `/studio*`, `/visualize/*`, `/session/*`, `/custom-quote`, `/consultation/*`, `/unsubscribe*`, plus any `?preview` query.
   - Purge everything after each Lovable publish. Or create a Cloudflare API token (Zone → Cache Purge) and the agents will purge automatically.
   - Before turning it on, confirm old `/assets/*` files still load after a publish; stale HTML must never point at deleted JS.
