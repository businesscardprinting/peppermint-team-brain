# Incident · 29 Oct 2026 · live site returned 500 on every page

Status: **RESOLVED 17:26 UTC** (outage ~16:30–17:26, about 55 min) by Austin's publish of PROD-500-FIX-1 (`7af7f044c`). Live build now `mvttb47d`, Server-Timing headers present.

## What happened
- From ~16:30 UTC every server-rendered route and every /api route on www.printpeppermint.com returned `{"error":true,"status":500,"unhandled":true}` after 6–12 s: storefront, `/login`, customer portal, `/admin`, `/admin/orders/*`, `/api/health`. Static files (`/robots.txt`, `/version.json`) kept answering 200. Lovable analytics: visits dropped to ~0 at 16:32.
- Francis reported it on PP-2026-0886. That order was never the problem.

## Root cause (confirmed by the PROD-500-FIX-1 job, live server logs 17:18 UTC)
- A publish went live ~16:30 UTC with the whole unpublished queue, including **PERF-SSR-1**. `src/lib/serverTiming.ts:2` ran `const isolateId = crypto.randomUUID();` at module load. The Workers runtime forbids random values in global scope (`Error: Disallowed operation called within global scope… at _ssr/ssr.mjs:1154:24`), so every request crashed before our handler.
- Fix: the id is created on the first request; a test blocks random values at module scope; `src/server.ts` now catches, logs and serves an error page instead of the JSON 500; rates/VAT fall back to seed values on failure.

## Cowork misdiagnosis (owning it)
This chat first told Austin and Francis it was a Cloudflare incident and that live code hadn't changed. Wrong. Cloudflare's ENAM Durable Objects incident (16:00 UTC) was a coincidence. The "no publish" conclusion came from seeing an old chunk name (`VoiceHint-ByB21mI5`) in `client_issues`; unchanged modules keep their hash across builds, so that proves nothing. Lesson for every outage diagnosis: **compare `/version.json` with the last known value and check whether the previous `index-*.js` now 404s before blaming a provider.** Francis got a corrected note.

## Timeline
- ~16:30 publish goes live → 500 everywhere.
- 16:50 Cowork told Austin to hold the publish (wrong cause given). 16:52 emailed Francis.
- 17:22 another Cowork chat sent MAYDAY PROD-500-FIX-1 (dropped the NFC-SPEC-1 plan). Built 17:25.
- 17:26 Austin published; 200 on home, login, health from 17:26.
- 17:31 Francis emailed the all-clear; 17:4x correction sent.
- 17:32–17:37 after publish: all checked routes 200, but every request still lands on a fresh isolate (`x-pp-isolate …:1`, `cold=1`), TTFB 5–14 s while our handler takes 0.2–1.4 s. Slowness is the separate `site-slow-2026-10-28` incident.

## Follow-ups
1. **ERROR-PAGE-1** (Austin, 29 Oct: branded "we'll be right back" page + planned-work banner). Prompt: `lovable-prompt-ERROR-PAGE-1.md`. Static `public/down.html` that survives a dead worker, 503 + Retry-After HTML from `renderErrorPage()`, `site_notices` banner with a founder toggle, and a **boot smoke test that fails the build on any 5xx** (would have caught this). Queued for the 30 Oct 06:02 UTC window (`trig_01Dy6AhT6kVmCMC28P4y86ZC`).
2. **Edge fallback (Austin's infra gate, not done):** on our Cloudflare zone, a Custom Error Rule: expression `http.host eq "www.printpeppermint.com" and http.response.code ge 500 and http.response.code le 599 and not starts_with(http.request.uri.path, "/api/")`, action = serve a stored custom error asset (the same down.html, uploaded to Cloudflare so it doesn't depend on the origin), status 503. Check the zone plan supports custom error rules/assets first; fallback is a tiny Worker route that fetches origin and swaps 5xx HTML for the stored page. Test with a forced 5xx path before enabling for everyone. Rollback: disable or delete the rule (one click, instant).
3. Uptime alarm: 1-minute external check on `/`, `/login`, `/api/health` → Needs-you + Telegram to Austin after 3 failures.
4. Tiptap `reading 'cached'` crash on admin order pages (~300 client errors since 23 Oct): small fix job.
