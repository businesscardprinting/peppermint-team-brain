# Add case study: Legacy of the Gun — three runs to a black foil card

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it after the most recently added code-registry study and before the `// ── Remaining stubs` block. It must SSR and be picked up by the sitemap and llms.txt generators once it is published.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Soundtoys and Kismet: download each source, store `portfolio/case-studies/legacy-of-the-gun-reprint-black-board-silver-foil/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `legacyOfTheGun` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source |
|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204019_8e2bd240-41d4-4481-9cf2-1ae4d260603e.png |
| `run-one-back` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204020_c2fec7e5-892e-4c6a-b790-145ceb949499.png |
| `run-one-edges` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/5495763d-2124-4e13-af94-3356a049eb7b.png |
| `edges` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204019_30e00491-973f-4a4a-a6b1-5bff669e842c.png |
| `final-front` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204020_d1869f0f-3099-4cc1-ae17-6cf803fbb46d.png |
| `type-compare` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204510_33bfeac3-57d3-4c72-9127-91c2e5f021c9.png |
| `three-foil-proposal` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e190f816-4ad7-40f2-bffa-d4190dc0a73f.png |
| `logo-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204020_ed873108-601f-496f-a887-a07d38701c4e.png |
| `run-two-trim` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/cb745f17-f45a-4cda-90d4-3481e94ec18a.png |
| `trim-diagram` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/dd4d0fd1-66b3-4902-8179-d3de85c5126b.png |
| `studio-seed` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204019_9d2a286f-4601-4c1f-95d5-59a34688d224.png |

Not on the black plinth, so their wells will differ:
- `run-one-edges` and `run-two-trim` are the client's own photographs on a warm wooden desk (orange-brown well).
- `three-foil-proposal` is our proposal mockup on a grey stone surface (grey well).
- `trim-diagram` is a flat diagram on warm off-white (#F4F0E8).
Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin says go. This is a reprint story:
// run one and run two failed, run three (1,000 cards) is in production.
// Confirm Eric Olson is happy to be shown before this goes live; two of
// the images are his own photographs (phone and email retouched out of
// run-two-trim). All other photographs are production simulations and the
// captions and prose say so; three-foil-proposal is our own proposal
// mockup that he declined. Replace "Where it stands" and add real photos
// when run three is in his hands.
// Tags: uncoated_black_32pt is the nearest house black uncoated row; the
// card is four plies of 350gsm black board (about 64pt), which has no row.
// soft_touch_32pt stands in for run one's 48pt soft-touch. Champagne foil
// (proposal only) has no foil row and stays in specItems and prose.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `legacy-of-the-gun-reprint-black-board-silver-foil`
- `title`: `Legacy of the Gun: how a collector's card went from a disappointing first run to black board and matte silver foil`
- `displayTitle`: `Black all the way through`
- `constraintLine`: `A collector's card that had to look expensive, and a first run that didn't.`
- `clientName`: `Legacy of the Gun`
- `clientUrl`: `https://legacyofthegun.com`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/<slug>?preview=1`)
- `cluster`: `story:reprint-photo-to-foil-black-board`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero`
- `heroFit`: `"contain"` (landscape, cards sit near the left edge)
- `heroAlt`: `A stack of thick black uncoated business cards with one card leaning against it, ERIC OLSON and Collector of Fine Historical Arms in matte silver foil, on a black plinth. Production simulation, before press.`
- `seoTitle`: `Legacy of the Gun: Reprinting Black Cards in Matte Silver Foil | Print Peppermint`
- `seoDescription`: `How we reprinted a collector's card: four-ply black board, not 48pt soft-touch; matte silver foil, not printed white type; and a crooked trim put right.`
- `keywords`: `["business card reprint", "black business cards", "white edges on black business cards", "matte silver foil business cards", "foil vs printed white text", "soft-touch laminate fingerprints", "thick black business cards", "64pt business cards", "crooked business cards trim", "collector business card"]`

### summary
`Eric Olson collects and documents historical firearms. He wanted a thick, all-black card as quiet as the pieces he shows. Our first run came back thinner than the sample he chose, with soft type, white edges and a soft-touch finish that marked. We diagnosed it with him, moved him to four-ply black board and matte silver foil, and the photograph came off. The second run was right except for a crooked trim, so we are running it a third time at double the quantity.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Eric Olson collects fine historical firearms. He wanted a card with the same weight and restraint as the pieces he shows: black, very thick, understated and memorable.`
   - `It took three runs. The first missed on thickness, sharpness, edges and finish. The second fixed all of that and was trimmed crooked. This is what went wrong each time, what we changed in the design and on press, and what we did to put it right.`

2. `prose` heading `The client`:
   - `Eric Olson is a collector, historian and exhibitor of historical firearms, and serves on the board of the Colt Collectors Association. Through Legacy of the Gun he documents significant firearms in film, photography and public exhibits.`
   - `He had ordered cards from a mass-market printer many times and wanted something more substantial. He ordered our sample pack, found one very thick, all-black card in it, and ordered his own to match. His brief: minimal and clean, understated, but dramatic and memorable.`

3. `image` — `run-one-back`, alt `A short stack of business cards with a full-colour photograph of an engraved single-action revolver with pearl grips on a black back, soft-touch surface, a white core line showing at every cut edge, on a black plinth. Production simulation of the first run, contact details left off.`, caption `Run one: the revolver in full colour, white board, soft-touch. Production simulation.`

4. `decision` n 1

5. `prose` heading `What came back`:
   - `The first run was 500 cards on 48pt white board, printed in full colour on both sides and wrapped in soft-touch laminate. The front carried his name and title. The back carried a photograph of an engraved single-action revolver with pearl grips, his logo and his contact details.`
   - `Eric sent close-up photos and a short list. The cards were noticeably thinner than the sample. The lettering looked blurred next to the sample card. The edges were white where the sample's were black. On the call he added one more: the velvety surface scuffed and smudged on his desk.`
   - `On the call Austin's first job was not to argue about whether those things were there, but to find out how the press had made each one. Most fixes turn out to be a change to the file, a change to the production method, or a bit of both.`

6. `image` — `run-one-edges`, alt `Eric Olson's own close-up photograph of two black cards edge to edge on a wooden desk: the sample card on the left, thick and black through its layered edge; his first-run card on the right, thinner, with a pale core at the edge.`, caption `Eric's photo: the sample he chose, left, black through; his first run, right.`

7. `decision` n 2
8. `decision` n 3

9. `image` — `edges`, alt `Two small stacks of black business cards seen edge-on at plinth level: on the left, 48pt soft-touch cards with a thin white core line in every edge; on the right, thicker four-ply black uncoated cards, black all the way through. Production simulation.`, caption `White core under black ink, left. Black board through, right. Production simulation.`

10. `swap` index 0

11. `prose` heading `Why the type went soft`:
   - `From Eric's photos, run one looked digitally printed. On a black card, white type isn't printed at all: it is the white board left bare where the four inks stop. Every letter edge is only as sharp as those inks line up, and fine serifs close up first.`
   - `Foil works the other way round. A heated die presses a film of metal onto the sheet, so the edge of the letter is the edge of the die. Austin told Eric foil still has a little imprecision, but it gives a very clear contrast between the silver and the black.`
   - `We offered two foils: a non-metallic opaque white, closest to the printed look, or a very light matte silver. He took the silver, and asked for it on both sides so front and back match.`

12. `swap` index 1
13. `decision` n 4
14. `decision` n 5

15. `prose` heading `The pistol`:
   - `The revolver photograph was the hardest thing to give up. It told people in one look what Eric collects, and it was the reason the card had to be white board in the first place: colour ink needs a white base to show.`
   - `Austin's view as a designer was that the photograph created more distraction and noise than something reduced would, and that the reduced version would read as more premium. So we drew the pistol as an engraving, champagne grips, matte silver steel and black foil line work, and sent it to Eric the same day.`
   - `He called it creative, and too modern for him. He took the gun off the back himself, set his name and details larger, and added his website. The revolver survives in his LOTG monogram, small and in foil.`

16. `swap` index 2
17. `decision` n 6

18. `prose` heading `Run two`:
   - `The reprint went out at the end of August on four-ply black board with matte silver foil front and back. Eric said the foil fixed the soft type, and he liked the cards. Every one of them was crooked.`
   - `He checked two or three boxes with a ruler. The logo side sat visibly askew. The name side was off too, though only a ruler showed it.`
   - `Because every card was off by the same angle, Austin ruled out the foil. Foil can drift a little in any direction from one hit to the next, and that shows as cards that differ from each other. An identical error on every card points at the last step: the guillotine that cuts the press sheet into cards. You make the die, set the paper, stamp the foil, line it all up on the big sheet, and one imprecise cut at the end spoils the batch.`

19. `image` — `run-two-trim`, alt `Eric Olson's own photograph of six second-run cards laid in a grid on a wooden desk, black board with the LOTG monogram, Legacy of the Gun and legacyofthegun.com in matte silver foil, each printed area sitting at the same slight tilt to the card edges. Contact details retouched out.`, caption `Eric's photo of run two: right board, right foil, the same tilt on every card.`

20. `image` — `trim-diagram`, alt `Flat diagram in two panels. Left: six square-cut cards whose foil bars sit in slightly different positions, random drift. Right: six cards all cut at the same small angle along one dashed guillotine line, so every foil bar tilts identically against its card.`, caption `Foil drift differs card to card, left. A bad trim is identical on every card, right.`

21. `decision` n 7

22. `prose` heading `Making it right`:
   - `By then Eric was in his third month without usable cards and close to cancelling. We offered a faster standard card in the meantime. He didn't want to compromise on the board, so the third run went into production the same day at double the quantity, 1,000 cards, with the trim flagged to production, priority in the queue and express shipping.`
   - `He keeps the crooked set. The heavier board and the foil went into the reprints at no extra cost. And if the third run isn't right, he gets his money back.`

23. `decision` n 8

24. `prose` heading `The sample pack`:
   - `Eric's other note was about the sample pack. The card he fell for was an overrun from another client's job with no spec attached, while our own samples listed theirs. That gap is where the thickness mix-up started.`
   - `We were already rebuilding the pack when he called: fewer loose client overruns, a curated set of our own designs, and each piece marked with its paper, thickness, finish and foil.`

25. `image` — `studio-seed`, alt `Two blank four-ply black uncoated cards on a black plinth, one resting across the other, with a single thin rule of matte silver foil on the top card. Production simulation.`, caption `The material on its own: black fibre, black edge, one soft silver. Production simulation.`

26. `prose` heading `About the photographs`:
   - `Two photographs on this page are Eric's own: the edge comparison of his first run against the sample, and the crooked second run, with his phone number and email retouched out. Everything else is a production simulation of the specs described here, made from his artwork, including the engraving we proposed and he turned down. Real photographs of the third run replace them when it arrives.`

27. `prose` heading `Where it stands`:
   - `The third run, 1,000 cards on four-ply black board with matte silver foil front and back, is in production with express shipping. We will add photographs when it is in Eric's hands.`
   - `What carries over to any card like this: a photograph needs white board, and white board shows at the edge. If a card has to be black all the way through, design it for black paper and foil from the start.`

### decisions
Every `label` and `chose` below is free of the words the ledger filter drops, and every `chose` is under 140 characters.

1. label `Find the cause before reprinting`
   - wanted: `Cards that matched the thick, all-black sample he had picked from our sample pack.`
   - constraint: `Run one came back thinner than that sample, with soft type, white edges and a soft-touch finish that scuffed on his desk. The same file on the same spec would repeat all four.`
   - chose: `Take each complaint to the pressman first, then change the design, the production method or both before anything reprints.`
   - faqQuestion: `What should happen when business cards come back wrong?`
2. label `Match the card in his hand`
   - wanted: `The thickness of the sample card he liked.`
   - constraint: `We printed the 48pt he ordered. The sample was heavier, four plies of board, and nothing in the pack said so.`
   - chose: `Build the reprint to the sample: four plies of black board, about 64pt, instead of 48pt.`
   - faqQuestion: `Why is my 48pt card thinner than the sample I chose?`
3. label `Black paper, not black ink`
   - wanted: `A card that is black everywhere, edges included.`
   - constraint: `Colour ink doesn't show on black paper, so the photograph forced white board printed black, and every cut edge showed white. Black uncoated board, built up in plies, fixes that only once the photograph goes.`
   - chose: `Dyed-through black uncoated board. The edges are black because the paper is, with no edge paint to add.`
   - faqQuestion: `Why do black business cards have white edges?`
4. label `Foil the type, don't print it`
   - wanted: `Letters as crisp as the cheaper cards he'd had before.`
   - constraint: `White type on printed black is bare board showing through four inks, so any drift softens the edge. On black stock the options were CHENHUI Pigment Opaque White or CHENHUI Matte Silver foil.`
   - chose: `Every word in a very light matte silver foil, front and back. Foil cuts a hard, clean edge into black fibre.`
   - faqQuestion: `Is foil stamping sharper than white printing on black cards?`
5. label `Drop the soft-touch`
   - wanted: `A velvety, premium finish.`
   - constraint: `Soft-touch laminated 32pt and 48pt board show fingerprints and build static, so dust sticks. On his desk the cards scuffed and smudged easily.`
   - chose: `No laminate at all. Uncoated black fibre hides handling marks and gives the foil a texture to sit against.`
   - faqQuestion: `Does soft-touch laminate show fingerprints?`
6. label `Let the monogram carry the revolver`
   - wanted: `Keep the engraved, pearl-gripped revolver that tells people what he collects.`
   - constraint: `A photograph needs colour ink and white board. Redrawn as a three-foil engraving, it read too modern for him.`
   - chose: `The gun came off the back. The revolver in his LOTG monogram carries the subject; the type got bigger and his website went on.`
   - faqQuestion: `Can you foil stamp a photograph?`
7. label `Trim is the last place a card can fail`
   - wanted: `Straight cards.`
   - constraint: `Run two was right in board, foil and edges, but every card was cut at the same slight angle. Foil drift varies card to card; this didn't, so it was the final guillotine cut.`
   - chose: `Reprint the full run with the trim checked, at 1,000 cards instead of 500, shipped express. He keeps the crooked set.`
   - faqQuestion: `Why are my business cards cut crooked?`
8. label `Put the spec on every sample`
   - wanted: `To know exactly which card in the sample pack he was pointing at.`
   - constraint: `The pack mixed our own samples, which list their specs, with unlabelled overruns from client jobs.`
   - chose: `Rebuild the sample pack as a curated set in which every piece states its paper, thickness, finish and foil.`
   - faqQuestion: `How do I know the exact spec of a sample card?`

### swaps
0. `givenImage`: `run-one-back`, `printedImage`: `final-front`, `givenLabel`: `Run one — photograph on white board, soft-touch`, `printedLabel`: `Reprint — black board, matte silver foil`, `why`: `The first card needed colour ink for the photograph, so it sat on white board under a velvety laminate: white at every edge, soft type and a surface that marked. The reprint puts foil on black fibre, black through to the edge. Both are production simulations.`
1. `compositeImage`: `type-compare`, `givenLabel`: `Printed white, reversed out of black`, `printedLabel`: `Matte silver foil on black fibre`, `why`: `Up close, printed white type is bare board showing through four inks, and its edge is only as clean as their registration. Foil is a layer of metal set down by a die, so the edge is the die's edge. Production simulation.`
2. `givenImage`: `three-foil-proposal`, `printedImage`: `logo-macro`, `givenLabel`: `Our proposal — the revolver as a three-foil engraving`, `printedLabel`: `His call — the monogram carries it`, `why`: `We redrew the pistol as line engraving in champagne, matte silver and black foil. Eric found it too modern for the look he wanted and took the gun off entirely. The small revolver in his LOTG monogram still says what he collects. Production simulations.`

### specItems
```
"3.5 × 2 in business card",
"Run one: 48pt white board, full colour both sides, soft-touch laminate",
"Reprint: black uncoated board, four plies, about 64pt",
"Matte silver hot foil, front and back",
"Front: name and title only",
"Back: LOTG monogram, contact details and website",
"No laminate, no edge paint: black edges from the board itself",
"Proposed and set aside: revolver engraving in champagne, matte silver and black foil",
"Also considered: opaque white pigment foil, hand-painted black edges",
"500 cards per run; the third run doubled to 1,000",
"Third run: trim checked, express shipping"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["uncoated_black_32pt", "soft_touch_32pt"]`
- `foilIds`: `["chenhui-chenhui-matte-matte-silver", "chenhui-chenhui-pigment-opaque-white"]`
- `inkIds`: `[]`
- `techniqueIds`: `["foil", "foil-silver", "foil-white", "edge-paint"]`
- `studioRecipe`: `{ product: "business-cards", paperId: "uncoated_black_32pt", foilIds: ["chenhui-chenhui-matte-matte-silver"], techniqueIds: ["foil", "foil-silver"] }`

### faq
1. q `Why do black business cards have white edges?` a `Because most are white board printed black. Full-colour ink is translucent and needs a white base, so any design with a photograph goes on white stock, and the white core shows at every cut edge. The fixes are hand-painted edges, or dyed-through black paper with foil instead of colour ink.`
2. q `Can you print a full-colour photo on black paper?` a `Not with ordinary colour inks. They are translucent and disappear into the black, so a photograph needs white board underneath. On black paper, foil is how you add light: it is opaque and sits on top of the fibre.`
3. q `Is foil sharper than printed white text on a black card?` a `Usually, yes. White text on a printed black card is bare board where the inks stop, so its edge depends on how well those inks line up. Foil is set down by a heated die, so the letter edge is the die's edge. Its position has a little tolerance, but the line itself is clean.`
4. q `Does soft-touch laminate show fingerprints?` a `It can. Soft-touch feels velvety, but on dark cards it shows fingerprints and scuffs, and it builds static, so dust clings to it. If a black card will be handled and left on desks, uncoated black paper wears better.`
5. q `How thick is a 48pt business card?` a `About 1.2 mm, since a point is a thousandth of an inch. Very thick cards are built by laminating plies of board, so a 64pt card, about 1.6 mm, can be four plies. When you order from a sample, ask what that sample is, not just what number it is closest to.`
6. q `Why are my business cards cut crooked?` a `Cards are printed several to a large sheet and cut down on a guillotine at the end. If that cut is off, every card comes out skewed by the same angle. Foil or print drift looks different: small, random shifts from one card to the next.`

`isConcept`: leave unset. This is a real client and a real order.

## 3. After the edit
- Run the validator and `src/__tests__/case-studies.test.ts` plus the build, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/legacy-of-the-gun-reprint-black-board-silver-foil?preview=1`, and that it is NOT yet in `public/sitemap-case-studies.xml`, `public/llms.txt` or `/case-studies`. (When Austin sets a date, re-check that it appears in both.)
- Reply with the eleven rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
