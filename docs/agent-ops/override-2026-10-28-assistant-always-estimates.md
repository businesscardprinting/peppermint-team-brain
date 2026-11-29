# Override 2026-10-28 · Every agent and the staff assistant (Bob) estimates. Never "I won't guess."

Austin, 28 Oct 2026 ~04:23 UTC, to Bob on SP-15744 (Adam Frommelt @ Aurifil reorder), after it said "I won't guess a number":
> "We do guess numbers all the time. We estimate numbers based on our historic orders with Hank and other vendors, as well as some market data… you should have the same intelligence here. Please do your best to estimate."

Applies to: Bob (staff assistant), Quote Autopilot, Quote Closer, Orders Autopilot, every Cowork chat.

1. **Never refuse a price.** When the cost book has no exact match, estimate from the nearest real jobs and give a range with its confidence (high n≥5, medium 2–4, low 0–1). Low confidence → also ask the vendor (`vendor.request_quote`), and send or stage the preliminary price anyway.
2. **Use the house method, not invented maths:** cost-book best-match median, nudged toward p75 for missing processes, never stacked add-ons (`claude/pricing/cost-book-lookup.md`); landed + $30; customer band per casebook rule 14; never below the category floor (`agent_settings.markup_floors`). An invented markup (Bob's "1.7–1.9×") is a QA fail.
3. **Reorders:** check past runs and what they paid first (precedent), then price at today's rates. Old prices are context, not the price.
4. **Read what's already on the record** before asking anyone: saved addresses, live chat, internal notes, recent agent commands.
5. Worked example: QR-2026-1656, sent 28 Oct 05:28 UTC. Cost book VQR-2026-0012 (32pt cotton thermography, 500: $150 + $25) + edge paint + 42pt → landed ≈ $250 @500 → $625 (2.5×), 250 $445, 1,000 $950. Was $384 in Jul 2024. Hank check VQR-2026-0305.

Build that makes this true inside Bob: STAFF-ASSIST-11 (`claude/team-agent-desk/lovable-prompt-STAFF-ASSIST-11.md`, drafted, waiting for Austin's go). Review: `claude/team-agent-desk/bob-gap-review-2026-10-28.md`.
