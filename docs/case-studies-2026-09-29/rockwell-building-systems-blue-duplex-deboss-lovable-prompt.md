# Add case study: Rockwell Building Systems — a generated concept, rebuilt for the press

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Append it after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and same mechanism as Kismet: download each source, store `portfolio/case-studies/rockwell-building-systems-blue-duplex-deboss/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `rockwell` block to `renders-2026-09.ts` with the `r()` helper (camelCase keys: `hero`, `conceptFront`, `conceptBack`, `productionFront`, `houseMacro`, `duplexDiagram`, `edgeDuplex`, `edgeFlood`, `foilMacro`, `edgePainted`, `iconArrangements`, `iconDeboss`, `proofBoard`, `materials`). Never hotlink.

| role | source | expected size |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204007_6ad86453-f494-4678-a715-a6428b547a7e.png | 2752×1536 |
| `concept-front` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/226303ba-f9c5-479a-baeb-b49a8c83d8fe.png | 1352×677 |
| `concept-back` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/c906b5e1-1881-465c-9b44-b677586ee000.png | 1373×702 |
| `production-front` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204437_47b9e668-539b-4d89-9869-d0c7b25dccf1.png | 2752×1536 |
| `house-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204007_916ab904-9bd4-41de-aa63-1f559470b3e4.png | 1856×2304 |
| `duplex-diagram` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204006_ffb1631f-4cac-4093-82a2-647dff266a81.png | 2752×1536 |
| `edge-duplex` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204006_920c3495-3cf8-4f70-ab16-5c5d3b1157d6.png | 1856×2304 |
| `edge-flood` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204006_fa130049-4b56-4461-8847-b9f1b3bfe2c7.png | 1856×2304 |
| `foil-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204007_691d2e02-f2fc-49c6-b88d-a77adce704a0.png | 1856×2304 |
| `edge-painted` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204006_9e5b6f3c-281e-4fcd-9820-cc1407110828.png | 1856×2304 |
| `icon-arrangements` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/52a59fbc-ba35-4d61-a377-49848be95690.png | 3278×789 |
| `icon-deboss` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/d6291bea-87d1-40d2-9c9f-3f7fac13a2ca.png | 1136×1419 |
| `proof-board` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/1243b122-ce40-43a7-9679-5b743f009d3a.png | 3338×1550 |
| `materials` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204006_ad966f34-8a49-4d36-86be-972599efae11.png | 1856×2304 |

Not on the black plinth, so their wells differ — measure each:
- `concept-front` and `concept-back` are the client's own flat concept (navy card, and a light-grey card with a navy band). The contact block and QR code on `concept-back` are deliberately blurred.
- `icon-arrangements` and `proof-board` are our own working boards on a warm cream page. The contact block and proof number on `proof-board` are deliberately blurred.
- `duplex-diagram` is a flat diagram on warm off-white (#F4F0E8-ish).
- `production-front` and `icon-deboss` sit on a dark rough stone rather than the smooth plinth; the well will still measure dark.
- `materials` is rehost only. It is NOT referenced in `sections`; it is kept as the mark-free Studio seed image for the case-study → Studio plan. Add it to the `rockwell` renders block anyway.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. Pre-production, and the job has
// not been ordered: every plinth photograph is a production simulation
// made before any die exists, and the captions and prose say so.
// concept-front / concept-back are the client's own generated concept
// (contact block and QR blurred on the back). icon-arrangements and
// proof-board are our own working boards (contact block blurred).
// Confirm Kari Robinson / Rockwell Building Systems is happy to be shown
// before this goes live. In September Rockwell said it may change its
// logo and colours, so recheck the mark before publishing.
// The blue paper was quoted as "16pt blue uncoated" with no mill named,
// so no blue paper id is tagged. No PMS number was fixed for the matched
// blue, so no ink id is tagged. Both stay in specItems and prose only.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `rockwell-building-systems-blue-duplex-deboss`
- `title`: `Rockwell Building Systems: a generated card concept, rebuilt so a press can make it`
- `displayTitle`: `The house, pressed once`
- `constraintLine`: `The concept showed a house in several layers of relief. A deboss die gives you one.`
- `clientName`: `Rockwell Building Systems`
- `clientUrl`: `https://www.rockwellbuilders.com/`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/rockwell-building-systems-blue-duplex-deboss?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:builder-team-cards-blue-duplex`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.rockwell.hero.*`)
- `heroFit`: `"contain"` (landscape, the leaning card sits near the left third)
- `heroAlt`: `A Rockwell Building Systems card on dyed-through navy paper leaning against a stack: a house blind debossed at one depth on the left, the ROCKWELL logo and value line in white pigment foil, the stack edge striped navy and white. Production simulation, before press.`
- `seoTitle`: `Rockwell Building Systems Business Cards: Blind Deboss on Blue Duplex | Print Peppermint`
- `seoDescription`: `How we turned a generated concept into buildable cards for a Tampa Bay shell contractor: one-level blind deboss, white pigment foil, blue paper on cotton.`
- `keywords`: `["blind deboss business cards", "navy business cards", "white foil on blue paper", "pigment foil business cards", "duplex business cards", "construction company business cards", "home builder business cards", "trade show business cards", "print an AI generated business card design", "QR code in spot colour"]`

### summary
`Rockwell Building Systems builds the shells of new homes across Tampa Bay. Kari Robinson, their business development manager, sent us a generated concept for five team cards ahead of a trade show: navy, a house rising out of the front in layers, white lettering, a QR code on the back. It looked finished, but parts of it no press can make. On one call we kept what the team liked and changed what the machines needed: one depth of deboss, white pigment foil on dyed-through blue paper duplexed to white cotton, and a blue on the back matched to the paper.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Rockwell's concept arrived as a picture: a navy card with a house stepping out of it in layers, white lettering, a white back with a black QR code. It had been made with an image generator, and it looked ready to print.`
   - `It wasn't. A generator hasn't learned what a deboss die, a foil press or a sheet of blue paper can actually do, so it shows things that get a client excited and can't be made. The job was to keep what Rockwell liked about the picture and change the rest, before anyone paid for a die.`

2. `prose` heading `The client`:
   - `Rockwell Building Systems is a residential shell contractor in Riverview, Florida. For more than fifteen years it has run the slab, masonry and framing stages for home builders, in communities from Wesley Chapel down to Naples.`
   - `Kari Robinson, their business development manager, needed cards for five people before a trade show at the end of July. The old cards had been put together in-house and the team wanted to step up. Her first message asked for navy stock with a blind debossed house, a full-colour white back, and whether duplexing would help. The house had been drawn by a generator, so she only had it as a PNG.`

3. `image` — `concept-front`, alt `Rockwell Building Systems' own generated concept for the card front: a navy card with a house silhouette on the left shown at several relief depths, and the ROCKWELL BUILDING SYSTEMS logo and value line in white`, caption `Rockwell's concept for the front. The house steps back in layers no die can press.`

4. `image` — `concept-back`, alt `Rockwell Building Systems' own generated concept for the card back: a light card with a navy band on the left and bottom, an angled dividing line, name and title, and a QR code, with the contact details and QR code blurred here`, caption `The concept back: blue band, angled line, black QR code. Contact details blurred.`

5. `decision` n 1

6. `prose` heading `Setup is the cost, not the cards`:
   - `The first question on the call was how many people needed cards. On a job like this it changes everything. Once the paper is pulled and the deboss and foil dies are made, running a hundred cards or ten thousand goes quickly. What takes the time is the queue: the press calendar is always full, and every job waits its turn behind the ones that came in first.`
   - `So all five names were quoted together, at four quantities each, with the option of one test set first. It costs a little more, and it means the first card anyone holds isn't the whole order. On average we ship about three weeks after the invoice is paid and the digital proof is approved, which is why a late-July show meant approving in early July.`

7. `decision` n 2

8. `swap` index 0

9. `image` — `house-macro`, alt `Close view of the house blind debossed into navy uncoated paper at one single depth under a low raking light, two four-pane windows and fine siding lines, the card edge showing a navy stripe over a white cotton stripe. Production simulation.`, caption `One depth under a low light. The windows read through shadow. Production simulation.`

10. `decision` n 3

11. `decision` n 4

12. `prose` heading `Two ways to make a blue card`:
   - `There are two ways to get a solid blue side with white information on it. You can start with paper that comes from the mill already blue, dyed right through, so that if you tear it in half the fibres inside are blue too. Or you can start with white paper and print the blue on.`
   - `Blue paper is blue all the way through and takes a deboss well, but ink won't carry the white: offset inks are translucent, so white ink barely shows on blue. The white has to be foil. And because the back of Rockwell's card is white, the blue sheet gets glued to a white cotton sheet, and the blue on the back is printed in an ink mixed to match the paper.`
   - `Printing a blue flood on white paper is simpler, and priced about the same. The card just stays white inside, and the edges show it. Either way was viable. Asked which we would choose, our answer was the blue paper glued to white cotton, with the back ink matched to it.`

13. `image` — `duplex-diagram`, alt `Flat cross-section diagram of the card: a navy ply glued over a white cotton ply, a one-level deboss pressed into the navy, a thin white foil layer on the face and a thin navy ink layer on the back. Production simulation.`, caption `The build in section: blue over white cotton, pressed once. Production simulation.`

14. `swap` index 1

15. `decision` n 5

16. `image` — `foil-macro`, alt `Macro of the Rockwell icon tile and the first letters of ROCKWELL stamped in non-metallic white pigment foil on navy uncoated paper, with a slightly irregular stamped edge on the thin frame lines. Production simulation.`, caption `White pigment foil: opaque, matte, a little hand-made. Production simulation.`

17. `decision` n 6

18. `decision` n 7

19. `image` — `edge-painted`, alt `A stack of navy cards seen at plinth level with every edge hand-painted in a flat matte navy matched to the paper, no white showing. Production simulation.`, caption `The option we offered: edges hand-painted in the matched blue. Production simulation.`

20. `decision` n 8

21. `image` — `icon-arrangements`, alt `Our working board with three front layouts for Rockwell Building Systems, each using the company's own icon as a large blind deboss on navy: centred above the logo, bleeding off the top right, and replacing the logo tile`, caption `Our working board: three ways to press Rockwell's own icon into the front.`

22. `image` — `icon-deboss`, alt `Close view of the Rockwell icon, a house tower with two four-pane windows and a diagonal beam, blind debossed at one depth into navy uncoated paper, the duplex edge striped navy and white below. Production simulation.`, caption `The company's own mark, pressed once into blue paper. Production simulation.`

23. `image` — `proof-board`, alt `Our July proof board for Rockwell Building Systems: the navy front with the icon blind debossed and the logo in white pigment foil, and the cotton back with the logo in blue and the contact block blurred here`, caption `Our July proof: foil and deboss on blue, one blue on cotton. Contact details blurred.`

24. `prose` heading `Why simulate before press`:
   - `Generated mockups have become the way many clients show us what they want, and they are a good way to talk. The problem is that they show relief, glow and colour that no press will reproduce, and a client who approves a picture expects the picture.`
   - `So the promise on the call was a production-accurate version of the same card, about 95% of what would arrive: the same layout on the same paper, with only the finishes we would actually run. Every photograph on this page is that kind of production simulation, made before press. Real photographs replace them when the cards are printed.`

25. `prose` heading `Where it stands`:
   - `The cards have not been printed. Five days after the call, with the show about two weeks out, Rockwell chose not to rush a card they wanted to get right and paused until after the show. We agreed: something simple for the show, and these done properly when there is time. We sent the icon layouts and a cleaned-up proof that same day.`
   - `In September Rockwell asked to hold the cards a while longer. The spec on this page, the files and the quote are ready for when they are.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below; don't reword them into those terms.

1. label `Five names, one setup`
   - wanted: `Cards for five people before a late-July trade show, possibly one test set first.`
   - constraint: `On a die-and-foil job the time and cost sit in preparation: pulling the paper, making the deboss and foil dies, mixing the ink. After that, one name or five runs at nearly the same speed.`
   - chose: `Quote all five names at 100, 250, 500 and 1,000 cards each, with a single test set offered first for a little more.`
   - faqQuestion: `Does ordering business cards for five people cost five times as much?`
2. label `One level of deboss`
   - wanted: `The house pressed into the front at several heights, the way the concept showed it.`
   - constraint: `A standard deboss die presses to one depth: the shape is either pressed or it isn't. Stepped heights need a sculpted multi-level die, which is hard to justify on five small sets.`
   - chose: `One level. Kari only wanted the house to be felt, so a single depth does the job.`
   - faqQuestion: `Can you deboss a design at several different depths?`
3. label `A flat dividing line`
   - wanted: `The angled line between the blue band and the white on the back, shown raised in the concept.`
   - constraint: `Every raised or foiled element is another die and another pass, and the line was never meant to be the feature.`
   - chose: `Print the line flat in the matched blue. No foil, no relief.`
   - faqQuestion: `Does every raised or foiled element on a card add cost?`
4. label `Blue paper, not a blue flood`
   - wanted: `A solid blue side with white information on it.`
   - constraint: `Offset inks are translucent, so white won't print onto blue paper. Printing blue onto white paper works, but the card stays white inside and the edges show it.`
   - chose: `Dyed-through blue paper for the front, glued to white cotton, with the back's blue ink matched to the paper.`
   - faqQuestion: `Is it better to use coloured paper or print a solid colour on white?`
5. label `White from foil, with a warning`
   - wanted: `A crisp white logo and value line on the blue.`
   - constraint: `White on blue paper has to be foil. Non-metallic pigment foil runs on an old-style stamping press and leaves a slightly firm, hand-made edge on very fine type.`
   - chose: `White pigment foil for the logo, with a warning up front that the small value line would look stamped, not razor-sharp.`
   - faqQuestion: `How do you print white on dark blue business cards?`
6. label `QR code in the blue`
   - wanted: `A black QR code with the logo in the middle.`
   - constraint: `Spot colour is priced per colour, so a black used only for the QR code is a whole extra plate. QR codes also have to be printed in ink, never foil or relief.`
   - chose: `Print the QR code in the matched blue and drop the logo from it, so the code adds no black plate.`
   - faqQuestion: `Can a QR code be printed in a brand colour instead of black?`
7. label `Let the edge show the build`
   - wanted: `Edges that suit the card, not a white flash around a blue card.`
   - constraint: `A duplex card shows both plies on its edge: a stripe of blue over a stripe of white. Some teams like the detail; some want it gone.`
   - chose: `Leave the two-tone edge natural, with hand-painted blue edges offered as an option for the team to decide.`
   - faqQuestion: `Why does a duplex business card have a striped edge?`
8. label `We draw the die art`
   - wanted: `Use the house silhouette the team already had as a high-resolution PNG.`
   - constraint: `A die is cut from clean vector outlines. A traced PNG gives soft, wobbly walls, and a generated drawing carries detail a die can't hold.`
   - chose: `Our team redraws the artwork as clean vector for the die, and we suggested debossing Rockwell's own icon instead.`
   - faqQuestion: `Can you make a deboss die from a PNG file?`

### swaps
0. `givenImage`: `concept-front`, `printedImage`: `production-front`, `givenLabel`: `The concept — relief in stacked layers`, `printedLabel`: `The plan — one depth, white pigment foil`, `why`: `The concept is a picture of an idea: the house steps back in layers and the lettering glows. The production version keeps the layout and the feeling and changes only what a press can't do: one depth for the house and the corner line, and white made with foil.` (Both images are landscape; let the swap wells contain them rather than crop.)
1. `givenImage`: `edge-duplex`, `printedImage`: `edge-flood`, `givenLabel`: `Blue paper on white cotton — a two-tone edge`, `printedLabel`: `White board printed blue — a white edge`, `why`: `Dyed-through paper is blue all the way through, so the edge shows blue over the white back ply. A printed flood is only ink on the surface, so the edge is white paper core. Both are good cards; the edge tells you which one you're holding.`

### specItems
```
"3.5 × 2 in, square corners",
"5 names × 100, 250, 500 or 1,000 cards each",
"Optional single test set before the full run",
"Duplex, about 32pt: 16pt dyed-through blue uncoated + 16pt white cotton",
"Front: blind deboss at one level, house (or Rockwell's own icon)",
"Front: logo in non-metallic white pigment foil",
"Back: spot colour, blue ink matched to the blue paper",
"QR code printed in the matched blue, no black",
"Dividing line printed flat, no foil or relief",
"Edges: natural blue-over-white; hand-painted blue offered as an option",
"Artwork redrawn as vector for the dies by our team",
"About three weeks from paid invoice and approved proof"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["cotton_16pt"]`
- `foilIds`: `["chenhui-chenhui-pigment-opaque-white"]`
- `inkIds`: `[]`
- `techniqueIds`: `["blind-deboss", "deboss", "multi-level-emboss", "foil", "foil-pigment", "foil-white", "duplex", "spot-color", "letterpress", "edge-paint"]`
- `studioRecipe`: `{ product: "business-cards", foilIds: ["chenhui-chenhui-pigment-opaque-white"], techniqueIds: ["blind-deboss", "foil-pigment", "duplex"] }` — no `paperId` on purpose: the defining blue stock has no registry row, and leaving `paperId` off lets the single foil id carry into the Studio handoff.

### faq
1. q `Can you print a business card from an AI-generated mockup?` a `Yes, as a starting point. A generated mockup shows the idea, not the method: it often shows relief at several depths, glowing white on dark paper or finishes that can't be combined. We keep the layout and the feeling, redraw the artwork as vector for the dies, and show a production-accurate simulation and a digital proof before anything is made.`
2. q `What is the difference between a single-level and a multi-level deboss?` a `A single-level die presses the whole shape to one depth, so it is either pressed or it isn't. A multi-level or sculpted die steps or models the depth inside the shape. It costs more to make and suits a hero mark or a larger run more than a small team order.`
3. q `How do you print white on a dark blue business card?` a `With foil. Offset inks are translucent, so white ink on blue paper looks weak. Non-metallic white pigment foil is stamped with heat and pressure and stays opaque. On very fine type its edge looks slightly hand-made rather than razor-sharp.`
4. q `Is it better to use coloured paper or print a solid colour on white paper?` a `Coloured paper is coloured all the way through, so the edge matches, the surface keeps its texture and it takes a deboss well. Printing a flood of colour on white is flexible and priced about the same, but the edge shows the white core unless it is painted.`
5. q `Why does a duplex business card have a striped edge?` a `A duplex card is two sheets glued together. When the sheets are different colours, the cut edge shows both, like a blue stripe over a white one. You can keep it as a detail or have the edges hand-painted one colour.`
6. q `Can a QR code be printed in a brand colour instead of black?` a `Yes, if the colour is dark enough against the paper. A deep blue on white works well. Print it in ink, never foil or relief, and scan the proof with a phone before approving.`
7. q `Does ordering business cards for several people cost much more than one?` a `Much less than you'd think. On a die-and-foil job most of the cost is setup: the paper, the dies and the ink. Once those are made, each extra name costs far less than the first.`

`isConcept`: leave unset. This is a real client and a real quote, not a design exercise.

## 3. After the edit
- Run vitest (`src/__tests__/case-studies.test.ts`), the case-study validator and the build, and confirm zero errors for this slug (including the asset-host check: no third-party hosts).
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/rockwell-building-systems-blue-duplex-deboss?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the fourteen rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
