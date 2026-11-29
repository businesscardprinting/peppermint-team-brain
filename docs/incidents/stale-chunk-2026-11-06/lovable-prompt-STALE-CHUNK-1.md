# STALE-CHUNK-1 · paste-ready (7 Nov 2026). The Cowork send was blocked until Austin says "send STALE-CHUNK-1".

## Finding
"Back in a Moment" / "making a few adjustments" after a publish was not a server outage.
- `client_issues` shows "Failed to fetch dynamically imported module" 36× in 72 h, from 7+ people, on /, /login, /studio and admin pages.
- Spike: 15 on 6 Nov at 19:00 UTC on `/` (routes-ClfLEplH.js), right after a publish.
- Cause: tabs or edge-cached HTML from the old build ask for JS chunks the new build deleted. The error boundary then shows the public maintenance page.
- The edge cache had probably not been purged after that publish; open tabs cause it too.

## Prompt (send as is)

# STALE-CHUNK-1 (BUILD only, no publish). Austin approved this send.

## Problem
After every publish, visitors whose page was loaded before the publish (open tabs, or HTML served from the Cloudflare edge cache) request JS chunks that no longer exist. `client_issues`: "Failed to fetch dynamically imported module" 36 times in 72 h, from 7+ people, on /, /login, /studio, /admin/orders/*, /admin/quotes/*. Spike: 15 at 6 Nov 19:00 UTC on `/` (assets/routes-ClfLEplH.js), right after a publish. The error boundary then shows the public maintenance page, so customers think the site is down.

## Do
1. **Auto-recover from stale chunks:**
   - Listen for `vite:preloadError` and catch dynamic-import failures.
   - Do one hard reload (cache-busting query param), with a sessionStorage guard: at most one reload per 60 s per path.
   - Only if the reload also fails, show "We just updated the site. Please refresh." with a Refresh button. Never the maintenance page.
   - Log kind `stale_chunk` to client_issues, with whether the reload fixed it.
2. **Error boundary:** chunk-load errors never render the public maintenance page. That page is for real server outages only.
3. **Purge the edge cache after a new build goes live:**
   - On the first server request of a new build, compare the build id (/version.json) with `site_settings.last_purged_build`.
   - If they differ, call the Cloudflare purge_everything API for zone 369e623755f5d9a82dcb123903b369e3, using the secrets CLOUDFLARE_API_TOKEN and CLOUDFLARE_ZONE_ID, under an advisory lock so it runs once.
   - Missing secrets → skip quietly and report which ones to add. No new cron.
4. **Tests:** reload guard; boundary doesn't show maintenance for chunk errors; purge once per build id.

## Limits
Additive only, no AI calls, no other changes. Run the full build and fix until it passes.
