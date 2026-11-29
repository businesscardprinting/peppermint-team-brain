# ERROR-PAGE-1 · A branded "we'll be right back" page instead of `{"error":true,"status":500}`, a site notice banner, and a boot smoke test

BUILD only. Don't publish (Austin publishes). Front end, server entry and one parked migration. No AI calls, no cron. Respect the PERF-SSR-1b memory budget. Read `src/server.ts`, `src/lib/serverTiming.ts` and the root route first.

## Why (Austin, 29 Oct 2026)
> "Long term, we need a branded, user-friendly error page that people see when the server is having issues like this. This is when people are not able to see the site or enter their account. There should be a banner or landing page that lets them know that some fixes or development work is happening and that they should check back soon."

On 29 Oct, 16:30–17:26 UTC, every page (storefront, login, customer portal, admin) showed a bare JSON `{"error": true, "status": 500, "unhandled": true}`. Cause: `crypto.randomUUID()` at global scope in `src/lib/serverTiming.ts` (fixed in PROD-500-FIX-1, `7af7f044c`). PROD-500-FIX-1 added a last-resort catch that calls `renderErrorPage()`. That only helps once the module has loaded. A crash at module load still gives visitors nothing. Static files (`/robots.txt`, `/version.json`) kept serving the whole time, so a static page survives a dead worker.

## Part 1 · One branded down page, in two places
1. **`public/down.html`**: a fully self-contained static file (inline CSS, inline SVG of the live header wordmark, system font stack with the house fonts as an optional `@font-face` from `/assets`; no JS bundle, no Supabase, no network call it depends on). It must render with the worker dead. Copy, in Peppermint voice, short:
   - Headline: "We're making a few adjustments."
   - Body: "The site is down for a few minutes while we fix something. Your orders, proofs and files are safe. Nothing has been charged twice."
   - "This page will refresh on its own." Tiny inline script: retry `/api/health` every 30 s with a visible countdown and reload when it returns 200 (exponential back-off to 2 min; stop after 30 min and show a "Try again" button).
   - "Need us now? info@printpeppermint.com" (mailto). No vendor names, no technical detail, no AI wording.
   - Light and dark mode, readable on a 360 px phone, `<meta name="robots" content="noindex">`.
2. **`renderErrorPage()`** returns the same markup (import the HTML string at build time from one source file so the two never drift).
   - HTML requests (`Accept` includes `text/html`) get **HTTP 503**, `Retry-After: 60`, `Cache-Control: no-store`, `content-type: text/html`.
   - `/api/*` and non-HTML requests keep a JSON body, but as `{"error":"temporarily_unavailable","retry_after":60}` with 503.
   - Keep logging the real error with `console.error`.
3. **Root route `errorComponent` / not-found boundary:** for a crash during render (not a boot crash), show the same page content inside the normal layout if the layout itself rendered, with a "Reload" button. Admin keeps its own stack-trace panel for staff only.
4. **Client-side:** a failed dynamic import / chunk load (old tab after a publish) reloads the page once (sessionStorage flag), and shows the down page if it fails again.

## Part 2 · Planned-work notice banner (for development or maintenance windows)
- Table `site_notices` (id, message, level `info|warning`, audience text[] of `storefront|portal|admin`, starts_at, ends_at, active bool, created_by). Public read of active rows in their window; owner-only write. **Migration goes to `.lovable/pending/error-page-1.sql`** (this is built outside the 06–12 UTC window). The UI must work, showing nothing, when the table doesn't exist yet.
- A thin, dismissible-per-session banner at the top of storefront, portal and admin: e.g. "We're doing some maintenance tonight 02:00–02:30 UTC. If something doesn't load, try again in a few minutes." Reuse existing banner/tone tokens; no new design language. It sits in the one-top-slot, doesn't shift the phone bottom bar, and uses no extra worker memory beyond one cached read (60 s).
- Founder-only control on `/admin/settings` (or the existing site settings page): message, audience, start/end, on/off, preview.

## Part 3 · Never again: a boot smoke test
- Add `scripts/smoke-boot.ts` (+ npm script, run in CI and before every build finishes): production build → start the worker locally on the real runtime (`wrangler dev` or the equivalent already used in PROD-500-FIX-1) → GET `/`, `/login`, `/admin`, `/api/health` → **fail the build on any 5xx or on a "Disallowed operation called within global scope" log line.**
- Lint/test: no `crypto.randomUUID`, `crypto.getRandomValues`, `Math.random`, `Date.now`, `setTimeout` or `fetch` at module top level in files imported by the server entry (extend the test PROD-500-FIX-1 added).

## Tests + reply
- Unit: `renderErrorPage()` returns 503 + Retry-After for HTML, JSON for `/api`; down.html contains no external script/style URLs; banner hidden when the table is missing or no notice is active.
- Show a screenshot of `/down.html` at 390 px and 1440 px, light and dark.
- Reply with files changed, the pending SQL file, the smoke-test output, and the commit sha. No publish.

## Not in this job (Cloudflare, Austin's infra gate)
An edge rule on our Cloudflare zone that serves this same page when the origin returns 500–599 or times out, so visitors get it even if the deploy host itself is down. Steps + rollback in `claude/incidents/site-down-2026-10-29/00-status.md`.
