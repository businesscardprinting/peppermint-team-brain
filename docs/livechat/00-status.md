# Live chat · 00-status

Owner lane: Live Chat (this file). Rules: `claude/agent-ops/override-2026-11-05-livechat-blend.md`. Audit of AI that annoyed customers lives in Experience Review (`claude/user-feedback/experience-review/00-status.md`); this lane uses its detectors and does not run a parallel audit.

## Facts, 5 Nov 2026 (live DB, last 30 days)
- 144 chats, 142 with email (gate works). 15 became quotes (10%).
- **Concierge `mode` = `shadow`**: the AI answered 0 chats. `cover_grace_seconds` 180, `staffed_hours` empty, `persona_title` "AI assistant".
- First human reply: median **~4 h 14 min**, p90 ~20.6 h. Only 20 of 144 got a human within 2 min; 89 waited over 30 min; 17 never got a reply.
- Peak 15:00–20:00 UTC (US morning/afternoon, Berlin evening).
- Triage isn't running: `primary_intent` null on all 144, 0 handoffs logged.

## Plan (waiting on Austin's go, nothing built)
- **Phase 1 · LC-BLEND-1 (one Lovable job, window 06–12 UTC):** cover mode on, presence-based grace (~20 s staffed, immediate off-shift), stop on staff typing, one-tap take-over, honest human-request line + page (absorbs part 1–2 of LIVECHAT-HUMAN-LANG-1), language fix, quiet AI label on first bubble, playbook of predictable answers, triage re-wired (cheap model), recap email after chats.
- **Phase 2 · LC-BLEND-2 (UI):** presence line in the widget, quick chips (quote / sample pack / book a call / my order), inline cards (sample pack, quote form prefilled from chat, booking with Austin/Bailey via CALL-ROUTE, order status), "Talk to a person" always visible, mic input.
- **Phase 3 · measure:** CX-INCIDENTS-1 detectors + chat scorecard (first reply, human-when-asked time, chat → quote/sample/booking, thumbs) human vs agent chats; weekly read in the Experience Review.
- Before Phase 1 ships: read the 191 shadow `concierge_runs` drafts to grade them against what staff actually sent.

## Decisions for Austin
1. Disclosure: quiet label (pick) — legally required, not removable.
2. Grace: 20 s staffed / immediate off-shift (pick).
3. "Text Austin" vs "text us" at the 214 number.
4. Cost: ~$15–25/month AI, under the existing $10/day / $150/month cap.

## Next step
Austin's go on the four decisions → write LC-BLEND-1 → send in the next 06–12 UTC window → Austin publishes.
