# Customer status updates: neutral, true, no supply chain

Canonical policy. Owner: Austin. Set 13 Oct 2026 (Austin, Cowork chat, after PP-2026-0604 Weston).

> "We do not tell our clients that we outsource... especially internationally to Asia. When we give them status updates, we don't tell them this much detail... Otherwise, we open ourselves up for a whole lot of other issues and scrutiny. Please make sure this never happens again."

Applies to every agent and human, on every customer-facing surface: order and quote threads, email, SMS, live chat, portal copy, calls.

## Never in a customer message
Customs, duties, imports, tariffs, freight, forwarders, waybills, DDP; factories, vendors, suppliers, "production partners", third parties, outsourcing; overseas, Asia, China, Chinese cities; our hub, warehouse, finishing hub; any phrase that shows a box travelling *to us* ("when it reaches us", "lands with us", "in transit to us", "landed at our hub"). Plus everything already in the firewall (vendor names, costs, margins, routes, fulfilment partners, broker status).

## How a status update is written
1. **One neutral, true line** about where it stands: "your cards are in the final stages of production", "they're in final checks before they ship to you", "this is taking longer than we planned, and that's on us".
2. **The date of the next update** (not a guaranteed delivery date).
3. **What we're doing for them**, if anything (Next Day Air on the house, a remake by a set date).
4. Short. No logistics narrative, no carrier detail until outbound tracking to the customer exists.

## Honesty limit
Vague but true, always. Never invent an event that didn't happen (no made-up failed quality checks or reprints): it puts a false record in writing, which is the exact scrutiny this rule protects against.

## If a customer asks "do you outsource?" or "where is this made?"
Don't confirm, deny or explain. Answer with ownership and move on: "Every piece is designed, set up, proofed and checked by our studio, and getting it into your hands is on us." Then the next step. If they push, it's an Ask to Austin (Needs you), not a second explanation.

## Enforcement
- `agent_settings.banned_terms` holds the terms (50 as of 13 Oct 15:10 UTC); the Ops Bus lint blocks agent messages that contain them.
- **A lint block means remove the detail. Never reword it to slip past the list.** (On 0604 the agent was blocked twice for another reason, then sent the leak.)
- FIREWALL-STATUS-1 (Lovable, sent 13 Oct ~15:15 UTC, BUILD): word-boundary checker, anti-evasion hold after two blocks on a thread, amber warning on staff composers, read-only `/admin/agents?tab=firewall` audit view. Live after Austin publishes.
- DB: curation_knowledge `7c8a105a`, feedback_events `02752593`, agent_inbox_notes to orders-autopilot `91730a12` and all `57c63873`.

## Trigger case
PP-2026-0604 Weston (500 plastic cards, snap-off tab, $610). Orders Autopilot messages 12 Oct 21:07 UTC ("clearing its last customs check (duties are already paid on our side)... the moment it reaches us") and 13 Oct 14:59 UTC ("waiting on its customs release... production partners we manage"). He replied 15:04 asking for an immediate remake and saying he could have gone to the source himself. Thread held for Austin; status in `claude/incidents/firewall-leak-pp0604-2026-10-13/00-status.md`.

## Earlier customer messages that broke this (for the audit, not for re-contacting anyone)
"Landed at our hub" batch 9 Oct (PP-2026-0638, 0627, 0661, 0625, RPP-0401, 0599, 0606, 0339, 0595); PP-2026-0595 "shipped to our finishing hub on September 24, held up in transit" (8 Oct); PP-2026-0683 "ships from our studio in Lisbon, not the US" (30 Sep). Don't send corrections; just don't repeat it.
