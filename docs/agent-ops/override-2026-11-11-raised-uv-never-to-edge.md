# Override 2026-11-11 (Austin, Cowork, on Spar @ Spar Street PP-2026-1077): raised UV never reaches the edge — inset the mask

Binding on every agent that quotes, proofs, builds plates or talks finishes with a customer: Quote Autopilot / Closer, Orders Autopilot, Plate Room, Reply Responder, Live Chat, Bob, vector/art-director engine, any Cowork chat. Read with `standing-overrides.md` and `override-2026-11-04-rich-black-flat-uv-straight-art.md` (point 2 there said it first; it was not enforced).

## What happened
PP-2026-1077 proof v1 (10 Nov, Orders Autopilot run 355) shipped plates where raised gloss UV ran off the edge on both sides: BACK_3 covered the painting band full-bleed (left, right, top), FRONT_4 covered the sculpture where it runs off the bottom edge. The Pressman check passed it. Austin caught it on 11 Nov.

## Rule
1. **Only FLAT UV may bleed off the edge.** Raised UV (Scodix-type, raised clear gloss) must stop inside the trim.
2. **Default fix: pull the raised mask in 1/8 in (min) to 1/4 in from every edge it touches,** keeping it tasteful (clean inset that reads like a framed panel, or a clean stop above the edge the subject runs off). The printed art underneath still bleeds; only the gloss stops.
3. **Don't switch one side to flat UV to solve it.** Production will want both sides flat, and the customer loses the dimension they bought. Switch to flat only if the customer asks for edge-to-edge gloss and accepts flat.
4. Fallback if an inset looks wrong: drop the raised UV on that area.
5. **Quotes and renders** must describe/show raised gloss stopping short of the edge. Never promise raised gloss "edge to edge."
6. **Plate preflight check (every raised UV / raised foil mask):** no mask pixel within 0.125 in of trim. Fail = rebuild before proof. (Lovable: add to the Pressman/plate checker; logged in IDEAS-INBOX 11 Nov.)

## Addendum 12 Nov 2026 (Austin, same order): don't call raised gloss "embossing"; real logo on every proof
7. **Raised spot gloss is not embossing.** Customer-facing words: "hot foil stamping" (thin metal foil pressed on with heat) and "raised spot gloss" (a clear, thick lacquer built up on top so you can feel it). Never "raised emboss" / "embossed" for a raised-gloss build. Use "emboss" only when a die actually presses the paper. Spar asked "I thought embossed meant an impression?" after the quote and order said "raised emboss".
8. PP-2026-1077 build per Austin: **no traditional embossing.** Silver hot foil (front question, two back lines, edges) + raised spot gloss (sculpture, painting, sparstreet.com). FRONT_3-EMBOSS-REGISTERED-K100 is out of the production package.
9. **Every proof sheet carries the real Peppermint wordmark** (source: the site's `peppermintLogo` module, `#231F20` + coral `#FF4F5E`, viewBox 0 0 1000.6 186.28), small and modest. Never a typed "✱ peppermint" placeholder (Cowork's 1077 proof v2 did this; v3 fixed it). Rule already in memory/brand assets since Oct; this was a miss.

## Course-correction capture (Austin asked "do we have a system?")
Yes: a new verdict goes into an override file like this one + a line in `standing-overrides.md` + the canonical rule in memory/production rules, in the same session. The gap on 1077 was enforcement, not capture: the rule existed since 4 Nov but no check reads plate masks. Point 6 closes it.
