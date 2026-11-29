# Standing override 2026-10-27: spot Pantone is a cost decision, and a deadline picks the route

Source: Austin, Cowork, 27 Oct 2026, on PP-2026-0685 (Cameron Pearce / Stacey @ Crosstier Creative, 100 frosted plastic cards, paid $390). Applies to the Quote Autopilot, the Quote Closer, the Staff Quote Desk, the Orders Autopilot / Prepress Desk, live chat and every Cowork chat or human that quotes or specs a job. Read with `claude/agent-ops/standing-overrides.md`; newer than everything in it on this topic.

> "Just because a customer requests a specific feature doesn't mean that they absolutely understand what it is they're asking for and the implications on price, turnaround, and complexity. It's our job to interpret what their needs are and what their priorities are."

## Rules

1. **The default depends on the product line** (Austin's correction, 27 Oct: "I don't want to say that four-color process is the default across the board because that's not true"):
   - **Custom paper projects: spot colour is the default when the art suits it.** Austin steers most custom customers away from 4-colour process: a few flat spot inks (offset, letterpress, foil) is the Peppermint look. Spot is priced per colour per side ("location"), so the price has to carry every plate.
   - **4-colour process on custom paper only when the art calls for it:** photographic or raster art, gradients and heavy shading, or so many colours that per-colour, per-side spot pricing stops making sense.
   - **Plastic (custom or Quick Ship): 4-colour process is the default.** Spot inks on plastic raise the cost far more sharply than on paper (a screen or plate plus hand-mixed ink per colour, plus a white underbase), so spot on plastic needs a real reason: a strict brand colour the customer will pay for.
   - **All Quick Ship products: 4-colour process.** That's how the trade line runs.
2. **Read the priority before you spec.** "Pantone" from a customer or their designer is sometimes a buzzword. They think they want it until they hear it's charged per colour. Find out what actually matters (exact colour, price, date, look) and spec for that. Where spot raises the cost sharply (plastic, many colours, both sides):
   - **Mixed build:** process for most of the piece, plus one spot only for the colour process can't hit (a vivid orange or yellow, a brand colour that has to match).
   - **Full spot** when the customer is genuinely strict about colour (brand guidelines, a matched brand system) and it's priced in.
   - Teach the trade-off in one line, e.g. "Each Pantone is mixed by hand and needs its own plate, so it's priced per colour, per side."
   - Any spot build, paper or plastic, is quoted from a real vendor cost for that exact build (per colour, per side, plus white underbase where needed). Never from a 4-colour price.
3. **Never promise a build the price doesn't carry.** A quote option, spec line, proof or order note that says "3 Spot PMS + white underbase" has to be priced as exactly that. If a paid order turns out underpriced, nobody reprices it with the customer. It goes to Austin. His standing answer: honour the price and deliver a faithful equivalent build at that price (here 4-colour process), explained plainly.
4. **Ask the need-by date on every quote, and let the date pick the route.** Custom work is 3 weeks (15 business days) plus shipping. If the customer's date can't fit that, lead with the US Quick Ship (4over) version of the product, plus air shipping if the transit needs it, and offer custom as the slower step-up.
5. **4over plastic facts (US Quick Ship):**
   - 20pt clear, frosted or white plastic, round corners.
   - Sizes include 3.5×2, 3.5×1.75, 3.5×1.5, **3.375×2.125 (credit card)** and 2.5×2.5.
   - **4-colour process only. No spot Pantone, no white ink, no white underbase or blocker.** Light and paper-white areas print as clear or frosted, and inks read a little translucent.
   - Dark colours (navy, black) hold up well; light colours and fine outlines read softer.
   - Custom plastic (Pantone, white backer, 30pt CR80) goes to the Asia plastic vendors on the 3-week route.
   - Renders and messages describe the build honestly (frosted where there's no ink) and never claim a white backer.
6. **Underpriced-option check at quote time:** before sending an option with spot colours, white ink or other per-colour or per-pass costs, confirm the landed cost covers each pass (cost book or `vendor.request_quote`). If the cost isn't known, Ask vendor before sending. On plastic, you may quote 4-colour process first and mark the spot build "priced on request".

## Worked example: PP-2026-0685 (Crosstier Creative)

- **11 Sep:** a hand-built admin invoice quote (QR-2026-1091). The build itself was the team's recommendation, not the customer's ask: "use a Pantone spot colour … add an opaque white underbase". Option 1 was 3 spots (2727 C, 2386 C, 2010 C) + black + white underbase at $390 for 100. Option 2 was CMYK + white at $295 for 250. The customer picked option 1 at 100.
- The customer's own Illustrator file was already built in spot inks (Pantone Black 6 C, 2727 C, 2386 C, 2010 C), so the request looked deliberate. The price still didn't carry three spot plates plus white. The vendor's per-colour price ate the margin.
- **Paid 21 Sep.** Proof approved 25 Sep. Told "Oct 19–23" on 30 Sep. Then the vendor never acknowledged the job.
- **27 Oct:** we tried to reprice it to $675. The owner asked for the quoted build or a refund, and needs the cards for an event on **6 Nov**.
- **Austin's call (27 Oct):** honour $390 and print 4-colour process. Because of the date, offer 4over 20pt frosted, credit-card size, 4/0, no white backer, with air shipping if needed. Refund only if the date can't be met and they don't want the Quick Ship version.
- **What should have happened on 11 Sep:** it's plastic, so lead with 4-colour process (or 4over plastic if the date was tight). Ask the date and how strict the colour is. Price spot plates per colour as an upgrade from a real vendor cost.
