# Override 2026-10-30 (Austin, Cowork, on PP-2026-0911 Gillian / Buttercake Bakery): **no holdover cards on Quick Ship / 4over-routed fast products**

Austin: "I think we don't need holdovers if it's a quick 4over project." Francis had asked why 0911 carried a holdover (PP-2026-0912) when 0911 is already a quick 4over job.

Read with `claude/agent-ops/standing-overrides.md` and point 10 of `override-2026-10-17-4over-scope.md` (holdovers only on custom/studio 3-week products). This override restates that rule and makes it binding on every agent, because the cart ignored it.

Applies to the Orders Autopilot, Quote Autopilot / Closer, Reply Responder, Live Chat, Bob / staff assistant and any Cowork chat.

1. **A holdover exists to cover a ~3-week custom wait.** It is offered, sold, proofed, keyed or chased only when the main order is a custom/studio build with a turnaround of 10 or more business days (usually 15).
2. **Never on fast products.** That covers Quick Ship / standard / 4-business-day products and any 4over-routed simple card (flat spot UV, raised spot UV, raised foil, painted edge Quick Ship, 16pt etc.), whatever the product name says. On those the holdover lands at the same time as the real cards.
3. **If the system creates one anyway** (the cart bug, until HOLDOVER-SCOPE-1 is published): don't key it, don't seed or send a holdover proof, don't put it on the customer's proof page. Flag it to Francis / Austin, who cancels it and tells the customer. A refund is Austin's call (Stripe).
4. **Staff comps stay a human decision** (e.g. a fast product that's already late and the customer has an event). Agents still need the existing `holdover_comp` lateness gate.
5. Fix: Lovable **HOLDOVER-SCOPE-1** (`umsg_01m65wkm3re1cvy7a7j4bk1scr`, sent 30 Oct ~07:55 UTC). It gives one eligibility rule (business card + turnaround ≥ 10 business days + not Quick Ship) in the cart, Quote Pay, portal, product pages and SQL, plus a server guard in `holdover_create_child`. It also checks whether checkout holdovers were actually charged (0911 and 0894 show no $20 line).
