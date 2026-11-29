<!-- NEEDS RE-CHECK AFTER v02 PLATES (2026-10-08). Do not send or resend to Lovable until the wave-compare board and decision 3 are re-checked against the v02 plates. House Spec v2 retired the 0.6 mm foil floor (foil holds lines down to 0.1 mm); the v01 bold wave redraw is no longer presented as a feature. Policy: claude/policies/art-fidelity-and-distillation.md. If this prompt was already sent, send a correction with the updated copy below. -->

This message is one job: finish it in this turn and don't pick up other queued work.

# Add case study (DRAFT): Chad Montgomery, an A2 typewriter notecard rebuilt from an AI mockup for antique gold foil

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Sayami, Tackett and Kismet entries. Append it after the most recently added code-registry study (currently Manahel Odai), before the `// ── Remaining stubs` block. It must SSR and render at `/case-studies/chad-montgomery-typewriter-notecard-antique-gold-foil?preview=1`.

**It is a draft: `publishedAt: null`.** It must NOT appear in `/case-studies`, `public/sitemap-case-studies.xml`, `public/llms.txt`, any cross-weave block, homepage module or pinned row. The customer has not approved his proof or agreed to be featured yet.

Content plus image rehosting only. Do not change any shared component, layout, validator or other study. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images: rehost first

Same rule and mechanism as Sayami/Tackett: download each source, store `portfolio/case-studies/chad-montgomery-typewriter-notecard-antique-gold-foil/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `chadMontgomery` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink. Rasters only: no SVG or PDF goes in the bucket.

| role | source | expected size | expected aspect / well |
|---|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020855_0a898c8e-6dba-47c6-86c6-667538caa534.png | 2752×1536 | 1.7917 / ~#070807 |
| `client-mockup` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/9e6b2ee4-47e1-4638-9c11-3c2256c6ec0f.png | 1024×1536 | 0.6667 / ~#ccc2b5 |
| `vector-plate` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/3ad18270-e49b-4283-8dd1-5ae55967e9c6.png | 2400×1350 | 1.7778 / ~#f2ede2 |
| `wave-compare` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e31ebc8b-faff-46de-b148-0ce06c6c97d8.png | 2400×1350 | 1.7778 / ~#f2ede2 |
| `foil-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020724_048c237a-b8be-458c-89d0-9fbdfd710e09.png | 1856×2304 | 0.8056 / ~#282520 |
| `gold-vs-antique` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021130_801544f8-c08f-4894-af57-6000730c848b.png | 2752×1536 | 1.7917 / ~#0d0e0e |
| `foil-compare-flat` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/79833213-260f-4b68-bd5e-668570774885.png | 2400×1350 | 1.7778 / ~#f2ede2 |
| `flatlay` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_020728_5e9b0137-a9cd-4e66-8289-10b52057922a.png | 2752×1536 | 1.7917 / ~#0f0f0f |
| `flat-antique` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/d359621d-652c-4518-8c75-7bd204219c92.png | 1700×2199 | 0.7731 / ~#f0eadd |

Four files are NOT on the black plinth, so their wells are light: `client-mockup` (the customer's own mockup on a warm grey board, contact lines blurred), and three 16:9 boards on warm bone (#F2EDE2): `vector-plate`, `wave-compare`, `foil-compare-flat`. `flat-antique` is our flat proof artwork on off-white. Measure all of them; don't assume.

`flat-antique` is rehosted for the record and the Studio seed fallback only; it is not placed in the body.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null). Do not publish until Austin confirms BOTH that the
// customer approved his proof AND that he agreed to be featured (consent
// rule after the 2026-10-05 takedown). Order PP-2026-0726, 500 A2 cards.
// Nothing is printed yet: every photograph is a production simulation built
// from our proof artwork, and the captions and prose say so.
// PRIVACY: the card's real address, phone and email are replaced everywhere
// by a placeholder line (100 MAIN STREET, ANYTOWN CA 00000 / [phone removed] /
// HELLO@EXAMPLE.COM). client-mockup is his own mockup with the contact band
// blurred. His name stays on the card in this draft; Austin decides at consent
// time whether it stays (renders would need regenerating if not).
// 176-2M (antique gold) is a colour row on the matte gold collection, not a
// PublicFoil, so it can't be tagged in foilIds; it lives in prose/specItems.
// The final paper is undecided: cotton_16pt is tagged as the RECOMMENDED
// option, the ordered 16pt off-white uncoated has no registry row.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `chad-montgomery-typewriter-notecard-antique-gold-foil`
- `title`: `Chad Montgomery: a typewriter notecard, from an AI mockup to antique gold foil`
- `displayTitle`: `Room left for the typewriter`
- `constraintLine`: `A personal notecard that started as an AI mockup, with fine linework to carry into foil and a middle that has to stay bare for the typewriter.`
- `clientName`: `Chad Montgomery`
- no `clientUrl`, no `clientSlug` (private individual)
- `productFamily`: `notecards`
- `publishedAt`: `null`
- `cluster`: `story:typewriter-notecard-ai-mockup-to-foil`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.chadMontgomery.hero`)
- `heroFit`: `contain`
- `heroAlt`: `An A2 correspondence card on a black stone plinth, foil stamped in deep matte antique gold: FROM THE OFFICE OF on an arched banner under a small wave, a marquee frame around the name, a bare typing field, and a contact line along the foot. Production simulation.`
- `seoTitle`: `AI Mockup to Antique Gold Foil Notecard | Print Peppermint`
- `seoDescription`: `How we rebuilt an AI mockup as a foil die for an A2 typewriter notecard: fine foil linework, deep matte antique gold and a 100% cotton paper pick.`
- `keywords`: `["ai mockup to foil stamping", "vector rebuild for foil die", "antique gold foil", "typewriter stationery", "a2 notecards foil", "from the office of notecard", "cotton paper for typewriter", "foil stamping minimum line width", "personal correspondence cards"]`
- `studioSeed`: `{ role: "foil-macro", brief: "A personal A2 notecard on soft off-white cotton, one deep matte antique gold foil, the middle left bare." }`

### summary
`Chad Montgomery wanted a personal correspondence card he could feed through his typewriter: "From the office of" at the top, his name in a marquee frame, his contact line at the foot, and the whole middle left for typing. He arrived with an AI mockup that looked finished. We rebuilt it as clean vector for the foil die, kept the character of his linework, pinned "antique gold" to one foil code, and recommended a 100% cotton sheet that a typewriter platen will love.`

### sections (in this order)

1. `prose` (no heading, becomes "The idea"):
   - `Some people still write letters, and some of them still type them. Chad is one of them. He wanted a card that says where it came from before anyone reads a word: "From the office of", his name in a marquee frame, his address and contact line along the foot, and a wide bare field in between for the typewriter.`
   - `He made the first version himself, with an image tool. It looked like a printed card: gold lettering, a little wave in an arch, paper texture, even a shadow. That is a great brief. It is not a file anyone can make a foil die from.`

2. `prose` heading `The client`:
   - `Chad writes real correspondence, the kind that arrives in an envelope. He ordered 500 A2 flat cards, 4.25 × 5.5 inches, hot foil on the front and a blank back.`
   - `He asked for gold, or antique gold, and for the contact line in the same foil as the name. He also asked two good questions we wanted to answer properly: what paper behaves best in a typewriter, and could the envelopes match.`

3. `image` `client-mockup`, alt `The client's AI mockup of the card: gold lettering, a marquee frame with a wave in an arch, and a plain cream field below. Contact lines blurred. Shown as received.`, caption `Chad's mockup, the starting point. Contact lines blurred; everything else as he sent it.`

4. `decision` n 1

5. `prose` heading `Why a mockup can't be stamped`:
   - `Hot foil is pressed onto paper by a heated metal die, and the die is cut from outlines. Every letter, every rule and every curl of the wave has to exist as a path with a real width. An AI mockup is pixels: it shows you what gold looks like, but there is no edge in the file for anyone to cut along.`
   - `So the mockup becomes the brief, and a designer redraws the card. The layout, the proportions and the feeling stay. What changes is everything underneath: the type is set, not painted, and every line gets a real, measured width.`

6. `decision` n 2

7. `image` `vector-plate`, alt `The rebuilt foil artwork as solid black vector on white, with a dashed box marking the bare typing field, beside an enlarged detail of the frame's rules, tick marks and end box.`, caption `The rebuild: one foil plate, the typing field kept clear. Contact line shown as a placeholder.`

8. `decision` n 3

9. `decision` n 4

10. `swap` index 0

11. `prose` heading `Foil holds fine detail`:
    - `Foil holds far more detail than most people expect. Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep gaps inside foil at about 0.25 mm (0.7 pt) so they don't fill in.`
    - `The spray in Chad's wave was drawn with strands around 0.3 mm, comfortably above that. So the wave keeps its character: the curl, the arch and the spray as he drew them. The foil plate is being refined to stay close to his original, and any gap we have to open shows side by side on the proof.`

12. `image` `foil-macro`, alt `Close view of the arch, wave and FROM THE OFFICE OF banner in matte antique gold foil, pressed slightly into soft off-white paper under low raking light. Production simulation.`, caption `Antique gold pressed into the sheet: satin, not mirror. Production simulation.`

13. `decision` n 5

14. `prose` heading `Pinning down antique gold`, with `link: { href: "/foil", label: "Browse the foil library" }`:
    - `"Antique gold" means something different to everyone who says it. To one person it is a warm brassy yellow, to another it is old, brown and quiet. On screen they all look like the same gold, and a hundred golds live in a full foil collection.`
    - `So we put two side by side on the proof: a classic bright metallic gold, and a deep matte antique gold, 176-2M in our foil library. It is muted and a little brown in some light, with a satin sheen instead of a mirror.`
    - `Austin has a soft spot for that one. A designer client picked it for her own stationery years ago. He wasn't sure about it on the chip. Then it printed, a penguin on pinstripe paper, and he fell in love with it. It has been his answer to "antique gold" ever since.`

15. `image` `gold-vs-antique`, alt `Two identical notecards side by side on a black plinth, the left foiled in bright reflective gold, the right in deep matte antique gold. Production simulation.`, caption `Classic bright gold left, antique gold 176-2M right. Production simulation.`

16. `decision` n 6

17. `swap` index 1

18. `prose` heading `Building it like a pizza`:
    - `Austin explains curation with a pizza. The dough is the paper. The sauce is the ink. The cheese is the foil. The toppings are everything else: deboss, edges, the extras. Every layer changes what the next one can do, and the best ones have one star of the show.`
    - `On this card the star is the antique gold. There is no ink at all, so the paper and the foil carry everything, and that is why the dough matters so much here.`

19. `decision` n 7

20. `prose` heading `The paper and the typewriter`, with `link: { href: "/paper/cotton/16pt", label: "See 100% cotton paper" }`:
    - `Chad ordered a 16pt off-white uncoated card. It's a good sheet, it takes foil cleanly, and with no coating the typewriter ribbon sits right on the fibre.`
    - `Our recommendation is one step up: a 100% cotton cover, around 110 lb. Cotton is softer and more forgiving under a typewriter platen, the keys strike into it with a satisfying bite, and foil presses into it beautifully. On cotton we would also push the foil in with a light registered deboss, so the gold sits a hair below the surface. The final paper is Chad's call and is still open.`

21. `image` `flatlay`, alt `Overhead view of the notecard beside a plain matching envelope with its flap open, the round keys of a vintage typewriter just visible at the top corner. Production simulation.`, caption `The card, an envelope and the machine it was made for. Production simulation.`

22. `prose` heading `Where it stands`:
    - `The card is rebuilt and proofed, gold beside antique gold, with every line and gap measured and the typing area clear. Chad has the choice of foil and paper in front of him, and matching A2 envelopes with the return address on the flap in the same foil are quoted alongside.`
    - `Every photograph on this page is a production simulation built from the real proof files, with the contact line replaced by a placeholder. Real photographs replace them once the cards are printed.`

Every image section passes `aspect` and `well` from `R.chadMontgomery.<role>`, as Sayami does.

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below; don't reword them into those terms.

1. label `Make the mockup the brief`
   - wanted: `Print the card exactly as he had made it with an image tool, in gold foil.`
   - constraint: `The mockup is a raster image. A foil die is cut from vector outlines, and pixels have no edge to cut along.`
   - chose: `Keep the layout and redraw every element as clean vector artwork for the die, true to his mockup.`
   - faqQuestion: `Can you turn an AI mockup into a foil stamping die?`
2. label `Set the lettering, don't trace it`
   - wanted: `The marquee name from the mockup: strong classic capitals with tall initials.`
   - constraint: `Traced letters keep every wobble of the image. Small contact type must stay legible in foil, at 7 pt or larger.`
   - chose: `Reset the name in a classic Roman capital (Cinzel Bold) with tall C and M, and the contact line in small caps at 8 pt.`
   - faqQuestion: `What is the smallest type you can foil stamp?`
3. label `Redraw the frame as geometry`
   - wanted: `The marquee frame: arched banner, double rules, tick rows and end boxes.`
   - constraint: `The mockup's frame was painted, with lines and gaps that changed width as they went.`
   - chose: `Rebuild it as true geometry, with even, measured lines and gaps.`
   - faqQuestion: `What's the thinnest line foil can hold?`
4. label `Keep the character of the wave`
   - wanted: `The small breaking wave inside the arch, as detailed as the mockup.`
   - constraint: `The spray strands were about 0.3 mm wide. Foil holds lines down to 0.1 mm, so the detail can stay; only a gap narrow enough to fill in would need opening.`
   - chose: `Keep the wave as he drew it: the curl, the arch and the spray, with the foil plate refined to stay close to his original.`
   - faqQuestion: `Does fine detail survive foil stamping?`
5. label `Keep the middle bare`
   - wanted: `Room to type a real letter on every card.`
   - constraint: `A typewriter needs a flat, clean, uncoated field. Foil or coating there would catch the ribbon and the platen.`
   - chose: `Hold all foil to the head and foot of the card and leave a field about 65 mm deep untouched, front and back.`
   - faqQuestion: `Can you print stationery that works in a typewriter?`
6. label `Pin antique gold to a code`
   - wanted: `Gold, or antique gold.`
   - constraint: `"Antique gold" means a brassy yellow to some people and a quiet brown-gold to others, and a screen can't show the difference.`
   - chose: `Proof a classic bright gold beside 176-2M, a deep matte antique gold, so he picks a code, not an adjective.`
   - faqQuestion: `What is antique gold foil?`
7. label `Recommend cotton for the typewriter`
   - wanted: `A paper that feels good to type on and makes the foil look its best.`
   - constraint: `He ordered 16pt off-white uncoated. It works, but cotton is softer under the keys and takes foil and deboss more deeply.`
   - chose: `Recommend a 100% cotton cover, about 110 lb, with a light registered deboss under the foil. His call.`
   - faqQuestion: `What paper works best in a typewriter?`

### swaps (both use `compositeImage`, a pre-composed 16:9 board)
0. HOLD until a mockup-vs-v02-plate board replaces the v01 `wave-compare` image (which shows the retired bold redraw). Then: `compositeImage`: `wave-compare`, `givenLabel`: `As drawn in the mockup`, `printedLabel`: `The foil plate, kept close to his drawing`, `why`: `Foil holds lines down to 0.1 mm, so the wave's curl, arch and spray stay as he drew them. Left is a crop of the client's mockup; right is our flat proof artwork.`
1. `compositeImage`: `foil-compare-flat`, `givenLabel`: `Classic bright gold`, `printedLabel`: `Antique gold, 176-2M`, `why`: `Same artwork, same paper, two golds. The bright gold is warmer and more reflective; 176-2M is deeper, browner and satin, closer to an old brass plate. Proof artwork, simulated on screen; real foil shifts with the light.`

### specItems
```
"A2 flat correspondence card, 4.25 × 5.5 in, 500 cards",
"Hot foil front, one colour; back blank",
"Foil choice proofed: classic bright gold vs antique gold 176-2M (deep matte)",
"Paper as ordered: 16pt off-white uncoated",
"Recommended: 100% cotton cover, about 110 lb, with a light registered deboss under the foil",
"Typing field about 65 mm deep left bare: no foil, no coating",
"Rebuilt from the client's AI mockup as vector for the foil die",
"Lettering: Cinzel Bold name with tall initials; 8 pt small-caps contact line",
"Fine foil linework kept as drawn (re-measured on the v02 plates)",
"Wave mark kept in character; plate refined toward his original",
"Matching A2 envelopes with flap return address in the same foil, quoted as an add-on"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["cotton_16pt"]` (the recommended cotton; the ordered 16pt off-white uncoated has no row)
- `foilIds`: `[]`. 176-2M is the colour row `chenhui_176-2m` on the matte gold collection, not a `PublicFoil`. If a `PublicFoil` id for 176-2M exists, tell me its id; don't add it yourself.
- `inkIds`: `[]`
- `techniqueIds`: `["foil", "foil-gold", "foil-matte-gold", "deboss"]`
- `studioRecipe`: `{ product: "notecards", paperId: "cotton_16pt", techniqueIds: ["foil-matte-gold", "deboss"] }`. If the Studio has no `notecards` product, use the closest existing stationery product and tell me which.
- `unmappedTags`: `[{ kind: "foil", raw: "176-2M", label: "Antique gold 176-2M (deep matte)" }, { kind: "paper", raw: "16pt off-white uncoated", label: "16pt off-white uncoated (as ordered)" }]` if the type and validator accept them; otherwise skip and tell me.

### faq
1. q `Can you turn an AI mockup into a foil stamping die?` a `Yes, but not directly. A foil die is cut from vector outlines, and an AI mockup is a raster image with no edges to cut along. A designer uses the mockup as the brief and redraws every letter, rule and ornament as vector, at widths foil can hold. The layout and feel stay; the file underneath is new.`
2. q `What is antique gold foil?` a `It is a darker, more muted gold than classic bright gold, often matte or satin rather than mirror, with a slightly brown, aged tone. The name means different things to different people, so we always pin it to a code. Our usual pick is 176-2M, a deep matte antique gold in our foil library.`
3. q `What's the thinnest line foil can hold?` a `Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep gaps inside foil at about 0.25 mm (0.7 pt) so they don't fill in.`
4. q `What paper works best in a typewriter?` a `An uncoated sheet, so the ribbon ink sits in the fibre instead of smearing on a coating. A soft 100% cotton cover around 110 lb is our favourite: it is forgiving under the platen and the keys strike into it cleanly. Very thick double-ply card can be hard to feed, so keep notecards to single-ply.`
5. q `What is the smallest type you can foil stamp?` a `About 7 pt for a simple serif or sans in a single line, a little larger for reversed type or fine hairline faces. Foil spreads very slightly as it presses, so small type should have open counters and generous spacing. The contact line on this card is set in small caps at 8 pt.`
6. q `Does fine detail survive foil stamping?` a `Most of it does. Foil holds lines down to 0.1 mm (0.28 pt), finer than most people expect. We keep the character of a mark, change only what the press can't hold (usually a gap so narrow it would fill in), and show any change side by side on the proof before anything is made.`
7. q `Can you foil and deboss in the same pass?` a `Yes. A registered deboss pushes the foil slightly below the paper surface in the same hit, with the same die. It works best on a soft sheet like 100% cotton, where the foil sits in a shallow, crisp impression.`

`isConcept`: leave unset. Real customer, real order.

## 3. After the edit
- Run the validator, `src/__tests__/case-studies.test.ts` and the build, including the asset-host check, and confirm zero errors for this slug.
- Confirm the study renders at `/case-studies/chad-montgomery-typewriter-notecard-antique-gold-foil?preview=1` (hero, five body images, both swap boards, seven decisions, FAQ) and is NOT in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the nine rehosted roles with measured aspect/well, the result of the 176-2M / notecards / unmappedTags checks, and any id that did not resolve. Do not publish.
