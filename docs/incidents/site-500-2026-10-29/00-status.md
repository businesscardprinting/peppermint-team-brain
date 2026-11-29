# Incident · Live site 500 on every page · 29 Oct 2026

**Status: RESOLVED 17:25 UTC.** About 55 min of full downtime (~16:30–17:25 UTC). Fixed forward and published.

## Root cause
`src/lib/serverTiming.ts:2` (PERF-SSR-1, commit `3807bbe54`, 28 Oct; first published ~16:30 UTC 29 Oct):
```ts
const isolateId = crypto.randomUUID();   // module top level
```
Cloudflare Workers forbid generating random values in global scope. The Worker never started, so every SSR and /api route returned `500 {"error":true,"status":500,"unhandled":true}`, including /api/health, and the Ops Bus worker stopped. The live server log showed: `Error: Disallowed operation called within global scope… generating random values are not allowed within global scope. at _ssr/ssr.mjs:1154:24`. We reproduced it in workerd (miniflare 4). Unit tests passed because vitest runs in Node.

## Fix (PROD-500-FIX-1, Lovable `umsg_01m649hrqcfp2bktpt8zvzb58r`, commits `777e7dfca` + `7af7f044c`, edit sha `a021fcf4`, 3.1 cr)
- The isolate ID is created lazily on the first request. A test now fails on any top-level random value in that file.
- Hardening in `src/server.ts`:
  - rates/VAT boot reads `.catch` back to `SEED_RATES` / `false`;
  - the timing headers are best-effort, with a passthrough when they fail;
  - a last-resort try/catch around the whole fetch serves the HTML error page instead of the bare JSON 500.
- Verified by Lovable on a production build under wrangler: `/`, `/business-cards`, `/studio`, `/custom-quote`, `/login`, `/admin`, `/api/health` all 200.

## Verified live (Cowork, 17:25–17:30 UTC)
- `/`, `/business-cards`, `/studio`, `/login`, `/admin` and `/api/health` return 200 with `x-pp-isolate` (the new code is live); `/quote` 301 → `/custom-quote` as designed.
- Ops Bus drained: everything queued during the outage ran by 17:30 (quote.set_options, proof.upload, 2× order.post_message done; stale files.sign/thread.post superseded). Agents are sending again (quote-autopilot resend 17:28).
- Supabase, data and orders unaffected throughout.

## Still open (not this incident)
- Pages take 5–10 s and every request lands on a fresh isolate (`…:1`). That is the open slowness incident `claude/incidents/site-slow-2026-10-28/00-status.md` (isolate reuse / cold start), which now has the Server-Timing data to diagnose it.
- NFC-SPEC-1 (sent 16:39) stopped at a plan approval and never built. Resend it.

## Timeline
- ≤16:29: old build live.
- ~16:30: publish of the stacked backlog (incl. PERF-SSR-1); site down.
- 16:47: Austin reports customer errors; diagnosis starts.
- 16:58: PROD-500-FIX-1 sent (queued behind the NFC-SPEC-1 plan pause).
- ~17:05: root cause found in code and reproduced in workerd.
- 17:22: Lovable fix done. ~17:25: published; site back.

## Lesson
Before publishing a stacked backlog, build production SSR and hit `/` and `/api/health` under workerd (wrangler/miniflare), not just Node tests. Server-imported modules must not generate random values, set timers or do I/O at top level.
