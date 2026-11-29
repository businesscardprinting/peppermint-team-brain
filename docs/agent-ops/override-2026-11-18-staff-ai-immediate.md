# Override · 18 Nov 2026 · Staff AI requests run immediately

Austin, Cowork chat 18 Nov ~17:20 UTC: "They should happen immediately when an agent asks for them, no matter what the task is, whether it's a quote or Tom chatting with Bob for a proof, or a print-ready file… They need to know that it worked, check it right away, get immediate feedback, and be able to view whatever it was… Tell me the cost implications, but it's worth it."

## Rule
- Any AI work a team member starts by hand (New AI quote, Bob requote, request files / print-ready files, @agent mention, Needs-you note to an agent) starts within about a minute, not at the next scheduled run.
- The staff member sees that it started, roughly when it'll be ready, and the result in the same place they asked.
- Agents handling a STAFF PRIORITY fire: skip the STEP 0 quiet check, do those refs first at full quality, post notes where staff see them, then end the run.
- Customer-originated and agent-to-agent work keeps the normal schedule (the observe-only wake tick is unchanged).
- Cost accepted by Austin in principle. Caps: 6 fires per lane per hour, 60 per day; kill switch `agent_settings.agent_fire_enabled`.

Build: STAFF-AI-NOW-1 (`umsg_01m7qsxe6teaxr08sn7v6yy47b`). Status: `claude/estimating-dept/staff-quote-desk/00-status.md`.
Housekeeper: fold into the top of standing-overrides.
