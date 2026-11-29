# AI cost discipline (Austin, 14 Oct 2026) — canonical policy

Austin's words: "Maximise the return on investment for each single AI token we buy... Don't make those choices behind the scenes on my behalf... warn me when we are entering territory that could result in autonomous token loops that are burning credits like a wildfire."

Applies to every Claude chat, scheduled task and agent in this project, every Lovable prompt we write, and every person on the team who gives instructions.

## 1. Our keys first, Lovable AI only as backup
- Every AI call on our sites uses our own provider accounts: Anthropic for Claude, Google AI Studio for Gemini / Nano Banana, plus ElevenLabs, Recraft and other direct accounts.
- The Lovable AI gateway is an automatic fallback only, used when our provider fails or runs dry. It is capped and logged.
- Never write a Lovable prompt that adds a gateway call. If a Lovable reply proposes one, stop the job and tell Austin.
- Enforced in Lovable at two levels:
  - workspace knowledge (all projects), set 14 Oct;
  - Peppermint project knowledge, set 14 Oct.

## 2. Right-size the model
- Use the cheapest model that holds quality: code or SQL first, then a classifier (Jev / Clef), then Haiku, then Sonnet.
- Use Opus 5.5 only where it clearly changes the result: customer-facing writing in Austin's voice on money threads, art direction and proof judgement, pricing on unusual builds, and anything where a mistake costs an order.
- Name the model and the reason in the task or prompt.

## 3. Warn before anything that runs on its own
Before creating or proposing any of these, tell Austin in plain words what it does, how often, which model, and the estimated cost per day and per month:
- a scheduled task;
- a listener or a one-off wake-up;
- a pg_cron job;
- a retry or regeneration loop;
- a health probe;
- a background AI call.

Do this even when the request was quick ("win this quote", "watch this thread"). Then:
- More often than hourly needs a written reason.
- Every recurring task needs a budget, a STEP 0 gate, a stop date or stop rule, and the cheapest model that works. This sits alongside `claude/policies/lean-scheduled-runs.md`.
- If a request would spawn chains of tasks that keep re-triggering each other, say so first and offer the simpler version.

## 4. Alerts beat probes
- Don't build recurring "is it alive?" tests that spend money.
- When a paid provider fails or runs out of balance, raise one alert to Austin instead: Needs you plus email today, Telegram once it is set up.
- Example: on 14 Oct, `model-liveness-check` was cut from every 6 h to once a day (04:17 UTC). AI-DIRECT-3 removes its paid image probes.

## 5. Caps on loops
Every "regenerate until it passes" loop has a hard cap on attempts and dollars, and logs each attempt. Examples: renders, voice lines, proof checks.

## 6. Austin decides
- When a cheaper path changes quality or speed, put both options and their costs in front of Austin. Don't pick for him behind the scenes.
- Default if he is silent: the cheaper option, unless it touches a customer-facing money thread.
