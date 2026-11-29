# Experience Review · 00-status

Owner lane: User Feedback Team (extends UF-1/UF-2 `feedback_events`, the Rule Smith flow and the monthly scorecard; this is not a parallel system).
Started 2 Nov 2026 (Cowork, Austin chat during the Andres Toro call).

**Austin, 2 Nov:** "Figure out what we did that upset him and try to do it better for the next client… continually learn from each interaction… agent teams, human teams, whole organization… a joy and a childlike wonder at every touch point… clean, fun, inspiring, but also accurate, informed, educated, cost-effective."

## The loop (capture → analyse → decide → store → check)
1. **Capture ($0, server code).** CX-INCIDENTS-1 adds a `cx_incidents` table, filled every 10 min by pg_cron SQL detectors over data we already keep. Detectors:
   - frustration words in any customer message (chat, quote, order, email);
   - a request for a human not answered in 5 min;
   - a chat waiting more than 10 min in business hours;
   - a Studio session that ended without concepts;
   - a language switch on thin evidence;
   - a staff or agent customer send blocked for more than 1 h;
   - a first quote reply later than 2 business hours;
   - a thumbs-down from UF-1.
   - High-value and upset customers get severity "high" and a live page to the on-shift human through the existing Needs-you / bat-signal path.
   - Admin: an "Experience" tab with open incidents, weekly counts by kind and the trend.
2. **Analyse (weekly, cheap model).** The Experience Review scheduled task runs Monday morning on Sonnet 5.5. It reads last week's incidents, the threads, and the call transcripts of tier A/B customers. For each incident worth it, it writes a casebook entry (timeline, root cause, fix), drafts the fix (rule, Lovable prompt, agent prompt change or team training line), and posts one Needs-you card to Austin with its picks. **Not created yet:** rule 12 needs Austin's OK on cost (below).
3. **Decide.** Austin approves or edits the picks on the card (or by voice in chat). Verdicts are written the same day: rules to `claude/agent-ops/standing-overrides.md` via an override doc; agent lessons to `staff_ai_lessons` / agent prompts; team lessons to `claude/team/training/`.
4. **Store.** `casebook.md` (this folder) is the memory of what happened and why. Overrides hold the rules. Prompts hold the code fixes. The casebook is mined quarterly into the brain repo.
5. **Check.** The monthly scorecard (User Feedback Team) adds incident counts by kind and by touchpoint, time to first human reply, and fix status. A fix isn't "done" until its incident kind drops.

## "Wonder standard" per touchpoint (what good looks like; the weekly review grades against it)
- **Studio:** never a dead end. Something beautiful or an honest handoff within 90 s, and no question the upload already answers.
- **Live chat:** a reply in 2 min, a human in 10 min when asked, the customer's own language, no robot tells.
- **Quote:** first reply within 2 business hours, a pick with a reason, a true render, one clear next step.
- **Call:** prep card, a recap within 1 h, promises logged as ⏰ items.
- **Checkout:** the price shown equals the price charged, no surprise lines, a thank-you that sounds human.
- **Proof / production / delivery:** proactive updates before they ask, the guarantee kept, a delight moment at unboxing.

## Shipped today
- Andres post-mortem → `casebook.md` (first entry).
- Rule: `claude/agent-ops/override-2026-11-02-every-touchpoint-learns.md`.
- Prompts written:
  - `lovable-prompt-CX-INCIDENTS-1.md`
  - `lovable-prompt-LIVECHAT-HUMAN-LANG-1.md`
  - `lovable-prompt-STUDIO-DEADEND-2.md`

## Pending (Austin)
1. **Send the three prompts** in the next 06:00–12:00 UTC window (Tue 3 Nov). All have migrations, cron or edge functions. Pick: a one-off scheduled task at 06:07 UTC sends them in order and logs them (one Sonnet run, about $0.50 once). Default if silent: they wait for the next live Cowork session in the window.
2. **Weekly Experience Review task:** Mondays 08:xx Berlin, Sonnet 5.5, a quiet gate (exits at about $0.05 when there are no incidents), about $1–3 per run, so **about $5–12/month**. Default if silent: not created.
3. Austin publishes after each build (publish is Austin-only).

## Next step
After the window builds, read the results. Backfill `cx_incidents` for Oct 1 – Nov 2 (SQL only) so the first weekly review has a month of data, and check the Andres case shows up as 5 incidents.
