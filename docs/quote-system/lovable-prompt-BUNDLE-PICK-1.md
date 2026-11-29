# Lovable Prompt: BUNDLE-PICK-1 — customer picks which bundle lines to pay now (QUEUED, freeze)

Status: drafted 13 Oct 2026 (Austin chat, QR-2026-1398 question). **Not sent: the freeze stands.** Send when the freeze lifts and Lovable is idle; log it in that day's send log. Build only, never publish (Austin-only).

> **Context.** Bundle quotes (`quote_mode='bundle'`) are one line per piece, each with its own qty ladder and an optional `choices` upgrade (BUNDLE-CHOICES-1), and **every line is required**: one Pay button for everything. Austin wants a customer to pay for one piece, or a group of pieces, now and leave the rest for later, without staff editing the quote.

## Plan first (reply with this, then build)
Map the current bundle checkout path (quote page → checkout function → Stripe line items/metadata `option:tier:choice` → webhook → order creation, amendments, `quoted_amount`, suite discount via `quote.set_discount`, policy floor check per line). List every file and function you'll touch.

## Build
1. **Line flags** on bundle options: `optional boolean default false`, `default_selected boolean default true`. Required lines can't be unticked. Old quotes behave exactly as today (all required).
2. **Customer quote page:** a checkbox per optional line, live total, Pay button reads "Pay $X · N items". Picked qty and choice per line work as today. Mobile 390 px, no horizontal scroll.
3. **Paying a subset:** checkout charges only the ticked lines. The webhook creates the order for those lines only and records which lines were paid. Unpaid lines stay on the same public quote link under "Still open", each payable later (same flow, same link, no login). Each later payment creates a **separate order linked to the same quote** (`orders.quote_id`), shown together in admin with a "same customer suite" chip so Handy/Orders Autopilot can ship together when timing allows.
4. **Suite discount:** applies only when the customer's selection meets `discount_min_lines` (new, default = all lines). The page shows the nudge ("Add the letterhead to get the 10% suite price"). Never discount a partial selection below the line's floor.
5. **Quote status:** `quoted` → `partially_paid` (new, if needed) → `converted` when every line is paid or the rest are closed. A partially paid quote never looks closed, lost or merged (MERGE-SAFE-1 rule).
6. **Admin + agents:** admin option editor gets "Optional" and "Ticked by default" toggles; `quote.set_options` accepts both fields; `get_quote_status` returns paid / open lines.
7. **Tests:** all-required bundle unchanged (byte-identical Stripe request); subset pay → one order with only those lines; later pay → second linked order; discount only at threshold; alternatives mode untouched.

## Do NOT change
Alternatives mode, the `choices` grammar, deposits/balance flow, pricing logic, the payment ping, Stripe account settings. No new foreign keys.

Run the full build and fix until it passes. Do not publish.
