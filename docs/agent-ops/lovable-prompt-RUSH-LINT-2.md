# Lovable prompt · RUSH-LINT-2 · rush wording becomes a note, not a block

**Status:** NOT SENT. Queued for the 3 Nov 06–12 UTC window (Ops Bus = edge function). BUILD only; Austin publishes.
**Why:** Austin, 2 Nov: "We don't need a rule that blocks anything like rush." Canonical rule: `claude/agent-ops/override-2026-11-02-speed-for-important-projects.md`.

---

NEW JOB (not a follow-up to any earlier message). BUILD only, do not publish.

**Context.** SHIP-NOT-RUSH-1 (20 Oct) added a lint to the Ops Bus actions `quote.set_options`, `quote.resend` and `quote.send`. It returns `blocked_by_policy` with the error "Option reads as rush production (…). Ground is included; air is a checkout add-on. State production turnaround; shipping upgrades shorten transit only." The owner has changed the policy: rush, priority and express wording is allowed, and next-day air may be included in a priority package.

**Change:**
1. Find the rush/air wording lint used by those actions; search for "reads as rush production".
2. Stop blocking on the words "rush", "priority", "express", "expedited", "next-day air included", "overnight", "air included" in option names, descriptions or specs.
3. Instead, when any of those appear, check that the option or message also contains an honest timing line. Accept any of: "best effort", "not guaranteed", "priority", "we'll do everything possible", "can't guarantee", or a production-turnaround phrase such as "business days" or "weeks from proof approval".
   - If no such line is present: return the command as `done` and add `warnings: ["speed wording without a best-effort/turnaround line"]` to its result.
   - Also post one internal quote note: `⚠️ Speed wording without a best-effort line. Check the promise.`
   - Never block for this.
4. **Keep one hard block:** the word "guaranteed" (or "guarantee") next to a date or delivery ("guaranteed by", "guaranteed delivery", "guaranteed to arrive") is blocked, unless the command payload has `austin_guarantee: true`.
5. Leave the customer-facing UI line from SHIP-NOT-RUSH-1 ("Faster shipping shortens the time in transit. Production time stays the same.") unchanged. It is still true for customers who buy only air.
6. Tests: an option named "Holdover cards · priority + next-day air", with "about 4 business days" in its specs, passes with no warning. "Rush cards" without a turnaround line passes with a warning. "Guaranteed by Friday" is blocked. "Guaranteed by Friday" with `austin_guarantee: true` passes.

**Report back:** the files and functions changed, the test results, and the rollback (revert commit). No migration is expected; if you need one, stop and say why.
