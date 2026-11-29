# Trade Studio: Peppermint Studio as the trade member's pitch tool (spec, 2026-10-05)

Austin (trade chat, 5 Oct): "We can sell it on features too. They get to use our studio app to ideate on their clients' projects… like added bonus or a white-label version of it as part of their member feature."

## Position
Yes, and lead with it. The trade program sells on the tool, and the discount is the floor under it.
- **Why it wins:**
  - Every concept the Studio makes is specced to our papers, foils and recipes and priced by our engine, so each pitch a designer makes funnels the order back to us. Canva or a generic AI mockup tool can't do that.
  - It also gives the $199/yr membership a reason to exist that isn't a deeper cut. Vistaprint just learned that lesson by pulling its program back from 40% to 25%.
- **Pitch it as a presentation tool, not a designer replacement:** "Pitch your client in photoreal, specced to what can actually be printed." The designer brings the art; we bring the materials, the render and the price.
- **White-label the output, not the app.** Client boards and mockups carry the designer's logo, with no Peppermint name or prices. A white-label Studio on their own domain is a different business (uptime/SLA duties, support, our brand hidden from the person who pays). Park it. SilkCards' white-label storefront has said "Coming Soon" for years.

## What a trade member gets
1. **Studio, signed in, in trade mode:**
   - Each session is tagged with `trade_account_id` and the client name ("Which client is this for?" is the first card).
   - Sessions are grouped by client in the portal.
2. **Private by default:**
   - Trade sessions never sync to the Inspiration wall (`gallery_opt_out = true`, forced).
   - They never appear in public taste-loop showcases or as marketing.
   - Internal quality grading is fine.
   - Their client's brand is under NDA by default.
3. **"Use my artwork exactly" switch:** no redesign. "Our take" stays one optional line (the Team V2 rule for agency clients).
4. **Prices:** the member sees list and trade price on every concept.
5. **Client board** (`sn_shares` audience `client`, built in AGENT-DESK-2 Part 6):
   - the designer's logo
   - "Prepared for {client}"
   - no Peppermint name or prices, or the designer's own client price if they enter one
   - no order button; the member orders
6. **Monthly render allowance by tier,** one pool shared between the Studio and their API/MCP key (AGENT-DESK-2 `trade_tiers`):

   | Tier | Renders/month |
   |---|---|
   | Hand-off | 15 |
   | Trade | 40 |
   | Trade Plus | 100 |
   | Partner | 250 |

   - Cost guard: the trade daily budget ($30) sits inside the Studio's $150/day cap.
   - First looks average about $1.12 per session, so 40 renders is roughly $10–15/month per account, covered by one order's margin.

## Membership (replaces "membership = 15% early")
- **During the 90-day pilot:** Trade Studio is included free for approved accounts. Measure:
  - sessions per account
  - sessions → quotes → orders
  - AI cost per trade order
- **At day 90**, if usage is real: the **$199/yr Trade Studio membership** = Trade Plus allowance (100 renders/month) + client boards + 15% from day one. Non-members keep Trade (40 renders, 10%).
- Later, maybe a "Studio Pro" seat for agencies with several designers (per-seat). Not before the data says so.

## Build path (who owns what)
1. **AGENT-DESK-2** (agent-quote-desk lane, written, not sent) already builds:
   - the allowance gate (`agent_desk_take`)
   - trade tiers with render allowances
   - client-safe boards
   - **Amend before sending:** the allowance must also meter human Studio sessions of trade members (one pool per team), not only API keys. It must also reuse TRADE-1's `teams` columns and `/admin/trade` instead of building `/trade` again.
2. **Studio side (Studio V3 chat owns all Studio sends; one Studio send at a time)**, a small job after AGENT-DESK-2:
   - trade-mode detection for signed-in trade members
   - the client card
   - forced gallery opt-out
   - the "Use my artwork exactly" switch
   - list + trade price on concepts
   - "Make a client board" button
   - the allowance meter in the Studio header
3. **/trade page copy:** add "Trade Studio: pitch your clients in photoreal" as the first benefit, once 1 and 2 are live (small TRADE copy job).

## Not now
- White-label Studio on the member's domain.
- Client checkout on the board with the designer's margin paid out (needs Stripe Connect / marketplace payouts).
- Per-seat agency plans.
