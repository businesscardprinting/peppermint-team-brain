# OPS-HOURS-OFF-1 · remove the customer-hours block on unprompted sends (Lovable prompt)

Austin, 16 Nov 2026: "Don't worry about their time zone. Just send the email and close the deal... we don't need all these strict blockers." Override: claude/agent-ops/override-2026-11-16-close-the-deal-no-tz-blockers.md.

---

Build only, no publish.

Problem: the Ops Bus `thread.post` handler returns `blocked_by_policy` with "outside weekday 09:00–17:30 customer time" for agent follow-ups (e.g. QR-2026-1715 at 14:18 UTC on Mon 16 Nov). This stalls the follow-up ladder: 70 quotes overdue.

Change:
1. Find the business-hours / weekday / customer-local-time check on agent customer messages (thread.post and any follow-up path; look for "09:00", "17:30", "weekday", "customer time", unknown_tz). Remove it from the blocking path. Keep it at most as a non-blocking `warnings` entry in the command result.
2. Keep every other guard exactly as is: the 4 lifetime unprompted messages cap, 36 h between unprompted messages, the 10-minute two-messages guard, thread holds, banned terms, spec-decided check, margin floors and approvals.
3. `agent_settings.quiet_start_hour/quiet_end_hour/unknown_tz_start_hour` stay 0/24/0 and must not reintroduce a block.
4. Smoke test: queue one internal `thread.post` (internal:true) on a test quote and one non-internal dry-run (or a quote with an @printpeppermint.com email) at a time that is outside 09:00–17:30 US Eastern; both return done, not blocked_by_policy.
5. Report in docs/ops-hours-off-1-report.md: the file and line you changed, the smoke result, and rollback (re-enable the check).
