# Override 2026-11-16 (after the 15 Nov quote-page outage): **schema first; never ship code that depends on a parked migration**

Austin (16 Nov, ~01:30 UTC): "please run all of this now ... I can press publish after, USA is not browsing right now."

1. Code that reads a new column, table or RPC ships in the **same window** as its migration. If the migration is parked outside the 06:00–12:00 UTC window, park the code too (feature flag, or code that tolerates the missing column).
2. Edge functions go live on save. Never save one that depends on a parked migration.
3. Legacy/fallback selects must drop **every** new column, from one shared constant.
4. Any agent writing a Lovable prompt that adds schema puts this in the prompt: "Apply the migration before saving any function that reads it; if you must park it, do not save dependent functions."
5. CI check `scripts/check-schema-drift.ts` (SCHEMA-DRIFT-GUARD-1) must pass before publish.
6. US-quiet hours (late US night / Sunday) are an acceptable emergency window when Austin says so, but the change still gets logged in the day's send log and the incident doc.

Origin: `claude/incidents/quote-page-down-2026-11-15/00-status.md`. Same failure class as AUTH-LOCKOUT (6 Oct).
