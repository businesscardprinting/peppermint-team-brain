# Model routing policy (standing rule)

Owner: Austin. Set 2026-10-04. Updated 2026-10-13 (decision-model tier + internal tasks on Sonnet). Applies to every Cowork chat that creates or edits a scheduled task, and to every Lovable feature that calls a model.

> Austin, 2026-10-04: "I am willing to pay for higher models when the output is mission-critical. You need to help me decide which model for which kind of function."

## Pick the cheapest model that can't hurt the outcome

| Use | Model | Examples |
|---|---|---|
| No judgment: polling, counting, thresholds, stop rules, prices, dates | **no model (SQL/code)** | watchers, payment checks, clocks, health checks |
| Classify, route, gate, score, verify inside Lovable code (no text written) | **Decision model via Cloudflare Workers AI**: `@cf/cloudflare/clef-flash` default; `typesafe/jev` or `@cf/cloudflare/clef` where a bake-off on our labelled data says so (skill `typesafe-ai`) | reply intent, inbox lane, "anything for a human?", MAYDAY flag, banned-term second net, wake gate (JEV-WAKE-1) |
| Classify/extract/judge that must still run inside a Claude session | **Haiku 4.5** (subagents only; not selectable for scheduled tasks) | bulk reads, mechanical sub-jobs |
| Internal summaries, digests, filing, reports, syncs, rule checks with no customer output | **Sonnet 5.5** | morning sweep, Monday list, consult prep, board, Concierge, conversations sync, Speed weekly, brain sync, housekeeper, pricing calibration, Pinterest read + poster, archive watcher, Empath monitor |
[line removed: personal]
| Rare, mission-critical deep builds or research where Opus has visibly fallen short | **Fable 5.1** (2.5× Opus cost; draws on the same weekly pool) | big architecture builds, one-off hard problems; never on a schedule |

## Rules
1. Every `create_trigger` call names a model. Opus is never the silent default.
2. Hourly or more frequent tasks start with a STEP 0 gatekeeper: one cheap check, and stop if nothing is due. Once JEV-WAKE-1 is live, STEP 0 is `get_agent_work(lane)`.
3. A downgrade (Opus → Sonnet, Sonnet → decision model) on anything customer-facing runs in shadow first and must score within 5% on the feature's golden set. Internal-only tasks can be downgraded directly and reverted if output degrades.
4. Watching one quote or order is a DB trigger job, not an hourly Opus task (see WATCH-1 in `claude/kickoff/token-diet-engine-kickoff.md`).
5. Decision models never write customer text, set prices, judge art or production feasibility, or move money. They only gate whether that work is needed. Low confidence or an API error escalates to Claude or a human.
6. Revert: `update_trigger(trigger_id, model="claude-opus-5-5")`.

## Current assignments (2026-10-13)
- **Sonnet 5.5:** Studio live watch, Conversations sync, Command-center board, Morning sweep, Monday follow-up list, Consultation prep briefs, Order Concierge (shadow), Speed Team weekly check, Brain nightly sync, Project housekeeper, Pricing calibration, Pinterest weekly read, Pinterest poster, Archive-memory watcher (every 6 h), Empath monitor.
[line removed: personal]
[line removed: personal]
