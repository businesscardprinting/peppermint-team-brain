# Today Board (daily team checklist) · 00-status

Started 30 Oct 2026 (Cowork, Austin chat). Page: "Peppermint Today · 30 Oct", https://claude.ai/artifact/4BeKJWM7TPAXkep8jRRMrZ (shared live ticks via artifact db collection `checks`, doc ids `d<MMDD>-<item>`). Built from orders, quote_requests, consultations, ops_tasks and stall signals; sections per owner (Austin, Francis, Bailey, Designers, vendor waits, agents), next best action, clock, call/text ladder.

Austin, 30 Oct: "this dynamic to-do list... is really cool and really helpful... is there a way we could make one of these every day and update it from the day before... a public shareable link to my team... email each team member every day... people can also see what other people are working on... a great tool for a supervisor who would replace me."

## Recommendation (Cowork, 30 Oct), awaiting Austin's go
- **Don't start a parallel job.** The Taskmaster scheduled task already emails each person a daily plan ("Your Peppermint plan for …"). The board becomes the Taskmaster's output: same link every day, unticked items carry over with their age, yesterday's done items fold into a strip, each person's email links to their section.
  - Cost: ~ +$0.50–1.50/day on Sonnet on top of the Taskmaster (~$15–45/month). Needs Austin's yes (cost rule).
- **Known limit:** ticking needs a signed-in Claude account in Austin's organization at Contributor level. Anyone else (link viewers, outside guests) can view but not tick. Team members without Claude seats see the board but close items in the admin.
- **Long term: build it into the admin as /admin/today (Lovable),** with this page as the design spec. Live data, ticks close the real order/task, role views (least privilege), history of who did what and how long things sat, zero daily tokens. Supervisor view adds pipeline (prospective quotes), current orders, reprints/quality, team load and late items. Claude's job shrinks to writing the why / next action / pick into ops_tasks overnight.
- Sequence: Claude board as the prototype for ~2–3 weeks while the team uses it, then the Lovable build (Austin publishes).

## Next
1. Austin: yes/no on Taskmaster refreshing the board daily (cost above), and whether team members get Claude seats or view-only.
2. On yes: update the Taskmaster prompt (board refresh step + carry-over from the `checks` collection), first run next business morning.
3. Later: write the TODAY-BOARD-1 Lovable prompt from this page.
