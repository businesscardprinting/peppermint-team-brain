# Override 2 Nov 2026: rush isn't forbidden; we move fast for important clients

**Source:** Austin, in chat, 2 Nov 2026 ~18:15 UTC, after the Ops Bus refused the Dreamer Doer holdover option for "rush" and "next-day air included" wording. Verbatim:
> "We don't need a rule that blocks anything like rush. In general, we need to give the sentiment that we're not great at rush, but sometimes, when it's an important client or important project, we can move fast. We do things like next-day air shipping and sometimes express production with temporary cards while they wait on the big order... maybe we need to adjust however that verbiage is written in that guardrail."

**Supersedes:** `override-2026-10-20-shipping-upgrade-not-rush.md` §2 (the ban on "Rush" in option names and on "rush/express production" wording) and the wording ban in `override-2026-10-22-shipping-display-and-production-speed.md` §5–6. The rest of those files still stands. Read together with `override-2026-11-02-rush-best-effort-and-reorders.md`.

## The sentiment (how we talk about speed)
- **Lead with what we are.** Our strength is extreme quality and extreme customization, not speed.
- **Then say what we can do.** For an important client or project we can move fast:
  - a priority slot in production;
  - express production where the press offers it;
  - next-day air;
  - temporary or holdover cards that carry them while the main order is made.
- **House line** (adapt freely): "Speed isn't really our specialty: we're built for craft and customization. But for projects like yours we can move fast, with priority production, next-day air, and temporary cards to carry you while the main order is made."

## Rules
1. **"Rush", "priority" and "express" are allowed** in quote options and messages when the option really includes faster handling. The name should say what it is: "Holdover cards · priority + next-day air", not just "Rush".
2. **Next-day air may be included in an option price** when it's part of a priority package and the option says so ("Next Day Air included"). Otherwise ground is included and air is a checkout add-on, as before.
3. **Always honest about the date.**
   - A rush is best effort, never a guarantee.
   - The priority fee isn't refundable if the date slips (said before they pay).
   - Payment starts the work.
   - Never write "guaranteed by <date>" unless Austin personally guarantees it.
4. **A shipping upgrade alone still doesn't speed production.** Say so when the customer buys only air.
5. **No urgency marketing on the site or in ads:** no countdowns, no "need it tomorrow?". Speed stays a calm offer in quotes and conversations, not a hook.

## Platform
- The Ops Bus lint ("Option reads as rush production…") currently **blocks** options with these words. Fix: Lovable **RUSH-LINT-2** (`claude/agent-ops/lovable-prompt-RUSH-LINT-2.md`). It becomes a non-blocking note that only checks for an honest best-effort line, and the only hard block left is the word "guaranteed".
- RUSH-LINT-2 is queued for the 3 Nov 06–12 UTC window.
