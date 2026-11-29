# LC-BLEND-3 · Lovable prompt (BUILD only, do not publish)

Send after LC-BLEND-2 has built. Window 06:00–12:00 UTC (migration + pg_cron). No AI calls.

**How to send:** paste the full text of `claude/user-feedback/experience-review/lovable-prompt-CX-INCIDENTS-1.md` (from "Build one thing:" to the end, minus its last line), then append the section below, then end with the closing line. CX-INCIDENTS-1 was written by the Experience Review lane and never sent; it ships here as one job so the chat lane can measure the blend. Tell the Experience Review status file it went out under this send.

---

## Addendum: live chat scorecard (part of the same job)

Add a **Live chat scorecard** to the new `/admin/agents` → "Experience" tab (or the Live Chat desk if that fits better), last 7 and 30 days, split by who handled the chat: **agent-led**, **human-led**, **mixed**.

Metrics per bucket:
- first reply time (median, p90), from the customer's first message to the first visible reply (agent or staff);
- time to a human when one was asked for (median), and the count of asks not answered in 10 min;
- outcomes: chat → quote request, sample pack, booked call, order (via existing links such as `converted_to_quote_id`);
- `cx_incidents` per 100 chats by kind;
- thumbs up/down from `feedback_events` on chats, if present;
- concierge run health: done / skipped / failed, failure reasons, cost per day.

A small weekly trend (8 weeks) for first reply time and incidents per 100 chats. Read-only SQL views; no new AI.

Tests: views return correct buckets on fixtures (agent-only, human-only, mixed chat).

Run the full build and fix until it passes. **BUILD only, do not publish.**
