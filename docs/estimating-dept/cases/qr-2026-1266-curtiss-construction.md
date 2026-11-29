# Case: QR-2026-1266 · Andre Curtiss (Curtiss Construction LLC, Tillamook OR) · 5,000 black foil + deboss cards

**Status:** add to `pricing-casebook.md` section 2 on the next casebook edit. Proposed rule 13 is at the end.

- **Customer read:** owner-operator builder (custom homes and luxury renovations). Design-literate and very engaged. Reorders 5,000 about every 2 years. Opportunity B (50).
- **Thread before Austin stepped in:**
  - First quote: 32pt black duplex, matte gold foil + deboss, $995 / $1,850 / $2,950 at 1k / 2.5k / 5k.
  - He asked about cut-through. The autopilot said the CC can be cut through but is weaker, and the wordmark can't be done cleanly.
  - On 2026-10-03 at 21:20 UTC he said GO on the duplex with a sculpted textured die and no cut-through. He was waiting for the firm price and written delamination coverage.
  - Wordmark source: his separate logo image (image3), NOT the mockup font.
- **Austin's brief (Cowork, 2026-10-04 ~00:45 Berlin):** two directions, 48pt black cotton with foil + registered deboss, and a 3-layer card with a laser-cut CC over a gold-foil block and a matte silver back. All-inclusive line, $245 for the vector source file, ladder 100 / 250 / 500 / 1,000.
- **What we did instead, and why:** I flagged that he had already said yes at 5,000 without cut-through. Austin picked:
  - his build as the recommended option, with a firm price;
  - Austin's two builds as alternatives;
  - the ladder at **1k / 2.5k / 5k**, the quantities he actually buys.
  - Warranty: **6 months on delamination**, all builds.
- **Sent (msg b715c2bc, 23:05 UTC):**

  | Build | 1,000 | 2,500 | 5,000 |
  |---|---|---|---|
  | 1. Duplex textured die (rec.) | $1,350 | $2,250 | $3,350 |
  | 2. 48pt black cotton | $1,595 | $2,695 | $3,995 |
  | 3. 3-layer cut-through | $2,250 | $3,650 | $5,450 |

  All at about 2.7–2.8× on estimated landed. The cut is a steel cutting die, not a laser, because a laser leaves scorched edges on black board.
- **Renders:** casebook rule 2 recipe.
  - Text-only generations from the flat mangled the CC on 3 of 4. The cotton one turned the CC into an S.
  - Editing from a locally composited exact-art base fixed the duplex hero.
  - The best path for the alternative builds was to **edit the approved hero render** ("keep layout, change only paper / construction"). That gave cotton and cut-through versions with the monogram intact.
  - A crop of the 4K cut-through hero made a better macro than a dedicated macro edit, which inverted the cut into a negative.
- **Prepared follow-ups:** gold edge foil +$120 / $245 / $395 at 1k / 2.5k / 5k on builds 1 and 3; confirm with Hank first on cotton.
- **2026-10-04 02:40 UTC:** Andre asked for mockup-exact (mid-depth recess, smooth black, fine patina). New recommended option 4: 48pt smooth black triplex, face ply pressed before lamination: $1,795 / $2,795 / $4,295. Austin then called the pricing "way high"; VQR-2026-0022 went to Hank (both builds, 1k/2.5k/5k).
- **2026-10-04 05:29 UTC (Quote Autopilot, msg b0db4a4e):** Andre is ready to buy option 4 at 5k once the press-check photos/video match. He asked about his 10% first-order welcome (verified: WELCOME10, newsletter signup 2026-10-03 21:47 UTC), die ownership and holding period, and the reorder price.
  - Confirmed the welcome 10%: **$3,865.50 all-in, as a ceiling**; any lower reprice goes to him.
  - Die: cut for his logo, used only for his cards, kept on file with the vector art (the vector stays in-house). No tooling, artwork or storage charge on an identical reorder.
  - **Open for Austin's Monday call:** the confirmed total after the Hank reprice, the die holding period and ownership wording, and a reorder price at today's costs. Floor check: $3,865.50 is 3.2–4.3× on cost-truth landed ($900–1,200); it falls below 2.5× only if Hank's landed cost exceeds ~$1,546.
- **2026-10-05 15:53 Berlin: Hank answered VQR-2026-0022.**
  - Triplex landed (production + freight + $30): $495 / $770 / $1,270 at 1k / 2.5k / 5k, so $4,295 is 3.4× and $3,865.50 with WELCOME10 is 3.0×.
  - Duplex landed: $380 / $580 / $940.
  - Dies included. 10 production days after the holiday. Face-ply deboss 0.4–0.6 mm. Press-check photos, video and a hold offered at no extra cost.
  - The earlier $3,595 suggestion was withdrawn: it would have been 2.5× after WELCOME10.
- **Austin verdict (Cowork, 2026-10-05 ~19:40 Berlin, going into the call):**
  - **WELCOME10 is fine if it closes the deal:** $3,865.50 at 5,000. "We're making money here for sure."
  - **The vector stays in-house unless he buys the rights.** Andre is already primed on this; Austin offers the vector master file ($245) himself.
  - **No press-check promise.** Austin reframes it on the call: no photos or video off the press. What he gets is the production simulation he has already seen, plus Austin's hand-picked papers, foils and Pantones on camera once the order is paid. This became a house rule: `claude/policies/proof-and-quality-promise.md` §1 and the 2026-10-05 standing-overrides block. (Hank's free strike photos are a back-pocket option; only Austin offers them.)
  - **Austin asks on the call:** is the 5,000 for one person, or split across several employees (team sets)? He also settles die ownership.
  - **Die conflict to settle:** the Oct 4 message told Andre the die is kept on file with no tooling charge on an identical reorder, but the house line in the voice skill is "we don't keep dies". Whatever Austin says on the call becomes the rule.
- **Post-call:** waiting on Austin's outcome. The thread is on Austin hold until 2026-10-06 06:00 UTC (internal notes 0e1b62aa, f98b3808).

**Proposed rule 13: read the whole thread before executing a founder brief.** Austin often briefs from the render and the booking alone. If the customer has already chosen, declined something, or named a quantity, put the conflict in front of him in one question before sending: keep the customer's choice as the recommended option and add the founder's ideas as alternatives at the customer's real quantities. Here Austin's literal ladder (100–1,000) and a re-offer of a declined cut-through would have unsettled a customer who had already said yes.
