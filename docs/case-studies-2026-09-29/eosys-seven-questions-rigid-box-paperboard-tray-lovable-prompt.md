# Add case study: EOSYS — eight one-off rigid boxes, a paperboard tray and no foam

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study (currently Kismet), before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and same mechanism as Soundtoys and Kismet: download each source, store `portfolio/case-studies/eosys-seven-questions-rigid-box-paperboard-tray/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add an `eosys` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source | note |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204138_91b6e632-99cc-47fb-850b-f6874d453f71.png | 2752×1536, plinth |
| `studio-concept` | https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/sessions/f2e05288-8713-4e04-a49b-816535403f95/soft-touch-matte-lam-business-card-seven-questions-executive-briefing-kit-v1-c1.png | 1152×928, client's own concept image, dark but not our plinth |
| `lid-tops` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/f63aaefc-56eb-43a4-aae6-58f696164cdf.png | 3200×1255, client's flat artwork on a light warm-grey board (NOT plinth; well will be light) |
| `card-set` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/0752702c-1405-45d8-a9ea-563cc9e87c1f.png | 3200×1203, client's flat artwork on a light warm-grey board (NOT plinth; well will be light) |
| `tray-open` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204138_ea94482d-fe84-4ed3-8f17-10350858ad80.png | 1856×2304, plinth |
| `foam-insert` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204138_555f1493-4ccf-4a9e-a412-aba0a0797bf0.png | 1856×2304, plinth |
| `paperboard-tray` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204731_936bc9c0-162d-4673-a69d-7d95bb06abca.png | 1856×2304, plinth |
| `finger-cutout` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204137_205ac99b-6d43-4799-98b0-532790960c02.png | 1856×2304, plinth |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204137_39d42789-e78f-4558-8b8b-5a997e9c9ac2.png | 2752×1536, plinth |
| `box-anatomy` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204137_d3d0913f-9fa3-45df-84b2-6ab16b810318.png | 2752×1536, flat diagram on warm off-white (NOT plinth; well will be light) |
| `foil-lettering` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204137_25992560-e670-42e7-9cca-ed38a21cbcf4.png | 1856×2304, plinth |
| `two-lids` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204936_86c414f3-8251-4a48-9731-a1bd5cf4c879.png | 2752×1536, plinth |
| `white-lettering` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204140_3b2c0caa-9a8d-4979-9acd-ba26d567eaf7.png | 1856×2304, plinth |

Four files are not on the black plinth: `studio-concept` (the client's own concept image from Peppermint Studio, dark stone), `lid-tops` and `card-set` (the client's flat print artwork laid out on a light warm-grey board), and `box-anatomy` (a flat diagram on warm off-white). Measure their wells; they will differ from the house black.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. Pre-production: the order is paid
// and in proofing. Every photograph is a production simulation made before
// any die or proof exists, and the captions and prose say so.
// studio-concept is the client's own concept image from Peppermint Studio;
// lid-tops and card-set are the client's own flat print artwork.
// Confirm EOSYS (Holly Hixson) is happy to be shown, including the lid and
// card artwork, before this goes live. No recipient names appear anywhere.
// Card stock (16pt smooth matte) is not locked in the order, so no card
// paper id is tagged. White ink and the soft-touch wrap have no registry
// rows, so they stay in specItems and prose only.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `eosys-seven-questions-rigid-box-paperboard-tray`
- `title`: `EOSYS: eight one-off rigid boxes built around seven cards, with a paperboard tray instead of foam`
- `displayTitle`: `Eight boxes, one of each`
- `constraintLine`: `Eight boxes, every one different, built around seven cards and not much else.`
- `clientName`: `EOSYS`
- `clientUrl`: `https://eosysgroup.com/`
- `productFamily`: `boxes`
- `publishedAt`: `null` (draft; reachable at `/case-studies/eosys-seven-questions-rigid-box-paperboard-tray?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:abm-variable-print-rigid-box`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.eosys.hero.*`)
- `heroFit`: `"contain"` (landscape hero with the boxes near the edges)
- `heroAlt`: `Two slim black EOSYS Seven Questions rigid boxes on a black plinth: one closed with a house photograph on the lid, one open with SEVEN QUESTIONS in white inside the lid and seven cards in a black paperboard tray. Production simulation, before press.`
- `seoTitle`: `EOSYS Variable-Print Rigid Boxes: Paperboard Tray, No Foam | Print Peppermint`
- `seoDescription`: `How we specced eight one-off rigid magnetic boxes for EOSYS: variable digital print, a paperboard tray cut to seven cards instead of foam, and no foil.`
- `keywords`: `["custom rigid box", "variable print packaging", "ABM direct mail box", "magnetic closure box", "paperboard insert instead of foam", "card box tray insert", "soft-touch rigid box", "small quantity custom boxes", "poker size card box", "executive gift box"]`

### summary
`EOSYS, a Nashville industrial systems integrator, wanted to send eight executives a slim box holding seven question cards, with every box and every card set different. Holly Hixson, their VP of Marketing, arrived with a concept image and one firm rule: no foam. We turned the picture into a spec that can be built: a book-style rigid box with a hidden magnet, an engineered paperboard tray with a finger cutout, variable digital print inside and out, and no foil.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Account-based marketing sends very few things to very specific people. EOSYS picked eight executives and wrote each of them seven questions about their own operation, questions like "Where is our data not changing what actually happens on the floor?"`
   - `The box had to feel like a briefing, not a gift. Holly's brief asked for something that looks like it holds something worth reading, not something worth displaying. So the cards are the point, and the box is built around them.`

2. `prose` heading `The client`:
   - `EOSYS builds the automation, controls and data systems behind manufacturing plants. It is employee-owned, has been in business since 1991, and works from Nashville with offices in Atlanta, Cincinnati, Huntsville and Minneapolis.`
   - `Holly Hixson runs marketing there. She came to us with a pilot of eight boxes, a plan to scale to somewhere between 50 and 250 if the pilot works, and a concept she had built and refined in Peppermint Studio. The print production contact at her agency kept steering her toward foam. She did not want foam.`

3. `image` — `studio-concept`, alt `Holly Hixson's concept image from Peppermint Studio: a black book-style box open on dark stone, SEVEN QUESTIONS in metallic foil inside the lid and a stack of black cards in a tray`, caption `The concept Holly picked. She loved all of it except the foil.`

4. `decision` n 1
5. `prose` heading `What the picture got right, and wrong`:
   - `We went through the concept on a call before firming up the quote. Most of it was sound: a book-style box, a magnetic flap, a black tray with a recess for the cards. We have built all of that before, and nothing in the image was impossible.`
   - `One thing was invented. The box was drawn far too tall, because the stack inside looked like a full deck of cards, not seven. Seven cards stack to under 3 mm. Everything above that is air you pay for.`
6. `decision` n 2
7. `swap` index 0
8. `decision` n 3
9. `image` — `finger-cutout`, alt `Close view of a black paperboard tray inside a rigid box: a half-moon finger cutout in the tray wall shows the edges of a thin stack of black cards. Production simulation.`, caption `The half-moon does the ribbon's job. Production simulation.`
10. `decision` n 4
11. `image` — `thickness`, alt `A closed black soft-touch rigid box, about 0.6 inch tall, beside a stack of seven thin black cards, seen edge-on at plinth level. Production simulation.`, caption `Seven cards, under 3 mm. The box, about 0.6 in. Production simulation.`
12. `image` — `box-anatomy`, alt `Flat diagram of the box: a top view of the tray recess with the card stack and a half-moon finger notch, and a cross-section showing the wrapped board walls, the paperboard tray, seven cards and the magnets in the front flap. Production simulation diagram.`, caption `Wrapped board, a tray cut to the cards, magnets in the flap. Production simulation.`
13. `decision` n 5
14. `decision` n 6
15. `image` — `lid-tops`, alt `EOSYS's eight lid-top designs laid flat: two black lids with a white frame and six photographic lids (a cathedral vault, chocolates, a lounge interior, a city waterfront, a stone house, a grid of chocolate squares), each reading SEVEN QUESTIONS`, caption `The eight lids, as EOSYS's designer supplied them. Two black, six photographic.`
16. `image` — `card-set`, alt `One EOSYS card set laid flat: seven cards printed with the same house photograph and a different question on each, and the shared black card back with the EOSYS logo`, caption `One of the eight card sets: seven questions, one photograph, a shared back.`
17. `prose` heading `Why every box can be different`:
   - `Offset plates and foil dies are made once per design. That setup is cheap when it is spread over thousands of pieces and ruinous when it is spread over one. Eight boxes with seven lid designs and eight card sets would be almost all setup.`
   - `Digital printing has no plates. The press prints whatever file comes next, so the eighth design costs the same to set up as the first. All eight boxes and all 56 cards are quoted in four-colour process digital, run together on the same press.`
18. `image` — `two-lids`, alt `Two closed EOSYS Seven Questions boxes side by side on a black plinth: one lid printed with a house photograph, the other black with a thin white frame and white lettering. Production simulation.`, caption `Same box, seven lid designs across eight recipients. Production simulation.`
19. `decision` n 7
20. `swap` index 1
21. `prose` heading `How white gets onto a black box`:
   - `We asked what would replace the foil. Holly said white, and assumed white would be expensive. The honest answer was that it depends on what the box starts as.`
   - `If the wrap starts white, the black is printed and the white lettering is simply bare paper left unprinted. If the wrap starts black, the white has to be added on top: an opaque white ink, a silkscreen, or a non-metallic white foil. Photographs on a black wrap need a white layer under them too, or they print dark and muddy.`
   - `EOSYS's designer asked for the black of the lids to be the black of the box, not ink printed over it. That choice decides the method, and it gets settled in the proof.`
22. `decision` n 8
23. `image` — `tray-open`, alt `An open black EOSYS box: SEVEN QUESTIONS and For pressure testing real outcomes in white inside the lid, and seven cards in a black paperboard tray, the top card showing a house photograph and a question. Production simulation.`, caption `Open the lid and the cards are all there is to see. Production simulation.`
24. `decision` n 9
25. `prose` heading `The numbers`:
   - `Eight boxes, seven cards each: 56 cards. Seven lid designs across the eight boxes, one shared inside-lid design, one shared base, and eight different card sets.`
   - `The box is 4 × 3 in, a quarter inch bigger than the card on every side, and the first die line sets the base wall at about 0.6 in. The box drives the cost of a job like this, not the cards.`
   - `The quote priced 8 boxes, with 30, 100 and 500 alongside, so EOSYS can see what a second run costs before the pilot results are in. If it scales, the plan is to repeat the one or two card sets that work best rather than personalise every box.`
26. `prose` heading `Why simulate before proofing`:
   - `Holly's designer told us Holly was having a hard time picturing how the pieces go together: lid, tray, cards, magnet. A flat die line doesn't help with that, and neither does a concept image that has the height wrong.`
   - `So for this page we put the box as specced on our plinth, under one light: the real lid artwork, the real card art, the tray and the cutout. Every photograph on this page is a production simulation; real photographs replace them when the boxes ship.`
27. `prose` heading `Where it stands`:
   - `The order is paid and the files are in: eight lid tops, the shared inside lid and base, and eight sets of seven cards. Pre-press is drawing the vector die line, placing the designer's panels on it, and building the digital proof for Holly and her designer to approve.`
   - `Two details are being settled in that proof: how the black of the wrap is made, and the tray, which EOSYS wants continuous black. After approval, the quote allows four to five weeks, including a structural prototype. The finished boxes ship to Nashville, where EOSYS packs and sends them itself.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They are written that way below.

1. label `Treat the picture as the brief`
   - wanted: `The box in the concept image, made for real.`
   - constraint: `A concept image can draw anything. Holly's own worry was whether the paperboard tray it showed would actually work, and nobody had measured anything yet.`
   - chose: `Go through the image on a call, confirm each part with the press, and work the real dimensions out from the cards.`
   - faqQuestion: `Can a printer build a box from a concept image?`
2. label `Paperboard, not foam`
   - wanted: `Cards presented in something that looks designed, not packed.`
   - constraint: `Foam is the default insert because it forgives loose sizing. It also looks like packing material, and it was the thing Holly liked least.`
   - chose: `An engineered paperboard tray cut to the card size, so the cards sit in a recess made for them.`
   - faqQuestion: `What can I use instead of foam in a presentation box?`
3. label `A finger cutout, not a ribbon`
   - wanted: `An easy way to lift seven cards out of a tight recess.`
   - constraint: `A ribbon pull is an extra part, glued under the stack and threaded by hand on every box, and it was one more thing the concept could drop.`
   - chose: `A half-moon finger cutout in the tray wall, so a fingertip slides under the stack and lifts it. No ribbon.`
   - faqQuestion: `How do you get cards out of a tight box insert without a ribbon?`
4. label `Size the box from the cards`
   - wanted: `A box no bigger than what it holds.`
   - constraint: `The concept drew a stack as tall as a full deck. Seven playing-card-size cards stack to under 3 mm.`
   - chose: `A 4 × 3 in footprint, a quarter inch around the cards, and a box between half and three-quarters of an inch tall.`
   - faqQuestion: `How deep does a box for a few cards need to be?`
5. label `16pt matte, not bank-card stiff`
   - wanted: `Cards with presence that people might pin to a bulletin board.`
   - constraint: `Playing-card stock is thin and slippery. A 32pt double-thick card feels as rigid as a bank card, which felt too permanent to Holly.`
   - chose: `16pt smooth matte card: a little heavier than a playing card, rounded corners, no shine.`
   - faqQuestion: `How thick should custom playing-card-size cards be?`
6. label `Every box different, so print digital`
   - wanted: `Eight recipients, seven lid designs, eight card sets.`
   - constraint: `Plates and foil dies are made once per design. Across eight one-off boxes, that setup would be most of the job.`
   - chose: `Four-colour digital for every lid, inside panel and card, all run together on one press. Changing designs needs no new setup.`
   - faqQuestion: `Can you print a different design on every box?`
7. label `No foil, and the board decides the white`
   - wanted: `The concept, without the gold.`
   - constraint: `On a white wrap the white is bare paper. On a black wrap it has to be added, and photographs need a white layer under them.`
   - chose: `No foil. White comes from bare paper, opaque white ink or a silkscreen, fixed in the proof once the wrap colour is set.`
   - faqQuestion: `How do you print white on a black box?`
8. label `Redraw the die line in vector`
   - wanted: `A template the designer could build eight lids on.`
   - constraint: `The first template we sent was generated semi-automatically from the concept image. It was a flat picture of a die line, not vector, and the designer could not edit it.`
   - chose: `We owned it. Pre-press draws a vector die line, places the designer's panels on it and proofs it back to both of them.`
   - faqQuestion: `What files does a printer need to print a custom box?`
9. label `Two spares on the same run`
   - wanted: `Eight perfect boxes arriving in Nashville for hand fulfilment.`
   - constraint: `With one box per recipient, a scuffed lid in packing means someone gets nothing.`
   - chose: `Run one or two extra boxes while the press is set up, so a knock in fulfilment doesn't cost a recipient.`
   - faqQuestion: `Should I order spare boxes on a small custom run?`

### swaps
0. `givenImage`: `foam-insert`, `printedImage`: `paperboard-tray`, `givenLabel`: `Foam — the default insert`, `printedLabel`: `Paperboard tray — cut to seven cards`, `why`: `Foam holds anything, which is why it is the default offer. A paperboard tray holds one thing: a stack of seven 2.5 × 3.5 in cards in a recess cut to size, with a half-moon for a finger. It reads as part of the box, not as packing.`
1. `givenImage`: `foil-lettering`, `printedImage`: `white-lettering`, `givenLabel`: `Metallic foil, as the concept drew it`, `printedLabel`: `White, no foil`, `why`: `Holly liked everything in the concept except the foil. White on soft-touch black reads as a briefing rather than a gift, and it needs no foil die for any of the eight lids.`

### specItems
```
"Book-style rigid box, hidden magnetic flap",
"4 × 3 in footprint, base wall about 0.6 in",
"Printed wrap with soft-touch matte lamination",
"Engineered paperboard tray, cut to the card stack (black finish set in proof)",
"Half-moon finger cutout; no ribbon, no pull tab, no foam",
"7 cards per box, 2.5 × 3.5 in, rounded corners",
"16pt smooth matte card stock",
"4-colour digital, variable per box, inside and out",
"No foil: white from bare paper, white ink or silkscreen",
"8 boxes, 7 lid designs, 8 card sets, 56 cards",
"1–2 spare boxes for fulfilment damage",
"Priced at 8, 30, 100 and 500"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["uncoated_rigid_box_board"]`
- `foilIds`: `[]`
- `inkIds`: `[]`
- `techniqueIds`: `["die-cut", "rounded-corner", "silkscreen", "screen-print"]`
- `studioRecipe`: `{ product: "boxes", paperId: "uncoated_rigid_box_board", techniqueIds: ["die-cut"] }`

### faq
1. q `What can I use instead of foam in a rigid box?` a `An engineered paperboard or chipboard tray. It is die-cut and folded to the exact size of what it holds, can be wrapped or printed to match the box, and looks like part of the design rather than packing. It needs accurate dimensions up front, because unlike foam it does not squeeze to fit.`
2. q `Can you print a different design on every box in a small run?` a `Yes, with digital printing. There are no plates or dies per design, so each box can carry its own artwork at no extra setup cost. For eight boxes with eight card sets, digital is the only sensible way to do it.`
3. q `How deep does a box for a few cards need to be?` a `Less than most people draw. Seven 16pt cards stack to under 3 mm. A rigid box for them can be half to three-quarters of an inch tall; the magnet, the walls and how premium you want it to feel set the height more than the cards do.`
4. q `How do you print white on a black box?` a `If the wrap paper is white, the white areas are simply left unprinted and the black is printed around them. If the wrap is black, the white is added on top with opaque white ink, a silkscreen or white pigment foil, and any photograph needs a white layer underneath or it prints dark.`
5. q `What files do you need to print a custom box?` a `A PDF in CMYK with fonts outlined, text and graphics in vector where possible, photographs at 300 dpi, and artwork extended past each panel edge for bleed. A simple guide showing which art goes on which panel is enough; we place it on a vector die line and send a digital proof before anything prints.`
6. q `Is it worth ordering only eight custom boxes?` a `As a pilot, yes. It tests the structure and the response before committing to a run. The cost per box falls steeply at 30, 100 and 500, and the box, not the cards inside, is what drives the price.`
7. q `How thick should custom playing-card-size cards be?` a `16pt is a good start: slightly heavier than a real playing card, with a solid feel in the hand. 32pt double-thick is about as rigid as a bank card, which can feel too heavy for cards meant to be handled or pinned up.`

`isConcept`: leave unset. This is a real client and a paid order.

## 3. After the edit
- Run the validator / vitest (`src/__tests__/case-studies.test.ts`) / build and the asset-host check, and confirm zero errors for this slug (no third-party hosts).
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/eosys-seven-questions-rigid-box-paperboard-tray?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the thirteen rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
