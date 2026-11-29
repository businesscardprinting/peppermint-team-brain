# Override 2026-10-14 (Austin, Cowork): **custom turnaround = "about 3 weeks" or "15 business days". Never "3 to 4 weeks".**

"On our quoting agent team, I saw a couple times the turnaround listed as 3 to 4 weeks. Don't write that. If it's a custom job, just write 3 weeks or 15 business days, but don't write 3 to 4 weeks, although it's probably somewhat accurate in some cases. 3 weeks is already really long to wait. 4 weeks is really long."

Applies to every customer-facing message from every lane: Quote Autopilot (first quotes, resends, follow-ups #1–#4), Estimating, Reply Responder, Orders Autopilot, live chat, Studio, Cowork chats. Ranks with `standing-overrides.md` (newest wins); fold it into the top of that file at the next fold.

1. **Custom/specialty builds: "about 3 weeks from proof approval"** or **"about 15 business days from proof approval"**. One per message.
2. **Never write** "3 to 4 weeks", "3–4 weeks", "3-4 wks", "up to 4 weeks", "3 to 5 weeks" or any range whose top is 4+ weeks. The customer hears the top of a range.
3. **The early-October pause clause is retired now** ("plus about a week right now for our early-October production pause"). It was due to expire 15 Oct anyway, and it pushed the stated total to ~4 weeks.
4. **Quick Ship stays "4 to 8 business days"**; 4over foil under-500 custom-shop line stays "about 3 weeks" (2026-10-07 override).
5. **Tight or missed dates:** say plainly the date won't happen and offer Quick Ship. Never stretch the stated turnaround to explain a miss. The one exception is the rare hard-copy-proof job (policy §2: proof first, then the run), where the two steps are described separately.

**Where it was coming from:** Quote playbook §6.7 ("about 3 to 4 weeks from proof approval") and follow-up templates 1A / 3B with `{{pause_clause}}`. ~20 follow-ups and quotes carried it in the last 14 days (latest 13 Oct 23:38 UTC). Fixed in `claude/quote-autopilot-playbook.md` (§3, §6.7, "Never say" list, 11.3, 11.4, templates 1A and 3B) on 14 Oct.

**Encoded:** `curation_knowledge` e4a4df2e (layer process, austin_stated, active, source `austin-cowork-2026-10-14-turnaround`); `feedback_events` edf7ccd0 (rule_candidate, down on the latest quote that used it).

**Messages already sent:** left as they are. No corrections to customers (a re-send saying "actually 3 weeks" adds noise; the next message on each thread uses the new wording).
