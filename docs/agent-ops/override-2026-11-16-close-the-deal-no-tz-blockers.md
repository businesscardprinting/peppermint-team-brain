# Override 2026-11-16 (evening): close the deal, no time-zone blockers

Austin, 16 Nov 2026 ~21:35 UTC, after the Closer flagged 70 overdue follow-ups (the 14:09 UTC slot was blocked by the business-hours guard):
"Don't worry about their time zone. Just send the email and close the deal... we don't need all these strict blockers... if they're pretty typical specs, just back the margin off a little bit and close the deal."

Wins over: Closer card §2.11 (human hours), §2.8 pace cap of 3 sends per 10 min, the "follow-up runs are only 14:09 and 20:39" line in the Closer task prompts, and the 15 Nov "2.5x, no exceptions" line in §7 for closing moves on typical specs.

## 1. No time-zone or business-hours gate on follow-ups
- Follow-ups and other unprompted messages go out on any Closer run. No customer-local-hours check, no weekday check, no "unknown tz" hold.
- Every Closer run is a follow-up run. Send due follow-ups oldest first, up to 10 per run, with a short random 30–90 s gap between sends. The 36 h gap between two unprompted messages to one person, the 4-per-quote lifetime cap, and HOLD notes still apply (they protect the customer, not the clock).
- The Ops Bus business-hours block on `thread.post` is to be removed (Lovable prompt OPS-HOURS-OFF-1, 16 Nov). Until it ships, if a send comes back blocked for hours, send that follow-up as a plain Gmail from info@ (the #3 format) instead of waiting.

## 2. Close with price on typical specs
- **Typical specs** (business cards, cards, invitations, stationery, standard foil/letterpress/edge/ink builds with a real cost on file): the Closer may back the margin off to close, down to **2.0x true landed**, tied to a yes or a clear "it's the price" signal. One move per quote, no stacking. No Ask needed.
- **Below 2.0x** only with Austin's word on that quote (as on QR-2026-1977 below).
- **Wild or unpredictable specs** (boxes, books, packaging, metal/NFC, anything with an estimated cost or no cost on file, $2,000+ call-first): the 2.5x floor and call-first stay.

## 3. Austin's verdicts tonight
- **QR-2026-1977 Rachel @ Arc:** all 7 cards, new back, 750 cards (QR 250, Luke/Josh/Stuart/Erin 100, Rachel/Wesley 50) for **$800**, specs unchanged. Austin-approved below floor (~1.78x).
- **QR-2026-1715 Leticia @ Iconic Charms:** 50 at $520 sent; **$495 is authorized** if that's what closes it.
- **QR-2026-1728 Nick Capaldi:** flat foil 300 at $575 sent; close it, may go to 2.0x if he pushes on price.

Rollback: delete this file and restore the 14:09/20:39 line in both Closer prompts.
