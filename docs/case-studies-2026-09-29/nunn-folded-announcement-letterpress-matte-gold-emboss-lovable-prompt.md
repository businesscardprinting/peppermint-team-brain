# Add case study: Kellianne Nunn — a folded cotton keepsake in letterpress, matte gold foil and a blind emboss

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study and before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Kismet: download each source, store `portfolio/case-studies/nunn-folded-announcement-letterpress-matte-gold-emboss/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `nunn` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source | expected size |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204600_5167b466-9612-4de5-acef-01840bcbcc6e.png | 2752×1536 |
| `concept-outside` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/2deb4cf5-b4a1-4ef6-abbd-3d2bf2108c82.png | 2000×1415 |
| `fold-diagram` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/1ef27428-a3ed-4f1a-9c4b-beb664939d7d.png | 2752×1536 |
| `emboss-diagram` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/36ad420a-01d6-4fb6-a9f4-7a06932dec8d.png | 2752×1536 |
| `emboss-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204034_7403e7e6-e6cb-450c-8313-09c1729d2dbf.png | 1856×2304 |
| `emboss-reverse` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/2c071aab-6f9d-47be-bda8-36aaa1eea309.png | 1856×2304 |
| `foil-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204034_17b5c08f-b028-461e-8a2d-3b1ce634d754.png | 1856×2304 |
| `ink-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204851_11499a1c-3ad8-4093-b079-d84399365c92.png | 1856×2304 |
| `letterpress-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204851_76f9206b-19b2-482a-9f15-c5abeaf21b34.png | 1856×2304 |
| `fold-edge` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204559_049b3988-488f-4b35-87f3-f8610d5a184e.png | 2752×1536 |

Not on the black plinth, so their wells will measure light: `concept-outside` is the client's own flat artwork for the outside of the card (white page with a thin black frame and a dashed fold line), and `fold-diagram` and `emboss-diagram` are flat diagrams on a warm off-white (#F4F0E8) page. Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. The job printed and shipped
// (PP-2026-0534, 150 cards, shipped 2026-09-15), but we have no photographs
// of the finished cards: every photograph here is a production simulation
// made from the approved artwork, and the captions and prose say so.
// concept-outside is the client's own flat artwork. fold-diagram and
// emboss-diagram are our diagrams; emboss-diagram is drawn from the
// client's vector monogram.
// Confirm Kellianne Nunn is happy to be shown before this goes live, and
// that she is happy for her card's headline and the JNK monogram to appear.
// No client URL: this is a personal announcement, not a business.
// Pantone ink for the black is not recorded, so the house process-black row
// is tagged as the black (same as Kismet). PANTONE 871 was the compared
// option, not the one printed, so it stays in prose and specItems only.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `nunn-folded-announcement-letterpress-matte-gold-emboss`
- `title`: `Kellianne Nunn: a folded cotton keepsake in letterpress, matte gold foil and a blind emboss`
- `displayTitle`: `Something to hold on to`
- `constraintLine`: `A folded keepsake in three processes, and an emboss that has to come through somewhere.`
- `clientName`: `Kellianne Nunn`
- no `clientUrl`
- `productFamily`: `wedding-invitations`
- `publishedAt`: `null` (draft; reachable at `/case-studies/nunn-folded-announcement-letterpress-matte-gold-emboss?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:folded-announcement-cotton-blind-emboss`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero`
- `heroAlt`: `A folded 5 × 7 card in warm white 100% cotton standing open on a black plinth, the JNK monogram blind embossed on the inside left panel with no ink, thin matte gold foil rules catching the light on the right panel. Production simulation.`
- `seoTitle`: `Folded Letterpress Card: Matte Gold Foil vs Metallic Ink | Print Peppermint`
- `seoDescription`: `A folded 5×7 announcement on 16pt warm white cotton: black letterpress, matte gold foil chosen over PANTONE 871 ink, a blind emboss and a fold caught before proof.`
- `keywords`: `["folded letterpress card", "letterpress wedding announcement", "blind emboss monogram", "matte gold foil", "gold foil vs metallic ink", "PANTONE 871 letterpress", "100% cotton paper", "scored fold cotton card", "emboss show through", "folded card file setup"]`

### summary
`Kellianne Nunn and her husband married in a private ceremony and wanted to send the people closest to them something to keep. She arrived with finished vector files for a 5 × 7 folded card: letterpress text, gold rules and ornaments, and a blind-embossed monogram. On one call we caught a fold on the wrong side, agreed where the emboss would show through, and chose matte gold foil over metallic gold ink. 150 cards on 16pt warm white cotton shipped in September.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `A card announcing a private wedding does a different job from an invitation. Nobody needs it to find a venue. It exists so the people who weren't there have something in their hands.`
   - `Kellianne put it plainly on our call: some of the people receiving it keep paper, and she wanted materials and methods that would feel worth keeping and stay intact for a long time. Every choice after that was measured against one question: will this still be good in a drawer in twenty years?`

2. `prose` heading `The client`:
   - `Kellianne Nunn sent a finished design and said she was ready to move as fast as we were. The files were vector, with the outside and the inside on separate artboards and a standalone monogram ready for the die.`
   - `Her first message asked three things: can you do letterpress, foil and an emboss on one piece, how soon can it be in hand, and what does it cost with the dies included. When she asked for the quote to be updated, Austin asked for a call first, to make sure he was reading the artwork the way she meant it.`

3. `image` — `concept-outside`, alt `Kellianne Nunn's flat artwork for the outside of the card: a cover panel with an italic headline, a thin gold rule with a small diamond, a short line of copy and a date, beside a blank back panel, with a dashed fold line between them`, caption `Her outside artwork as supplied: cover on the left half, blank back on the right.`

4. `decision` n 1
5. `decision` n 2
6. `image` — `fold-diagram`, alt `Diagram of two flat 10 × 7 sheets with a dashed centre score: on the left the cover layout sits on the left half and the folded card below hinges on its right edge; on the right the cover sits on the right half and the card hinges on its left edge. Production simulation diagram.`, caption `Which half the cover sits on decides the edge it opens from. Production simulation.`
7. `prose` heading `Reading a folded file`:
   - `A folded card is two spreads on one sheet: the outside and the inside. Each spread holds two panels, and every panel has another panel printed on its back. Get the order wrong and everything still prints perfectly. It just folds the wrong way.`
   - `The file was well built. The only thing that threw us was the fold, and we get all kinds of layouts for all kinds of reasons, so the fix was a question, not an assumption. A shared screen, two minutes, and the panels were agreed before anyone made a proof.`
   - `Lay a folded card out with the outside spread and the inside spread as separate pages, name the panels (outside front, outside back, inside left, inside right), and say which side the fold is on. It saves a round of proofs.`
8. `decision` n 3
9. `decision` n 4
10. `image` — `emboss-diagram`, alt `Diagram: a sheet of paper squeezed between an upper counter die and a lower male die comes out with raised humps on one face and matching hollows on the other; beside it, the JNK monogram raised on one panel and the same monogram mirror-reversed on the reverse of the sheet. Diagram drawn from the client's monogram artwork.`, caption `An emboss pushes the paper up on one face and leaves its mirror image on the other.`
11. `swap` index 1
12. `decision` n 5
13. `swap` index 0
14. `prose` heading `Two golds, one price`:
   - `Most online printers use a fully metallised foil with a mirror finish. It shouts. For this card we reached for a matte, satin foil instead, a desaturated, lighter gold with an older, aged feel. That already makes the gold understated, which was the point.`
   - `The alternative, at the same price, was to mix PANTONE 871 metallic gold and letterpress it like the black. Metallic ink is noticeably less metallic than foil. It still shimmers as you turn the card, but cotton is absorbent and fibrous, and it softens and dulls the ink. Some luxury brands love exactly that: a hint of sheen, with the paper showing through.`
   - `Foil behaves like a solid. It is stamped down with heat and pressure, it is completely opaque, and it flattens the cotton fibres where it lands. Ink is translucent, so some of the paper's character comes through the gold. Both last. The question was only how much the gold should move in the light.`
15. `decision` n 6
16. `prose` heading `A black from a tub`:
   - `Letterpress is a slight evolution of Gutenberg's press. A plate is made for each side, here in polymer rather than metal, and the press pushes every letter into the cotton. You see the pillowing, and you feel every line with a fingertip, down to the smallest detail.`
   - `The black is mixed by hand and loaded into the press from a tub. Hold it next to a digital black, or a four-colour black built up from CMYK, and the difference is obvious straight away. The only problem, as Austin told Kellianne, is that you never want the other kind again.`
17. `image` — `letterpress-macro`, alt `Close view of the card's italic headline pressed into warm white cotton in black letterpress, with a thin matte gold foil rule and a small diamond below it. Production simulation.`, caption `Black pressed in, pale gold laid on top, one light across both. Production simulation.`
18. `decision` n 7
19. `decision` n 8
20. `image` — `fold-edge`, alt `A folded warm white cotton card standing like a tent on a black plinth, the scored fold forming a clean rounded ridge with no cracked fibres. Production simulation.`, caption `A score first, so the cotton folds without cracking. Production simulation.`
21. `prose` heading `The numbers`:
   - `The first quote covered 15, 50 and 100 cards. Kellianne asked us to drop the 15 and add 150, 200 and 250, and she ordered 150.`
   - `On a job like this most of the cost is fixed before the first sheet is fed: a magnesium die for the emboss, another for the foil, polymer plates for both sides of the letterpress, and hands on the press for every pass. Once that is made, each extra card costs far less than the first hundred.`
22. `prose` heading `About the images`:
   - `These cards were printed and have shipped, but we don't have photographs of them. So every photograph on this page is a production simulation made from Kellianne's artwork files, under one light, to show what each process does to cotton. The outside artwork is her own file, and the two diagrams are ours.`
23. `prose` heading `Where it stands`:
   - `Kellianne ordered 150 cards on 11 August. The digital proof, which breaks the artwork into its layers (black letterpress, matte gold foil, blind emboss), went out the next day, and she approved it on 14 August.`
   - `The cards shipped on 15 September, a few days after the production window we had estimated. We tell people about three weeks from paid invoice and approved proof; that is an average, not a promise, and this one ran longer.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below; don't reword them into those terms.

1. label `Made to be kept`
   - wanted: `Something the people closest to them would keep, the older generation in particular, not a card that ends up in the recycling.`
   - constraint: `Paper that is kept has to hold its colour for decades, and it has to feel worth keeping the moment it is picked up.`
   - chose: `Archival 100% cotton, with letterpress, foil and a blind emboss: three processes you can feel, on a sheet that won't yellow.`
   - faqQuestion: `What paper should a keepsake wedding announcement be printed on?`
2. label `Find the cover before the proof`
   - wanted: `A finished vector file printed as supplied, quickly.`
   - constraint: `On the outside spread the cover sat on the wrong half, so the finished card would fold on the wrong side. A press prints what it is given.`
   - chose: `We booked a call before proofing, walked every panel on a shared screen and settled the fold before the proof was made.`
   - faqQuestion: `How should a folded card file be laid out?`
3. label `Let the emboss come through`
   - wanted: `A monogram with no ink, pressed up out of the inside panel.`
   - constraint: `An emboss is paper squeezed between a metal die and its counter. Whatever rises on one face sinks on the other.`
   - chose: `Keep the monogram where it was drawn and let its mirror image show on the reverse. Hiding it costs more for little gain.`
   - faqQuestion: `Does a blind emboss show on the back of the paper?`
4. label `Blind, not foil and emboss`
   - wanted: `A monogram that reads as texture beside gold rules.`
   - constraint: `Foil and an emboss can run together at the same price, so the choice was only about the look.`
   - chose: `Blind. The monogram stays the colour of the paper, and the gold is kept for the rules and ornaments.`
   - faqQuestion: `Should a monogram be blind embossed or foil embossed?`
5. label `Matte gold foil over metallic ink`
   - wanted: `Gold on the rules and ornaments that is quiet rather than flashy.`
   - constraint: `PANTONE 871 metallic ink can be letterpressed, but cotton drinks it and dulls the sheen. Mirror foil is loud.`
   - chose: `CHENHUI Matte Gold 171M: opaque, a soft satin sheen and a pale old-world gold that matched her file. Same price as the ink.`
   - faqQuestion: `Is gold foil or metallic gold ink better on cotton paper?`
6. label `One black, mixed by hand, pressed in`
   - wanted: `Type you can feel with a fingertip.`
   - constraint: `Digital and four-colour black sit on top of the sheet. Pressing type in needs a plate for each side and a person at the press.`
   - chose: `Polymer plates on a 1938 Heidelberg Windmill, one spot black mixed by hand, and a person at the press for every pass.`
   - faqQuestion: `How is letterpress printed on cotton paper?`
7. label `16pt cotton, scored before it folds`
   - wanted: `A heavy card that still folds like a card.`
   - constraint: `Cotton is soft and fibrous. A heavy sheet folded without a score can crack along the spine.`
   - chose: `16pt warm white cotton, heavier than the 110 to 120lb cover she asked about, scored down the middle of the 10 × 7 sheet.`
   - faqQuestion: `Does a folded cotton card need to be scored?`
8. label `Warm white, not cream`
   - wanted: `The right white for black type and pale gold.`
   - constraint: `House cotton comes in a clean white, a warm natural white and a light cream, and each changes how the black and the gold read.`
   - chose: `Warm white, the shade most clients choose. Softer than clean white, with none of the yellow of cream.`
   - faqQuestion: `What colour of cotton paper suits gold foil?`

### swaps
0. `givenImage`: `foil-macro`, `printedImage`: `ink-macro`, `givenLabel`: `Matte gold foil — opaque, pressed flat`, `printedLabel`: `PANTONE 871 ink — translucent, in the fibre`, `why`: `The same rule and diamond two ways, both production simulations. Foil sits on the cotton as a solid, pale satin gold and flattens the fibres under it. Metallic ink soaks into the sheet, reads duller and lets the paper show through. Same price; Kellianne chose the foil.`
1. `givenImage`: `emboss-macro`, `printedImage`: `emboss-reverse`, `givenLabel`: `Inside — the monogram rises`, `printedLabel`: `Reverse — its mirror image sinks`, `why`: `A blind emboss is made by squeezing the paper between two dies, so the reverse always carries a soft, mirrored hollow. It also tells you how the card was made, and it is there under your fingers when you hold it. Both images are production simulations.`

### specItems
```
"10 × 7 in flat, scored and folded to 5 × 7",
"16pt 100% cotton, warm white, archival",
"Black letterpress, polymer plates, inside and outside",
"One spot black, mixed by hand",
"CHENHUI Matte Gold 171M foil on the rules and ornaments, both sides",
"Blind emboss monogram, magnesium die, one location",
"Compared: PANTONE 871 metallic gold ink, letterpressed",
"Client-supplied vector artwork",
"150 cards",
"About three weeks from approved proof, as an average"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["cotton_16pt"]`
- `foilIds`: `["chenhui-chenhui-matte-matte-gold"]`
- `inkIds`: `["pms_process-black_u", "pms_process-black_c"]` (PANTONE 871 was the option compared against, not printed, so it is not tagged)
- `techniqueIds`: `["letterpress", "foil", "foil-matte-gold", "foil-gold", "blind-emboss", "emboss", "folding", "spot-color"]`
- `studioRecipe`: `{ product: "wedding-invitations", paperId: "cotton_16pt", foilIds: ["chenhui-chenhui-matte-matte-gold"], techniqueIds: ["letterpress", "foil-matte-gold", "blind-emboss", "folding"] }`

### faq
1. q `Does a blind emboss show on the back of the paper?` a `Yes, on a single sheet. An emboss is made by squeezing the paper between a metal die and a matching counter, so the shape rises on one face and leaves a soft, mirror-image hollow on the other. Plan the layout so the reverse lands on a blank area, or accept it as part of the piece. Hiding it completely means a thicker, layered build.`
2. q `Is gold foil or metallic gold ink better on cotton paper?` a `It depends how much shine you want. Foil is stamped with heat and pressure, fully opaque, and keeps its metallic look on soft cotton. Metallic ink such as PANTONE 871 is translucent and cotton absorbs it, so it reads softer and duller with the paper showing through. A matte or satin foil sits between the two.`
3. q `How should I set up a folded card file for print?` a `Supply the outside and the inside as two separate spreads, each with two panels and the fold marked down the middle. Name the panels (outside front, outside back, inside left, inside right) and remember every panel is printed on the back of another one. If the cover sits on the wrong half, the card will fold the wrong way.`
4. q `Does a folded cotton card need to be scored?` a `Yes. Cotton is soft and fibrous, and a heavy sheet folded without a score can crack along the spine. A score line pressed down the middle first lets it fold cleanly.`
5. q `Do I need vector artwork for letterpress, foil and embossing?` a `Yes. The emboss die, the foil die and the letterpress plates are all made from vector artwork. Separating the file by finish (ink, foil, emboss) speeds up the proof.`
6. q `How long does a letterpress, foil and emboss order take?` a `We quote about three weeks from the day the invoice is paid and the digital proof is approved. It is an average rather than a guarantee: it depends on what is ahead of your job on press, and it can run a few days either way.`
7. q `What is the difference between a blind emboss and a deboss?` a `A blind emboss pushes the design up out of the paper; a deboss presses it down into the paper. Both use no ink, so the shape is carried only by light and shadow, and on a single sheet each shows as its opposite on the reverse.`

`isConcept`: leave unset. This is a real client and a real, shipped order.

## 3. After the edit
- Run vitest (`src/__tests__/case-studies.test.ts`) and the build, plus the validator and the asset-host check, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/nunn-folded-announcement-letterpress-matte-gold-emboss?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the ten rehosted roles and their measured aspect and well, and any id that did not resolve. Do not publish.
