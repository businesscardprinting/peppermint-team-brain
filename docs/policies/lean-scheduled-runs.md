# Lean scheduled runs (Austin, Cowork, 2026-10-06)

Austin: "please help me execute all of this immediately" — on the AI-spend plan (Claude billing ~$1,000/day; Max 20x weekly limit used up by Monday; ~260 scheduled runs/day, each a fresh session re-reading project docs). Status and numbers: `claude/ai-spend/00-status.md`.

Applies to every scheduled task (recurring Cowork routine). Wins over the project's "orient before working" instruction for scheduled runs.

1. **STEP 0 gate first.** Before reading any project doc, do the single cheapest check for new input your task reacts to (one Gmail search with a short `newer_than`, one SQL count, or — once AGENT-WAKE-1 is live — `select * from get_agent_work('<lane>')`). If nothing is new and nothing comes due before the next run, reply one line ("<task>: nothing new") and end. No reads, no writes.
2. **Skip orient on scheduled runs.** Don't read ACTIVE-BOARD.md, MESSAGE-BOARD.md or IDEAS-INBOX.md unless your own prompt names them.
3. **Read only what the work needs.** Read the specific docs for the item in hand, not whole playbooks or boards. No subagents and no web research on quiet runs.
4. **New scheduled tasks need:** a STEP 0 gate, a stated budget/runs-per-day, the cheapest model that holds quality, and an expiry or stop rule. Hourly is the exception, not the default.
5. **Repetitive, rule-based work moves to Lovable server code** (pg_cron + SQL, or a cheap model in an edge function) once its output is stable. Agents keep judgment work only.

[line removed: personal]
