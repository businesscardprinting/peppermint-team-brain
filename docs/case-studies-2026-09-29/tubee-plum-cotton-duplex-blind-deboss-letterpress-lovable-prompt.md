# Add case study: TuBee — a duplex card re-specced to fit a much smaller budget

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries, placed directly after the most recently added code-registry study and before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Kismet: download each source, store `portfolio/case-studies/tubee-plum-cotton-duplex-blind-deboss-letterpress/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `tubee` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source |
|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204033_8dba0b7a-6060-4236-bd87-95165092fd9c.png |
| `concept-board` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/56176d91-e26b-4eb7-a3e9-0b8b80c73d73.png |
| `deboss-stack` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203838_c673e5d5-3353-4b18-a22e-af1c4c8b91a0.png |
| `thermo-stack` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203838_271c346b-b829-43e0-ae4f-6604ff4f0f36.png |
| `deboss-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203838_7d903757-3eb4-4a48-b511-44e3444af132.png |
| `emboss-diagram` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203838_fb818e81-6629-443c-ba9c-2b3bdc558386.png |
| `duplex-diagram` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/1656c42a-a626-405e-95a5-52e06c296ac1.png |
| `show-through` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204033_affdae96-627f-41cf-a295-04e31c67339d.png |
| `clean-back` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203839_42ab612b-2fd0-476a-94bd-b7622ada19c0.png |
| `letterpress-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203838_4cf94fd5-9701-4125-b9b5-f56260d7b066.png |
| `edge` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203837_cb1d16c3-76fd-432b-845a-4d11537dd363.png |

Three images are NOT on the black plinth, so their wells will measure light:
- `concept-board` is the designer's own flat artwork on a light grey board (very wide, about 3.09:1).
- `emboss-diagram` and `duplex-diagram` are flat diagrams on a warm off-white ground.

Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. The cards were printed and shipped
// (PP-2026-0554, Sept 2026) but never photographed, so every photograph is a
// production simulation of the ordered spec, and the captions and prose say
// so. The concept-board is the designer's own flat artwork, edited only to
// remove contact details. Replace simulations with real photos if the client
// sends any.
// Confirm TuBee (Dr. Banafsheh Azizi) and the designer, Francisca Amaral, are
// happy to be shown before this goes live.
// HELD: PANTONE 7421 U has no ink row, and the plum stock's mill is not on
// record, so neither is tagged. Both stay in specItems and prose.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `tubee-plum-cotton-duplex-blind-deboss-letterpress`
- `title`: `TuBee: re-engineering a duplex business card when the budget came back at less than half the first quote`
- `displayTitle`: `Take out steps, keep the idea`
- `constraintLine`: `A two-tone duplex card with a pressed logo, re-specced for a much smaller budget without losing the idea.`
- `clientName`: `TuBee`
- `clientUrl`: `https://ba-tubee.com`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/tubee-plum-cotton-duplex-blind-deboss-letterpress?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:designer-budget-respec-duplex-deboss`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.tubee.hero.*`)
- `heroFit`: `"contain"` (landscape hero, cards sit near the frame edges)
- `heroAlt`: `A stack of TuBee business cards with fine plum and pearl edge stripes, one card leaning against it with the TuBee wordmark blind debossed into its plum face, on a black plinth. Production simulation.`
- `seoTitle`: `TuBee Business Cards: Duplex Blind Deboss on a Budget | Print Peppermint`
- `seoDescription`: `How we re-specced a plum and cotton duplex card for a much smaller budget: why an emboss shows through backwards, what duplexing costs, and what we cut.`
- `keywords`: `["duplex business cards", "blind deboss business cards", "emboss show through", "mirrored emboss back of card", "letterpress business cards", "100% cotton duplex", "two-tone edge business card", "raised thermography vs raised spot uv", "business cards on a budget", "plum business cards"]`

### summary
`TuBee is a leadership platform founded by Dr. Banafsheh Azizi. Her designer, Francisca Amaral, brought us a plum and pearl duplex card with the logo pressed through both faces. The budget came back at less than half our first quote. On one call we worked out which steps carried the idea and which only carried cost. The card that shipped keeps the two-tone edge and the pressed logo, drops the foil and the second logo, and runs the contact side on the letterpress.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `The idea was a card made of two colours of paper: plum on the front, pearl on the back, and a thin two-tone line where they meet at the edge. The logo would be pressed into it, with no ink and no foil.`
   - `The first quote priced that idea the way we would build it with no budget in mind. The budget that came back was less than half of it. Discounting the same card was not the answer. The job was to find which steps the idea needed and take out the rest.`

2. `prose` heading `The client`:
   - `TuBee is a leadership platform founded by Dr. Banafsheh Azizi, a leadership and organisational development consultant and executive coach. The card was designed by Francisca Amaral of It's Francisca Design, a brand identity and packaging designer, who ran the project with us on her client's behalf.`
   - `Francisca's first message asked for exactly this: duplex stock, plum on one side and pearl on the other, the logo embossed on the front and pressed into the back from the same strike. She asked which stock weight and paper to use, and whether an emboss or a blind letterpress would give the cleaner result.`

3. `image` — `concept-board`, alt `Francisca Amaral's flat artwork for the TuBee card: the TuBee wordmark in a lighter plum on a deep plum front, and a pearl contact side with the name at the top and the wordmark repeated as a pale ghost across the middle. Contact details removed.`, caption `The designer's artwork. The ghosted logo on the pearl side was the part that had to go.`

4. `decision` n 1

5. `prose` heading `What the first quote was paying for`:
   - `Every step on this card is a separate pass with a person watching it. Find a plum paper that matches the brand, which is sometimes a stock we keep and sometimes one imported from a European mill. Bond it to a second sheet. Make that second sheet 100% cotton, because a pulp board does not take a good impression. Cut a metal die in the shape of the logo. Our first proposal also added a pearl-clear foil to both faces and a Pantone ink matched to the plum paper.`
   - `A business card is a small object with very little material in it. The cost is in the number of hands and setups. So the only honest way to take cost out is to take steps out.`
   - `The die is a good example. A custom logo die bought from a local offset shop for one job can cost as much as a small print budget before a single sheet is printed. We make magnesium dies in volume, and the metal can be melted down and reused, which is why it costs less here, but it is still a real line on the quote.`

6. `decision` n 2
7. `decision` n 3

8. `image` — `emboss-diagram`, alt `Flat diagram: a card front with the TuBee wordmark raised, the card back with the same wordmark mirror-reversed as a hollow, and a cross-section of one sheet bulging up into bumps with matching hollows underneath. Illustrative diagram.`, caption `Diagram: on one sheet an emboss has two sides. The back gets the logo, mirrored.`

9. `swap` index 0

10. `prose` heading `Why the logo comes through backwards`:
   - `An emboss pushes the paper up from behind. On a single sheet, the back of every raised letter is a hollow, so the logo shows on the reverse too, flipped left to right. It is not a fault. It is what an emboss is.`
   - `There are two ways to live with it. Design the back around the mirrored logo, so it looks planned: move the contact details, let the reversed shape sit in open space and play off it. Or stop it reaching the back at all, by pressing a sheet that has a second sheet bonded behind it.`
   - `A thinner single sheet is not all loss, either. It lets the die push the paper further, so the emboss stands a little taller.`

11. `decision` n 4

12. `image` — `duplex-diagram`, alt `Flat diagram in three stages: a plum sheet pressed from the front and a pearl sheet pressed from the back, the two brought together with a glue line, and the bonded card with the bumps from both pressings sealed inside. Illustrative diagram.`, caption `Diagram: press each sheet on its own, then bond. Both bumps end up inside.`

13. `image` — `deboss-macro`, alt `Close view of the TuBee wordmark blind debossed into deep plum uncoated paper under a low raking light, no ink, the card edge showing a plum layer over a pearl layer. Production simulation.`, caption `The logo in plum on plum, told only by shadow. Production simulation.`

14. `decision` n 5
15. `decision` n 6

16. `image` — `letterpress-macro`, alt `Close view of Dr. Banafsheh Azizi's name letterpressed in one deep plum ink into pearl 100% cotton, each letter sitting in a shallow bite. Production simulation.`, caption `One plum ink pressed into cotton. Small type still bites. Production simulation.`

17. `decision` n 7

18. `prose` heading `Two cheaper routes we looked at`:
   - `Raised spot UV puts a clear, shiny layer on top of the logo that you can feel. It gives depth and shine, and some people like the shine and some don't. It needs a smooth sheet, soft-touch or silk matte, so it would have taken the card off the textured uncoated paper the design was built on.`
   - `Raised thermography does a similar job on uncoated and textured paper. Printed in clear over a plum background, it lifts the logo into a soft gloss and leaves the back of the sheet untouched. That became the second option on the revised quote: a single sheet of 16pt off-white cotton, a solid plum front with the logo in raised clear thermography, and plum type on the back.`

19. `decision` n 8
20. `swap` index 1
21. `decision` n 9

22. `image` — `edge`, alt `A stack of blank duplex cards seen edge-on at plinth level, every card a thin plum layer over a thin pearl cotton layer, so the side of the stack reads as fine alternating stripes. Production simulation.`, caption `The detail the client kept: two papers, one edge. Production simulation.`

23. `prose` heading `The numbers`:
   - `The revised quote went out the same day as the call, with two options side by side and four quantities each: the duplex card with a blind deboss and one-colour letterpress, and the single-ply cotton card with raised clear thermography.`
   - `The die, the plate and the duplexing cost the same to set up for 100 cards or 1,000. So per card, quantity does most of the work. The client chose the duplex card at 500, over a smaller run or the cheaper single-ply card.`

24. `prose` heading `Why these photographs are simulations`:
   - `The cards were printed and shipped straight to the client before anyone photographed them. Francisca asked for a photo before dispatch, we told her we could take one then, and it didn't happen. That is on us.`
   - `So every photograph on this page is a production simulation, built from the approved artwork and the spec that was ordered: plum on pearl, the logo pressed blind, one ink on the cotton. They will be replaced with real photographs if we get them.`

25. `prose` heading `Where it stands`:
   - `Francisca's client chose the duplex card with the blind deboss and one-colour letterpress, 500 cards. At proof, Francisca sent final contact text and removed the logo from the pearl side, and the third proof set the plum paper match slightly away from blue.`
   - `The order went into production at the end of August and shipped to the client in the US in mid-September.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below.

1. label `Find what carries the idea`
   - wanted: `A plum and pearl duplex card with a pressed logo, on a budget less than half the first quote.`
   - constraint: `The first spec stacked matched plum stock, a duplex, a cotton ply, a custom die, pearl-clear foil on both faces and a Pantone ink.`
   - chose: `Keep the two-tone edge and the pressed logo. Take out every step that only added a pass.`
   - faqQuestion: `How do you make a premium business card cheaper without losing the design?`
2. label `Drop the foil`
   - wanted: `A tone-on-tone logo with no foil, which was the designer's original ask.`
   - constraint: `Foil costs about as much as the pressing itself, and each is its own pass.`
   - chose: `Blind pressing only. The logo is plum on plum, told by shadow, in one pass instead of two.`
   - faqQuestion: `Does foil cost more than a blind emboss or deboss?`
3. label `An emboss shows through backwards`
   - wanted: `The logo embossed on the front and pressed into the back from the same strike.`
   - constraint: `On a single sheet an emboss pushes through. The back gets a hollow copy of the logo, mirrored left to right.`
   - chose: `Either design the back around the mirrored logo so it looks planned, or press the logo in and bond a second sheet behind it.`
   - faqQuestion: `Why does an embossed logo show up backwards on the back of a card?`
4. label `Press each sheet, then bond`
   - wanted: `Keep the two-tone edge and a clean back.`
   - constraint: `Duplexing is a separate step, and the pressing has to happen before the sheets are glued or it shows on the other face.`
   - chose: `Deboss the plum sheet alone, letterpress the cotton sheet alone, then bond them. The back of each impression is hidden inside.`
   - faqQuestion: `How do you stop a deboss showing on the back of a card?`
5. label `One logo, front only`
   - wanted: `The logo repeated as a pale ghost across the contact side.`
   - constraint: `A second pressing is another die and another setup, and it fights the contact type for the same space.`
   - chose: `The logo lives on the plum face only. Francisca took the repeat off the pearl side at proof.`
   - faqQuestion: `Should a logo go on both sides of a business card?`
6. label `Put the whole card on the letterpress`
   - wanted: `A clean contact side in the brand plum.`
   - constraint: `The contact text is one colour anyway. Printing it by a second method would add a second machine and a second setup.`
   - chose: `One Pantone ink, letterpressed into the cotton. The deboss and the type both run on the same press.`
   - faqQuestion: `Can you letterpress small text like phone numbers?`
7. label `Match the ink to the paper`
   - wanted: `The contact type in the same plum as the front.`
   - constraint: `The brand plum was given in CMYK, and the nearest textile reference leaned blue. Ink on cream reads differently from dyed paper.`
   - chose: `Match the plum paper to her CMYK, nudged away from blue, then the ink to the paper: PANTONE 7421 U on the cotton.`
   - faqQuestion: `How do you match a Pantone ink to a coloured paper?`
8. label `Price a cheaper route beside it`
   - wanted: `Something with shine and depth if the duplex was still too much.`
   - constraint: `Raised spot UV needs a smooth soft-touch or silk sheet. The design was built on textured uncoated paper.`
   - chose: `Quote a single-ply cotton card with the logo in raised clear thermography next to the duplex, so the client picks on feel and price.`
   - faqQuestion: `What is the difference between raised spot UV and thermography?`
9. label `Quantity, not discount`
   - wanted: `A lower price for the same card.`
   - constraint: `Every step is hands-on craft with a fixed setup, and a full production calendar leaves no room for heavy discounts.`
   - chose: `Keep the spec honest and let quantity bring the price per card down. The client took 500 of the duplex card.`
   - faqQuestion: `Why are duplex business cards more expensive?`

### swaps
0. `givenImage`: `show-through`, `printedImage`: `clean-back`, `givenLabel`: `One sheet, embossed — the logo comes through backwards`, `printedLabel`: `Two sheets, pressed then bonded — the back stays clean`, `why`: `The same logo, two constructions. On a single cotton sheet an emboss leaves a mirrored hollow on the back. When each sheet is pressed before bonding, the show-through is hidden inside and the back is free for the contact type.`
1. `givenImage`: `deboss-stack`, `printedImage`: `thermo-stack`, `givenLabel`: `Duplex — logo blind debossed into plum`, `printedLabel`: `Single-ply — logo in raised clear thermography`, `why`: `The two options on the revised quote. The duplex keeps the two-tone edge and presses the logo in with no ink. The single-ply card prints the plum and lifts the logo into a soft gloss, with a plain cotton edge and a lower price.`

### specItems
```
"3.5 × 2 in business card",
"Duplex: 16pt plum uncoated bonded to 16pt 100% cotton, about 32pt finished",
"Plum stock matched to the brand plum",
"Plum face: TuBee logo blind debossed, no ink, no foil",
"Pearl cotton face: one Pantone letterpress, PANTONE 7421 U",
"Each sheet pressed before bonding",
"Plum and pearl two-tone edge",
"500 cards",
"Priced alongside: single-ply 16pt off-white cotton, plum both faces, raised clear thermography logo",
"Dropped from the first spec: pearl-clear foil and the second logo pressing"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["cotton_16pt"]`
- `foilIds`: `[]`
- `inkIds`: `[]` (PANTONE 7421 U has no ink row; do not substitute a nearby purple)
- `techniqueIds`: `["duplex", "blind-deboss", "deboss", "letterpress", "one-color", "spot-color", "emboss", "blind-emboss", "thermography", "raised-spot-uv", "foil-clear"]`
- `studioRecipe`: `{ product: "business-cards", paperId: "cotton_16pt", techniqueIds: ["duplex", "blind-deboss", "letterpress"] }`

### faq
1. q `Why does an embossed logo show up backwards on the back of a business card?` a `An emboss pushes the paper up from behind. On a single sheet, the back of each raised shape is a hollow, so the logo appears on the reverse too, mirrored left to right. You can design the back around it, or press a sheet that is later bonded to a second sheet so the show-through is hidden inside.`
2. q `What is a duplex business card?` a `Two sheets of paper bonded into one card, often in two different colours so the edge shows a thin stripe of each. It adds thickness, lets each face have its own colour and texture, and hides the back of any impression pressed into either sheet before bonding.`
3. q `Why do duplex business cards cost more?` a `Bonding is a separate production step with its own setup and handling, and each sheet is often pressed or printed on its own first. The better the paper, such as 100% cotton or an imported coloured stock, the more each step costs.`
4. q `Does a blind deboss show through on the back?` a `On a single sheet a deep deboss can show as a slight bump on the back. On a duplex card, where the sheet is debossed before it is bonded to a second sheet, the back stays flat.`
5. q `What is the difference between raised spot UV and thermography?` a `Both add a raised, shiny layer you can feel. Raised spot UV is a clear coating and needs a smooth sheet such as soft-touch or silk matte. Thermography is ink with a powder that swells under heat, and it works on uncoated and textured papers without affecting the back.`
6. q `Can you letterpress small text like phone numbers?` a `Yes. On soft cotton paper even fine type and phone numbers take a shallow bite you can feel with a thumb, as long as the type is not so thin that it fills in under pressure.`
7. q `How do you bring down the price of a letterpress business card?` a `Remove steps rather than asking for a discount: fewer colours, one pressing instead of two, no foil where a blind impression does the job, and one press for the whole card. Setup costs are fixed, so a larger quantity also lowers the price per card.`

`isConcept`: leave unset. This is a real client and a shipped order.

## 3. After the edit
- Run vitest (`src/__tests__/case-studies.test.ts`), the validator and the build, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/tubee-plum-cotton-duplex-blind-deboss-letterpress?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the eleven rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
