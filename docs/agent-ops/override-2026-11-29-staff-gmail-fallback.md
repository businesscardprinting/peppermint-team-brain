# Override 2026-11-29: staff may use info@ Gmail as the fallback channel to customers

**Austin, Claude chat (team rollout / Workforce Intel 2.0), 29 Nov 2026:**
"this is fine as long as it is stable 100%, I dont mind they use the info@printpeppermint.com gmail MCP to contact customers or read/scan new incoming emails if the email sending system fails in lovable or resend etc as it has for me sometimes ... or one of our strict guardrail blockers stops them from sending important info to a client ... which is another thing we need to do an audit on as well to make sure we havent been too strict to impede progress in certain cases"

Context: staff (Bailey, Francis, Tom, Aurora) are moving to Claude Team seats. Default design: all customer, order and vendor work goes through the admin / Peppermint staff connector, so it is logged under the person's name and the guardrails run.

## The rule
1. **Default path:** customer messages go out through the admin (or the staff connector once built), under the staffer's own account.
2. **Reading is always allowed:** staff may read and scan incoming mail in info@printpeppermint.com through the Gmail connector at any time.
3. **Gmail fallback for sending** from info@, replying in the customer's existing thread, is allowed when either:
   - (a) the platform's send path fails (Lovable / Resend error, bounce, outage, message not delivered); or
   - (b) a guardrail blocks a message the staffer judges important or time-sensitive for the customer.
4. **Still applies to every fallback send:**
   - Firewall: no vendor names, costs, margins, production location, freight routes or fulfillment partners; no source files, rasters only.
   - One voice: read the admin thread first; don't contradict or duplicate a recent agent or human message.
   - Hard gates unchanged: no refunds, credits or prices below floor without Austin; no source-file releases.
5. **Log it back the same session.** Post an internal note on the quote/order: `📧 Sent via Gmail fallback (<reason: send failure | guardrail block: <which>>): <message text or summary>`. The autopilots and the audit trail must see it.
6. **Report the block.** Every guardrail-triggered fallback is also logged as a `feedback_events` row (source staff, severity `rule_candidate`) naming the guardrail, so the guardrail audit can loosen or fix it.

## Open work
- **Guardrail strictness audit:** review Ops Bus / send-gate blocks for ones that stopped legitimate, important customer messages, and loosen or fix those rules. Started 29 Nov in chat; status in `claude/workforce-intel/00-status.md`.
- **"Stable 100%":** no single path can promise 100% uptime. Gmail is the designated fallback when the admin send path fails; the staff connector must fail loudly (clear error to the staffer), never silently.
