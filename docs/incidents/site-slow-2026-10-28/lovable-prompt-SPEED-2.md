# SPEED-2 · Shrink the server bundle so isolates stay under 128 MB (the measured cause of 5–10 s pages)

Pre-approved by Austin: don't stop for plan approval. BUILD only, no publish. No AI, no cron, no Cloudflare. A migration only if truly needed and only before 11:30 UTC.

## The measured cause (Cowork, 30 Oct 08:00–08:45 UTC, its own clone of HEAD `3436117b`, `vite build` → `.output/server/wrangler.json`, `wrangler dev --local` = real workerd, heap via inspector `Runtime.getHeapUsage`)
- **Locally the isolate IS reused and the app is fast:** `/` cold 1.3–1.4 s, then warm 0.16–0.47 s; `x-pp-isolate …:1 → :12`. Warm TTFB: `/business-cards` 0.21 s, `/business-cards/foil` 0.46 s, `/studio` 0.07 s, `/admin` 0.01 s, `/api/health` 0.15 s.
- **But the isolate's heap at boot, before any page, is 152 MB** (166 MB after `/`; 179 MB after visiting 12 routes). The Workers limit is **128 MB**. Live, every request lands on a new isolate (`:1`, 30/30) and pg_net sees error **1102 (exceeded resource limits)**: the platform throws the isolate away and every visitor pays a 4–10 s boot.
- **Why: on Workers every uploaded module's source sits in isolate memory, whether it's imported or not.** Dynamic `import()` doesn't save memory here. The server bundle is **62 MB of JS in 1,798 modules** (`_ssr` 45 MB, `_libs` 14 MB).
- **Proof:** stubbing just the 4 `static-sources-*` chunks + `words-en` (20 MB of source) dropped boot heap **152.5 → 99.3 MB** (−53 MB, ≈2.6 MB heap per MB of source).

## Biggest server modules (from `.output/server`)
| KB | module |
|---|---|
| 4561 / 4533 / 4276 / 3990 | `_ssr/static-sources-0..3` (i18n static snapshot shards from PERF-SSR-1, **17.4 MB total**) |
| 2856 | `_ssr/words-en` (spelling dictionary) |
| 1678 | `_ssr/router` |
| 1335 | `_libs/heic2any` (browser-only library!) |
| 1133 | `_libs/pako+pdf-lib__fontkit+unenv` |
| 818 / 695 | `_ssr/papers.generated`, `_ssr/foils.generated` |
| 759 | `_libs/@tanstack/react-router` |
| 745 | `_libs/svix` |
| 681 | `index.mjs` |
| 621 | `_libs/@tiptap/core` (editor, client-only) |
| 613 / 557 | `_libs/pdf-lib`, `_libs/pdfjs-dist` |
| 537 | `_libs/stripe` |
| 531 | `_libs/ag-psd` |
| 526 | `_libs/recharts` (charts, client-only) |
| 518 | `_ssr/redirects` |
| 513 | `_libs/@react-email/render` |
| 466 | `_libs/jspdf` (client-only) |
| 448 / 446 / 436 / 398 | `StudioEntry`, `studies`, `guides`, `GuideArticle` |
| 365 / 323 / 311 | `node-fetch`, `canvg`, `html2canvas` (browser-only) |
| 308 / 296 / 270 / 247 | `file-setup`, `studio-tuning`, `training`, `agents` |

## Goal
**Server bundle (`.output/server`, all `.mjs`) ≤ 20 MB → boot heap ≤ 60 MB**, so isolates are reused and pages answer in ~0.2 s warm. Same pages, same output, same prices.

## Do, in this order (biggest first)
1. **i18n static snapshot (17.4 MB) out of the server bundle.** Emit it as static JSON files under the public assets (sharded per locale and per page/section), read them on demand through the **`env.ASSETS` binding** (`env.ASSETS.fetch(new Request(url))`, an internal fetch, not the public internet, so no 403 and no self-fetch loop), cache the parsed shard in-isolate (small LRU, a few shards). Fall back to source strings if a shard is missing. Same for any other build-time JSON imported by server code.
2. **`words-en` (2.8 MB) out:** same asset approach (fetched only by the text-check code path), or move text-check to a Supabase edge function.
3. **Browser-only libraries must not be in the SSR build at all:** `heic2any`, `html2canvas`, `canvg`, `jspdf`, `jspdf-autotable`, `pdfjs-dist`, `recharts`, `ag-psd`, `@tiptap/*`, `tippy.js`, `xlsx`, `utif`, `jszip` (client uses), `react-zoom-pan-pinch`, `embla` if only client. Import them only inside client-only code (`*.client.ts(x)`, `useEffect` + dynamic import, or TanStack `ClientOnly`) so Vite leaves them out of `.output/server`. Verify by listing `.output/server/_libs`.
4. **Generated data out of server JS:** `papers.generated`, `foils.generated`, `redirects`, `studies`, `guides`, `GuideArticle` content, `training`, `file-setup`, `studio-tuning`, `agents` docs, `SeoCopySection` copy, the SEO head registry shards → JSON assets read through `env.ASSETS` (or DB rows the page already queries), fetched per page, cached in-isolate. Redirects: a compact map (or Cloudflare `_redirects`, which already exists in `.output/public`) instead of a 518 KB module.
5. **Server-only heavy libraries** (`stripe`, `svix`, `@react-email/render`, `pdf-lib` + fontkit, `node-fetch`): drop `node-fetch` (Workers has `fetch`); use Stripe's fetch-based client if smaller; for PDF building, email rendering and webhook verification, **report** whether they can move to Supabase edge functions or a second Worker for `/api/*` (with the trade-offs). Don't move them in this job unless it's trivial; the steps above should already get us under the limit.
6. **Guard against regressions:** add `scripts/check-server-bundle.ts` to `prebuild`'s sibling `check:bundle` and the CI workflow (not `postbuild`, not the publish path): fails CI when `.output/server` total `.mjs` > 25 MB or any single server module > 1.5 MB, and prints the top 20. Static analysis on the build output only.

## Rules
- Nothing at module top level may throw, generate random values, set timers or do I/O. The static `check:module-scope` guard must still pass.
- Don't change any visible copy, price, URL, redirect target, SEO tag or locale behaviour. Snapshot tests for HTML of `/`, `/business-cards`, `/business-cards/foil`, `/paper`, `/case-studies`, one localized page (`/es/...`) must stay identical (except asset hashes).
- Don't touch caching headers or Cloudflare (that's SPEED-3, after this is live).

## Reply
- The server bundle total before → after (`du -sh .output/server` and the summed `.mjs` size) if the automatic preview build exposes it; if it doesn't, say so (Cowork will build and measure heap in its own workspace).
- Files changed, tests, commit sha. No publish.
