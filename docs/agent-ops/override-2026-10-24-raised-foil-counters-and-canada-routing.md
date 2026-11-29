# Override 2026-10-24 · Raised-foil counters + Canada routing (Austin, Cowork, Josh @ Abalone Art PP-2026-0746 → RPP-2026-0746)

Fold into the top of `claude/agent-ops/standing-overrides.md` at the next board run. Wins over House Spec v2's raised-foil block where they differ.

## 1. Raised foil / raised UV: counters and gaps have a floor (lesson, measured)
Evidence from PP-2026-0746 (raised holo, 16pt matte lam, US trade line). Widest circle that fits in each counter on the press plate vs what printed:
- A 0.27 mm → filled on every card. B 0.40 mm → filled on some. O 1.32 mm → clean.
So the raised layer closes anything under ~0.4 mm.
1. **Raised foil / raised UV counters and gaps: target ≥ 0.6 mm, floor 0.5 mm** (widest inscribed circle). Under the floor = do not print it raised. Move that element to ink or flat foil, or enlarge it until it clears. This is not a flag-and-trust-the-vendor case.
2. **Never thicken letters into their counters** for raised processes. If a stroke needs weight, grow it outward only, or enlarge the word.
3. **Proof copy may only promise what the measured plate shows.** "Openings stay open" needs the counter number from the plate, at or above the floor. Proof v1 on 0746 promised it while the agent's own note said the A was tight.
4. Small type in raised foil (≈ under 3 mm cap height) defaults to ink. Offer raised only with measured counters.
5. `pp_preflight.py`: add a `raised_gap` check at 0.5 / 0.6 mm (FAIL under 0.5), alongside the existing raised line check.

## 2. Canadian customers: produce in Canada when we can (Austin, 24 Oct)
"Since [the US] put import taxes against Canada, Canada has reciprocated... we would like to submit the reprint inside the borders of Canada so we don't pay import tax a second time."
- For a customer in Canada (or anyone shipping into Canada via a US mailbox), check a Canadian route first. **SinaLite (Toronto)**: we have a reseller account, and Austin holds the login. Then ship direct to the Canadian address.
- Check the product exists there before promising: SinaLite's public raised foil is gold/silver only, and it keeps a 5 mm foil-free border on every edge (no foil bleed).
- Fallback: the US trade line, with the import fees stated up front.
- Customers never hear the vendor's name. Say "a solution to avoid the import tax" or "made closer to you".
- New Canadian vendors beyond SinaLite stay behind Austin's new-vendor gate.

## 3. Quality case hygiene
Every complaint gets a `quality_issues` row (the QC case) the same day, with the customer's photos and a measured root cause. Austin wants the chain of events checked for honesty too. On 0746 the evidence matched our plate measurements exactly, so it was genuine.
