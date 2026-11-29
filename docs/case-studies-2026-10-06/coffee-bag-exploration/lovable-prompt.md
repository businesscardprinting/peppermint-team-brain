This message is one job: finish it in this turn and don't pick up other queued work.

# Add design exploration: five coffee bags (concept study, isConcept: true)

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Kismet, Sayami and Chad Montgomery entries. Append it after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

This is a **design exploration**, not client work: set `isConcept: true`, no `clientName`, no `clientUrl`, no `clientSlug`. The five brands are invented. Every caption says "design exploration".

Content plus image rehosting only. Do not change any shared component, layout, validator or other study. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images: rehost first (never hotlink)

Same mechanism as every 2026-09 study: download each source, store `portfolio/case-studies/coffee-bag-design-exploration/<role>.png` in the `ai-visualizer` bucket with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `coffeeBags` block to `renders-2026-09.ts` with the `r()` helper.

| key | role | source | size |
|---|---|---|---|
| `fenna` | `fenna-lisboa` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021249_4547f4fc-4b57-4027-a977-be931c9229b1.png | 1792×2400 |
| `okta` | `okta-kyoto` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021249_eba55e8e-e867-49e9-a11c-57402da13130.png | 1792×2400 |
| `mora` | `mora-marrakech` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021249_251945ba-4460-4c4c-896d-be66c1c24f63.png | 1792×2400 |
| `briso` | `briso-istanbul` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021249_2c0ac9bc-f2a8-4bb2-86c4-92344f6bb7d4.png | 1792×2400 |
| `halda` | `halda-oaxaca` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20261006_021250_7e23831c-799d-41bb-9efe-e3429d107f10.png | 1792×2400 |

All five are 3:4 (0.7467) on a light bamboo counter, NOT the black plinth, so the wells will measure warm and light (MÔRA's bag is black). Measure; don't assume. If a source fails to download, stop and tell me.

## 2. The study entry

Header comment:

```
// ───────────────────────────────────────────────────────────────────────
// DESIGN EXPLORATION (isConcept: true). Five invented coffee brands, made by
// our studio as a packaging study. No client, no order, nothing printed.
// The bags are shown printed straight onto the pouch in one ink: in real
// production that is a digitally printed pouch (about 500 per design and up).
// Foil, letterpress and deboss are only offered on labels, tags and bands,
// never on the pouch itself. The copy says so; keep it that way.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `coffee-bag-design-exploration-five-roasters`
- `title`: `Five coffee bags I'd steal off a café shelf, and how to actually print them`
- `displayTitle`: `Two double shots, five bags`
- `constraintLine`: `One ink, one city, one line drawing per bag, and the honest truth about which finishes a coffee pouch can take.`
- `isConcept`: `true`
- `productFamily`: `coffee-bags` if it exists in the registry; otherwise the closest packaging family (`packaging` or `labels`) and tell me which.
- `publishedAt`: `"2026-10-06"`
- `cluster`: `story:coffee-bag-design-exploration`
- `heroImage` / `heroWell` / `heroAspect`: from `R.coffeeBags.briso`
- `heroFit`: `"contain"`
- `heroAlt`: `A flat-bottom coffee bag in pale blush paper printed in one deep teal ink: BRISO Coffee Atelier at the top, ISTANBUL set vertically up the left edge, and a line drawing of domes and four minarets framing the tasting notes fig, molasses, toasted hazelnut. Design exploration.`
- `seoTitle`: `Custom Coffee Bag Design: 5 Pouch Concepts and What You Can Really Print | Print Peppermint`
- `seoDescription`: `Five coffee bag concepts for invented roasters, one ink each, plus what a coffee pouch can really take: digital print, spot gloss, foil labels and tags.`
- `keywords`: `["custom coffee bags", "coffee bag design", "coffee pouch design", "custom printed coffee pouches", "coffee packaging ideas", "one colour packaging design", "kraft coffee bag", "flat bottom coffee bag", "coffee bag labels", "foil coffee labels", "can you foil stamp coffee bags", "coffee roaster branding", "small batch coffee packaging"]`
- `studioSeed`: `{ role: "briso-istanbul", brief: "A 250 g flat-bottom coffee bag in one deep ink on pale paper, the city set vertically up the left, a line drawing of a landmark framing the tasting notes." }`
- `studioRecipe`: use the closest existing packaging or label product with `techniqueIds: ["spot-color"]`. If no packaging product exists in the Studio, omit `studioRecipe` and tell me.

### summary
`I'm a coffee freak. A good day is one where I stop at two double shots. A bag from a little Berlin roaster sat next to my grinder one morning, one red ink on kraft, a line drawing of a cathedral, the tasting notes tucked inside it, and I couldn't stop looking at it. So our studio made five of our own: five invented roasters, five cities, five colourways, one ink each. Then I wrote down the part most packaging pages skip: which premium finishes a coffee pouch can really take, and which ones belong on a label instead.`

### sections (in this order)

1. `prose` (no heading):
   - `I have an embarrassingly serious espresso setup at home. Grinder, scale, the whole ritual. Two double shots and I'm a pleasant person. Three and my team starts getting voice notes at 6 am.`
   - `So I look at a lot of coffee bags. Most are loud: six colours, a gradient, a cartoon bean. The ones I keep, after the coffee is gone, are the quiet ones. One ink. A good drawing. A sense of place. This exploration is five of those, built around one idea: the bag tells you where the coffee is from and what it tastes like before you open it.`

2. `image` `fenna`, alt `A flat-bottom coffee bag in white kraft paper printed in one cobalt blue ink: FENNA Coffee Roasters, LISBOA set vertically, a line drawing of a riverside watchtower framing the tasting notes honey, almond, orange zest, and a five-dot roast scale on medium.`, caption `FENNA, Lisboa. Azulejo cobalt on white kraft. Design exploration.`

3. `prose` heading `The system: one ink, one city, one drawing`:
   - `Every bag follows the same rules, so you could line twenty of them up on a shelf and they'd read as one roaster. One spot colour, never two. The wordmark at the top. The city running up the left edge like a spine. A single-weight line drawing of a landmark, with the tasting notes living inside it. A five-dot roast scale. The weight bottom right.`
   - `One ink is a design decision and a money decision at the same time. Every extra colour is another plate, another setup, another chance for registration to drift. One ink, printed well, looks more confident than four inks printed fine.`

4. `decision` n 1

5. `image` `okta`, alt `A gusseted coffee bag in natural brown kraft printed in one matcha green ink: OKTA Roastery, KYOTO set vertically, a line drawing of a five-tier pagoda between two pine trees framing the tasting notes cocoa nib, plum, cedar.`, caption `OKTA, Kyoto. Matcha green on brown kraft. Design exploration.`

6. `image` `mora`, alt `A flat-bottom coffee bag in matte black paper printed in one saffron orange ink: MÔRA Kaffeehaus & Rösterei, MARRAKECH set vertically, a minaret, horseshoe arches and a palm framing the tasting notes dates, cardamom, dark caramel.`, caption `MÔRA, Marrakech. Saffron on matte black, the one that stops you in the aisle. Design exploration.`

7. `prose` heading `Colour does the selling`:
   - `Same layout, five completely different personalities. Cobalt on white feels like a tiled Lisbon doorway. Green on brown kraft feels earthy and slow. Saffron on black feels like a late night in the medina. Teal on blush feels like a gift. Hot pink on sand feels like a party you weren't invited to but should have been.`
   - `That's the trick with one-ink packaging. When you only get one colour, the colour of the bag itself becomes your second colour, for free. Kraft, white, black and blush aren't backgrounds. They're half the palette.`

8. `decision` n 2

9. `image` `halda`, alt `A flat-bottom coffee bag in sand-coloured kraft printed in one hot magenta ink: HALDA Tostadores, OAXACA set vertically, a baroque church front with twin bell towers and an agave framing the tasting notes brown sugar, mole, orange peel.`, caption `HALDA, Oaxaca. Hot pink on sand kraft. Design exploration.`

10. `prose` heading `What a coffee bag can actually take`:
    - `Here's the part I wish more packaging pages said out loud. A coffee bag is not a business card. It's a laminate, usually paper or film bonded to a barrier layer, with a one-way valve so the fresh roast can breathe out CO2 without letting oxygen in. That construction decides which finishes are possible.`
    - `Printed straight on the bag, the way these five are shown, means a digitally printed pouch. That runs from about 500 bags per design. You can add a soft-touch finish and a registered gloss on top, what most people call spot UV, and you can foil a small logo area as an extra step.`
    - `What you can't do is letterpress a coffee bag, and a real deboss isn't something we'll promise on a pouch either. The bag is soft and full of beans, there's nothing for a plate to bite into. That's not a dead end. It's where labels, tags and belly bands come in.`

11. `decision` n 3

12. `decision` n 4

13. `prose` heading `Where the special finishes live`, with `link: { href: "/coffee-bags", label: "See coffee bags and labels" }` (if `/coffee-bags` doesn't exist yet in this build, use `/labels/foil-labels` and tell me):
    - `If you want the stuff we're known for, foil, letterpress, a deboss you can feel with your thumb, put it on paper and put the paper on the bag. A foil label on a matte black stock bag. A letterpress tag on a tin tie. A die-cut belly band on a holiday roast.`
    - `That route also fixes the biggest problem small roasters have, which is that origins change every few weeks. One bag for everything, one label per coffee. Run 250 labels of the Ethiopian, 250 of the Colombian, and you're not sitting on 5,000 printed pouches for a coffee you'll sell out of in a month.`

14. `image` `briso`, alt `BRISO Coffee Atelier bag in pale blush paper printed in deep teal: ISTANBUL set vertically, a domed skyline with four minarets and a crescent moon framing the tasting notes fig, molasses, toasted hazelnut.`, caption `BRISO, Istanbul. Teal on blush, the gift-shelf bag. Design exploration.`

15. `decision` n 5

16. `prose` heading `Food-safe means paperwork, not vibes`:
    - `The bag that touches your coffee has to be made for food contact, and the converter who makes it should hand you a declaration of compliance for that exact structure. The ink and foil on a label sit outside the barrier, on the outside of the bag, which is one more reason the label route is so clean for small runs.`
    - `Same goes for green claims. Recyclable and compostable are specific materials with specific paperwork. Foil-on-kraft-on-aluminium is none of those things, and we'd rather tell you that now than print it on your bag.`

17. `prose` heading `Want your own?`:
    - `Send us your roaster name, your origins and the one colour you can't live without. We'll tell you which route fits your volume: printed pouches if you're moving thousands of one coffee, stock bags with foil or letterpress labels if your menu changes every month. Either way, it'll look like you meant it.`

Every image section passes `aspect` and `well` from `R.coffeeBags.<key>`.

### decisions
1. label `One ink per bag`
   - wanted: `Packaging that feels crafted and calm on a crowded coffee shelf.`
   - constraint: `Every extra colour adds a plate and a setup, and busy multicolour bags all start to look the same.`
   - chose: `One spot colour per bag, with the bag's own paper colour doing the work of a second colour.`
   - faqQuestion: `Why use one colour on coffee packaging?`
2. label `Let the bag be the second colour`
   - wanted: `Five roasters with five distinct personalities from one layout.`
   - constraint: `Same grid, same drawing style, same type hierarchy on every bag.`
   - chose: `Change the stock (white kraft, brown kraft, matte black, blush, sand) and pair each with one ink: cobalt, green, saffron, teal, hot pink.`
   - faqQuestion: `What colours work best on kraft coffee bags?`
3. label `Print the pouch digitally`
   - wanted: `The design printed edge to edge on the bag itself.`
   - constraint: `Plate-printed pouches make sense at about 10,000 per design. Small roasters don't sell 10,000 bags of one origin.`
   - chose: `Digitally printed pouches from about 500 per design, with soft-touch and a registered gloss as the premium options.`
   - faqQuestion: `What is the minimum order for custom printed coffee bags?`
4. label `No letterpress on the pouch`
   - wanted: `The pressed-in feel of letterpress and deboss on the bag.`
   - constraint: `A coffee pouch is a soft laminate full of beans. There's nothing for a letterpress plate or a deboss die to press into.`
   - chose: `Keep letterpress and deboss for paper: labels, tin-tie tags and belly bands that go on the bag.`
   - faqQuestion: `Can you letterpress or emboss a coffee bag?`
5. label `Labels for changing origins`
   - wanted: `A premium look for a menu that changes every few weeks.`
   - constraint: `Printed pouches lock you into one design per run, and leftover bags for a sold-out coffee are dead stock.`
   - chose: `One stock bag for every coffee and a foil or letterpress label per origin, in runs of 250 or 500.`
   - faqQuestion: `What's the best way to brand coffee bags on small runs?`

### specItems
```
"Five invented roasters: FENNA, OKTA, MÔRA, BRISO, HALDA",
"Flat-bottom and gusseted coffee bags with one-way degassing valve",
"One spot colour per bag",
"Stocks: white kraft, brown kraft, matte black, blush, sand kraft",
"Inks: cobalt, matcha green, saffron, deep teal, hot magenta",
"Layout: wordmark, vertical city, line-drawn landmark framing the tasting notes, 5-dot roast scale",
"Printed-pouch route: digital, from about 500 per design",
"Premium route for small runs: stock bag plus foil or letterpress label, tag or band"
```

### materials
- `paperIds`, `foilIds`, `inkIds`: `[]` (no registry rows for pouch laminates).
- `techniqueIds`: `["spot-color"]`; add `"foil"` only if the validator allows tags that appear in prose as an option rather than on the piece shown. If unsure, leave it out and tell me.

### faq
1. q `Can you foil stamp coffee bags?` a `Yes, within limits. A small one-colour foil logo can be stamped onto a paper-faced bag as an extra step, away from the zipper, valve and gussets. Large foil areas and multi-colour foil are better on a label. On small runs, a foil label on a stock bag is usually the cleaner, cheaper route.`
2. q `Can you letterpress or emboss a coffee bag?` a `Not the bag itself. A coffee pouch is a soft laminate with nothing firm for a letterpress plate or deboss die to press into. Put letterpress and deboss on paper instead: a label, a tin-tie tag or a belly band, then attach it to the bag.`
3. q `What is the minimum order for custom printed coffee bags?` a `Digitally printed pouches usually start around 500 bags per design. Plate-printed (rotogravure) pouches make sense from about 10,000 per design. Below 500, the best route is a stock valve bag with a custom printed or foil label.`
4. q `Do coffee bags need a degassing valve?` a `For whole-bean, freshly roasted coffee, yes. Fresh coffee keeps releasing CO2 for days after roasting. A one-way valve lets that gas out without letting oxygen in, so the bag doesn't puff up and the coffee stays fresh longer.`
5. q `Is spot UV possible on coffee bags?` a `A version of it. On pouches it's a registered gloss varnish, usually over a soft-touch or matte finish, so a logo or illustration shines against a velvety bag. It's an option on digitally printed pouches and on labels.`
6. q `Are custom coffee bags food safe?` a `The bag must be made from materials approved for food contact, and the maker should supply a declaration of compliance (in the US, an FDA compliance letter) for that structure. Print on the outside and labels on the outside sit beyond the barrier layer.`
7. q `Are kraft coffee bags recyclable or compostable?` a `It depends on the whole structure, not the look. Many kraft bags are paper laminated to film and foil, which is neither recyclable nor compostable. Recyclable mono-material and certified compostable bags exist, but only claim it if the maker certifies that exact bag.`
8. q `What colours work best on kraft coffee bags?` a `Deep, saturated inks: navy, forest green, oxblood, black, burnt orange. Kraft is brown and slightly translucent, so pale colours sink in and look muddy. On a light pastel, lift it with a white underprint or switch to white or blush stock.`

## 3. Check before you finish
- Build passes; validator and `src/__tests__/case-studies.test.ts` pass for this slug; asset-host check passes (no cloudfront URLs in the repo).
- `/case-studies/coffee-bag-design-exploration-five-roasters` renders hero, five images, five decisions and the FAQ, shows the concept/design-exploration label, and appears in `/case-studies`, the case-study sitemap and llms.txt.
- No prices, costs, vendor names or production locations anywhere on the page.
- Reply with the five rehosted roles with measured aspect and well, the `productFamily` and `studioRecipe` you used, and the commit SHA. Do not publish.
