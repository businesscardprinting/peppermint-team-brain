# LC-BLEND-1 · Lovable prompt (BUILD only, do not publish)

Window: 06:00–12:00 UTC (has a small migration). One job. Rule: `claude/agent-ops/override-2026-11-05-livechat-blend.md`. Austin approved 12 Nov 2026.

---

Make the website live chat a **human + agent blend**: people reply first, the existing concierge covers fast when nobody does, and steps aside the moment a person shows up. Most of the machinery exists (LC-1 concierge, LC-6 cover mode in `src/lib/concierge/cover.ts` + `engine.server.ts`). This job fixes what stops it from going live, tightens the rules, and adds honest human-request handling. **Read the existing concierge code first and extend it; do not build a parallel engine.**

## Why (live data, last 30 days)
- 158 chats, median first human reply ~7 h; only 16 answered within 2 min. These are customers on the site, the likeliest to buy.
- `concierge_settings.mode = 'shadow'`, so the agent answered no one. Its shadow drafts are mostly good and often hours faster than staff.
- **57 of ~290 recent `concierge_runs` ended `failed` with reason `stuck`** (about 1 in 5). Live, that means a customer gets silence.
- Triage: `primary_intent` is null on chats and handoffs never log, so `human_roster` routing never fires.
- Staff replies are still auto-translated when `customer_language` was mis-detected (12 Nov: a reply to an English-speaking customer went out in Danish).

## 1. Reliability (do first)
- Find why runs end `stuck` (timeouts, a hung tool call, a lock, a queue pick-up gap). Fix the cause. Add a watchdog: any run not finished within 45 s is retried once; if it fails again, post a short honest holding line ("Sorry, I'm having a slow moment. Someone from the team will pick this up here and by email shortly.") and raise a Needs-you alert. Never leave a live customer with nothing.
- Log the failure reason on the run (`skip_reason` / error text), not just `stuck`.

## 2. Timing rules (cover.ts)
- Grace when someone is around (desk presence within `presence_window_seconds`): **20 s** from the customer's first unanswered message (set `cover_grace_seconds` default and current value to 20).
- Nobody around: answer right away, with the existing human pacing.
- A staff member **typing** in that conversation, or sending a message, stops the agent immediately, including mid-pacing (cancel queued bubbles not yet shown).
- Add a one-tap **"Take over"** button in the admin live chat conversation view: it marks the conversation human-owned (agent stays out for 12 h, as today) and posts nothing to the customer.
- Keep `staffed_hours` optional; presence is the main signal.

## 3. What the agent does
- Fully answers predictable questions: finishes and paper, mixing finishes, turnaround, samples, quote and order status, how to order, files after checkout. Then move to **one** next step: the custom quote form, a sample pack, a call with Austin or Bailey (`/book`), or texting us.
- Hands to a person (via the existing `human_roster` + alert channels) only when: the customer asks for a person; frustration or a complaint; tier A/B or big-ticket lead (≥ $1,500); or anything needing money, pricing exceptions, refunds or production changes (keep `action_autonomy` as is).
- When it hands off, it tells the customer honestly: "I've asked [Austin/Bailey/our orders team] to jump in. If they're not online, you'll hear back here and by email" plus a realistic time, and offers a text to our number. **Never promise a specific person or time unless a real task/alert was created**; when it promises a follow-up, create the task/alert in the same run (Needs-you item naming the customer, the ask and the deadline).
- Texting line: "text us at" the existing 214 number. Not "text Austin".
- Contact details: only real ones from settings. **Never invent email addresses** (a draft offered hello@printpeppermint.com). Support email is info@printpeppermint.com; booking is `/book`.

## 4. Human-request handling
- Detect requests for a person ("real person", "talk to a human", "someone", "speak to someone", "is anyone there", "are you a bot"). Reply honestly within the pacing, ping the roster immediately (push + SMS/WhatsApp to Austin for tier A/B or complaints, push for Bailey/Francis per `handles`), and log a handoff row.
- If no human has replied 10 min after a human request (business hours) re-alert once; outside hours, the customer already got the honest when-to-expect line.

## 5. Disclosure (legal floor, keep it quiet)
- The agent never uses a human name, never claims to be a person, and says it is AI when asked (EU AI Act Art. 50, US state bot laws).
- Show a **small, quiet "AI" label** on the agent's bubbles (first bubble at minimum), no "AI assistant" header in the widget. Set `persona_title` so the visible sender reads "Print Peppermint" with the small label.
- Rewrite the robotic opener. No "I'm Print Peppermint's AI assistant, the team's right behind me." Use the existing `coverHelloNote` honesty, in a warm, short, human register: e.g. "Hi Madie, the team's tied up for a minute, but I can help with most things here or get someone on it."

## 6. Language fix (absorbs parts 1–2 of LIVECHAT-HUMAN-LANG-1)
- Do not auto-translate staff replies unless the customer has written at least 12 words that are clearly non-English, or chose a language. Default `en`.
- Backfill: reset `customer_language` to `en` where `customer_language_source = 'detected'` and the customer's text is short or plain English.

## 7. Triage re-wired
- Set `primary_intent` on each chat from the run's intent (cheapest capable model, or reuse the run's classification; no extra call if avoidable). Log handoffs with reason and roster person.

## 8. Recap
- When a chat goes quiet for 30 min, write a short recap (decisions, open items, next step) as an internal note on the linked quote/order/customer, and email the customer a brief summary only if the agent handled part of it and something was promised. No email if staff handled it fully.

## 9. Mode and safety
- **Do not change `mode` from `shadow` in this job.** Going live is a separate switch after Austin publishes and spot-checks. Add a clear toggle on the existing concierge settings page (shadow / cover) with who changed it and when.
- Spend caps stay ($10/day, $150/month). Model stays as configured.

## Tests
- cover.ts: 20 s grace; nobody-around answers now; typing mid-pacing cancels queued bubbles; Take over blocks the agent.
- Watchdog: a hung run retries once, then posts the holding line and alerts.
- Human request: detected, roster pinged, handoff logged, honest line sent.
- No invented contact details in output (unit test the post-processor for email addresses not on an allowlist).
- Language: short English message stays `en`; staff reply not translated.

Run the full build and fix until it passes. Report the root cause of `stuck`. **BUILD only, do not publish.**
