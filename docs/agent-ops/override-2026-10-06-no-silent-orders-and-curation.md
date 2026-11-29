# Override 2026-10-06 ~03:15 Berlin (Austin, Cowork, Chad Montgomery PP-2026-0726 case study): **no paid order goes quiet; curation is the product**

**Merge this block into the top of `claude/agent-ops/standing-overrides.md`** (same pattern as the art-read overrides merged at ~00:50 UTC). Until merged, it carries the same precedence.

"It should not happen that an order sits for a week, or even for more than 2 days, and doesn't get touched. Customers get nervous... they just processed their credit card for $600 on a website they never heard of before... We don't want anything to fall through the cracks. We don't want progress to be impeded by the client, by us, or by any outside factors." / "Part of our process... is not just regurgitating their artwork to them, but curating each element in their artwork so that it all comes together, like building a beautiful pizza."

Case study: `claude/estimating-dept/case-studies/PP-2026-0726-chad-silent-order.md`. Curation knowledge: `claude/estimating-dept/finish-curation.md`.

## A. No silent orders (every lane, every run)
1. **Scope: every paid, unshipped, uncancelled order is in Orders Autopilot scope**, whatever its `created_at` and whatever `safety_gates_exempt` says. The old `created_at >= 2026-10-01` / not-exempt filter is retired (it left PP-2026-0726 and eight other paid orders without an owner).
2. **48-hour ceiling:** no paid order goes 48 h without a staff or agent touch, ever. Targets stand (proof v1 within 30 min of payment with usable art; change request → next proof in 30 min).
3. **Every promise carries an owner and a time.** Any message that says someone will do something ("shortly", "Everton will prepare", "today") is paired in the same run with the assignment (designer field, agent inbox note, @mention) and a real time given to the customer.
4. **Customer message clock:** a customer message on an order (or a post-payment quote thread, ticket, chat or SMS) gets a reply from the thread owner within 2 h target, 8 h max. Unowned → Orders Autopilot owns it.
5. **Multi-channel = MAYDAY.** A customer reaching us on 2+ channels within 60 min, or using scam / robbed / fraud / chargeback / "took my money", is answered within minutes by one voice with a concrete time, and Austin is told.
6. **Stalls on the customer's side** (proof unapproved): 12 h nudge (agent), 24 h personal reach by the thread owner (resend, email, text), 72 h Ask to Austin. Stalls on the vendor side: per the vendor-chase block (nudge every ~4 h).
7. **Machine version:** STALL-1 (Lovable, sent 2026-10-06 ~03:20 Berlin) builds the watchdog (`order_stall_signals`, amber/red/MAYDAY, lane `order_stalls`). Once live, Orders Autopilot and Taskmaster read `get_order_stalls()` / the `order_stalls` lane first every run. Until it is live, run this check by SQL each Orders Autopilot run: paid, unshipped orders with no staff/agent `order_messages`, proof or assignment in the last 24 h, plus any customer message with no reply after it.

## B. Curation is the product (Estimating, Prepress Desk, live chat, Studio, humans)
1. **Walk the layers on every quote and every proof v1:** paper (dough) → ink (sauce) → foil (cheese) → other finishes (toppings); one star of the show. Name the 2–3 viable builds with their personality and trade-off, then give our pick and why, with warmth and confidence. Never just echo their art back.
2. **The quote answers everything they asked for.** Every material, colour and add-on in the request (paper, foil colour, envelopes) is quoted or answered in one line. PP-2026-0726 asked for gold, cotton and envelopes and got copper on 16pt with no envelopes.
3. **Pin colour words to a code.** "Antique gold", "vintage gold", "champagne" etc. get a foil code and a swatch (link to `/foil`, photo) before the plate is named. Austin's antique gold = **176-2M** (deep matte, #988A6C); his favourite everyday gold = **Matte Gold 171M**. Special-order roll when nothing fits: ~$75 to the customer.
4. **Trade-off chains Austin stated** (full list in finish-curation.md §1, §4b): raised spot UV for small elements, flat for large areas; hot foil sharper and better for larger areas than raised digital foil; registered emboss shows on the back → deboss → double thick → cotton → triple thick for deep pillowy deboss.
5. **CURATE-1** (Lovable, sent same time) puts the rules in `curation_knowledge`, read by live chat, Studio and the quote/order agent contexts. New lessons go in as **draft** rules (`curation.propose_rule`); Austin or Bailey promotes. Until CURATE-1 is live, read `claude/estimating-dept/finish-curation.md`.
6. **Human training** (Bailey, Francis, Tom, Aurora) is exported from the same knowledge (PDF / slides / SVG explainers / short video), never written separately. Idea logged in IDEAS-INBOX.
