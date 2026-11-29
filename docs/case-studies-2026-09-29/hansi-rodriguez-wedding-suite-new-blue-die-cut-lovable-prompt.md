# Add case study: Hansi Rodríguez — a 25-piece wedding suite with the colour in the paper

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and same mechanism as Kismet: download each source, store `portfolio/case-studies/hansi-rodriguez-wedding-suite-new-blue-die-cut/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `hansiRodriguez` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source |
|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_16498f84-3b2d-40b4-acc4-39f3aeb3f1c1.png |
| `edge-white` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203857_455aed42-9af3-4ba9-918c-c2640472b1e4.png |
| `edge-blue` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_296eff87-60f8-48a8-8d7a-a6abcbe05886.png |
| `blind-emboss` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203644_46252ec1-91ba-4b5b-9719-f185e14dd74b.png |
| `tone-on-tone` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_a3009133-db11-4b84-a0bd-73ff881a8b96.png |
| `fold-diagram` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203859_c9603917-cb56-4ca2-a2f7-005b9688be9f.png |
| `jacket-open` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_98a9ae99-9f0d-4e36-97f7-971cb0e3f38b.png |
| `cotton-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203857_25b00246-43b9-4bc8-a274-b85d03eba108.png |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_13f3510b-611b-4386-b697-96864d626e43.png |
| `insert-options` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_6b4e4902-97ea-4e53-b6ff-142291af1d46.png |
| `small-cards` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_4908186f-f522-447d-8894-35615e3fd88a.png |
| `envelope` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203643_915439d8-f61a-44f5-b5a5-d11ddd286823.png |

`fold-diagram` is a flat spec-sheet drawing on a warm off-white page (#F4F0E8), NOT the black plinth, so its well will measure light. Everything else sits on the house black plinth. `hero`, `fold-diagram`, `jacket-open`, `thickness` and `insert-options` are 16:9; the rest are 4:5.

None of these images contain the client's own artwork, monogram or wording. The small blossom outline is a stand-in motif, and the alt text says so where it appears.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. Pre-production: every photograph
// is a production simulation made from the consultation spec, before any
// plate or die exists, and the captions and prose say so. The couple's own
// artwork is NOT shown; the blossom outline is a stand-in motif.
// The suite was quoted (QR-2026-0486) but not ordered. "Where it stands"
// says so plainly. No prices, no vendor names, no client-stated budget.
// Confirm Hansi Rodríguez is happy to be shown before this goes live.
// If she isn't, change clientName to "Private wedding, Honduras" and
// replace her name in title, seoTitle, summary and "The client" prose.
// No clientUrl: private individual.
// The 700gsm main-invitation cotton has no exact registry row (house
// cotton is 16pt 400gsm / 32pt 600gsm / 48pt 900gsm), so no cotton paper
// id is tagged. The envelope cotton and text-weight details stock are
// also untagged. No PMS is tagged: the baby blue was never matched.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `hansi-rodriguez-wedding-suite-new-blue-die-cut`
- `title`: `Hansi Rodríguez: a 25-piece letterpress wedding suite with the colour in the paper`
- `displayTitle`: `The blue goes all the way through`
- `constraintLine`: `Twenty paper invitations for the guests who will keep them, itemized so the couple could cut to fit.`
- `clientName`: `Hansi Rodríguez`
- no `clientUrl`
- `productFamily`: `wedding-invitations`
- `publishedAt`: `null` (draft; reachable at `/case-studies/hansi-rodriguez-wedding-suite-new-blue-die-cut?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:small-run-wedding-suite-dyed-through-die-cut`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero`
- `heroFit`: `"contain"` (landscape hero, the suite sits near both edges)
- `heroAlt`: `A wedding suite on a black plinth: a gate-fold jacket in soft sky-blue Colorplan New Blue with scalloped die-cut flaps, half open around a warm white cotton invitation, beside a lined cotton envelope and a blue wax seal. Stand-in blossom motif. Production simulation, before press.`
- `seoTitle`: `Hansi Rodríguez Wedding Suite: Colorplan Die-Cut & Cotton Letterpress | Print Peppermint`
- `seoDescription`: `A 25-piece letterpress wedding suite: 700gsm cotton, a die-cut gate-fold in dyed-through Colorplan New Blue, lined envelopes, itemized to fit a budget.`
- `keywords`: `["letterpress wedding invitations", "small batch wedding invitations", "die-cut wedding invitation", "gate-fold invitation jacket", "Colorplan New Blue", "100% cotton wedding invitations", "tone-on-tone letterpress", "blind emboss wedding invitation", "wedding envelope addressing", "wax seal stickers", "itemized wedding stationery quote"]`

### summary
`Hansi Rodríguez was designing her own wedding suite for a big guest list. Most guests would get a digital invitation; twenty would get paper. We specced seven pieces on a video call: a 700gsm cotton invitation in one letterpress blue, a die-cut gate-fold jacket in dyed-through Colorplan New Blue, a floral insert, two small torn-edge cards, lined cotton envelopes with printed addresses, and wax seal stickers. Then we itemized every piece so the couple could see what to keep and what to cut.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Most of the guests would get a link. Twenty would get paper: the people the couple knew would value it.`
   - `When a suite is that small, it can be as special as you like, but every die, plate and hand-mixed ink is paid for by twenty-five copies instead of two hundred. So the job was to spec the best version properly, then show the couple exactly where the money goes.`

2. `prose` heading `The client`:
   - `Hansi Rodríguez lives in Honduras and was planning a big wedding with a lot of family. Post isn't used there the way it is in the US, so the plan was digital invitations for almost everyone and a small run of printed suites for the guests who would value them.`
   - `She designed the suite herself in Illustrator, in vector, in an off-white and blue palette to sit with the white and blue hydrangeas planned for the day. Her own print background is billboards, which is about as far from letterpress as print gets. She told us so on the call, and said she was open to learning.`

3. `decision` n 1
4. `decision` n 2
5. `prose` heading `Where the money goes`:
   - `On a suite like this the paper is not the expensive part. We hand-mix every ink, make a metal cutting die for each shape, like a cookie cutter, and feed, cut, score, fold and assemble every piece by hand. A custom envelope alone is printed flat, die-cut, glued and folded.`
   - `That work is almost the same for twenty-five copies as for a hundred. So cutting quantity saves very little. Dropping or simplifying a piece saves a lot. For example, the jacket could be printed in four-colour process on white paper, with the budget spent on the die cut instead of the coloured stock and the letterpress.`

6. `decision` n 3
7. `swap` index 0
8. `image` — `fold-diagram`, alt `Flat diagram of the gate-fold jacket: a long sky-blue strip with two dashed fold lines and scalloped die-cut ends, and the same strip folded closed with both flaps meeting at the centre. Production simulation.`, caption `One 14 × 5 in strip, two scores, closing to 5 × 7. Production simulation.`
9. `prose` heading `The jacket`:
   - `The jacket is a single strip, about 14 × 5 in, scored twice so two flaps fold in and meet over the invitation at 5 × 7. Both ends are die-cut to the floral outline, and 300–350gsm is enough to hold a crisp fold without cracking.`
   - `If it's printed, the blue sits on top of white card, and a solid flood of letterpress ink on a large area mottles. If the blue is in the paper, the face is even and the cut is clean. Blue is a popular colour in the Colorplan range, and New Blue sat closest to the design.`
10. `decision` n 4
11. `swap` index 1
12. `decision` n 5
13. `image` — `jacket-open`, alt `Overhead view of the sky-blue gate-fold jacket opened flat, blossom outlines letterpressed tone on tone on both scalloped flaps, a warm white cotton invitation and two torn-edge cards on the centre panel. Stand-in blossom motif. Production simulation.`, caption `Opened flat, the floral marks all sit on one face. Production simulation.`
14. `decision` n 6
15. `image` — `cotton-macro`, alt `Macro of a warm white 100% cotton invitation card under raking light, a blossom outline letterpressed in pale baby blue and pressed into the fibre. Stand-in blossom motif. Production simulation.`, caption `Unbleached cotton and one pale blue, pressed in. Production simulation.`
16. `image` — `thickness`, alt `Three papers from the suite seen edge-on at plinth level: the thick warm white cotton invitation, the thinner blue Colorplan jacket stock, and a thin torn-edge text-weight card on top. Production simulation.`, caption `700gsm cotton, 350gsm Colorplan, text weight, edge-on. Production simulation.`
17. `decision` n 7
18. `image` — `insert-options`, alt `Three warm white cotton invitations side by side, each with a small scalloped die-cut insert: soft sky blue, deep cobalt and natural white, each with a blossom pressed tone on tone. Stand-in blossom motif. Production simulation.`, caption `New Blue, cobalt or natural white for the small insert. Production simulation.`
19. `prose` heading `The small pieces`:
   - `Two little cards, about 3 × 2.5 in, carry the dress code and the RSVP details. Hansi wanted them on a text-weight paper with torn, feathered edges, the plain back the same colour as the front, and room at the top to punch a small hole and tie them together with a ribbon.`
   - `A 4.4 × 3.4 in die-cut floral piece floats over them, with the same finish as the jacket on the front and the date on the back, so guests have something small to keep.`
20. `image` — `small-cards`, alt `Two small warm white text-weight cards with softly torn edges, tied through punched holes with a pale blue ribbon, beside a scalloped sky-blue die-cut insert, on a black plinth. Production simulation.`, caption `Torn-edge detail cards, tied, and the die-cut insert. Production simulation.`
21. `decision` n 8
22. `image` — `envelope`, alt `The back of a warm white cotton envelope with its flap open, showing a blue and white hydrangea-pattern liner, with a dusty blue wax seal sticker at the flap. Production simulation.`, caption `Cotton envelope, printed liner, wax seal sticker. Production simulation.`
23. `prose` heading `About the images`:
   - `A couple who has never bought stationery can't picture the difference between a blue printed on white and a blue that is in the paper, or between a blind emboss and a letterpress line, from a spec sheet. A screen shows all of them as the same flat picture.`
   - `So for this page we put each option under the same raking light, on the papers from the quote. The flowers here are a stand-in, not the couple's design. Every photograph on this page is a production simulation made before press.`
24. `prose` heading `Where it stands`:
   - `The itemized quote went out the same afternoon as the call. It came in above what the couple had pictured, and Hansi asked how small the run could go.`
   - `The honest answer is that at twenty-five copies, fewer copies barely moves the price. Dropping a piece or simplifying a process does. We asked for a ceiling so we could rebuild the suite to fit it, and followed up again in August. The suite was not printed with us.`

### decisions
Every `label` and `chose` below is free of the words the ledger filter drops, and every `chose` is under 140 characters.

1. label `Price every piece on its own line`
   - wanted: `A luxurious suite, with no budget in mind yet.`
   - constraint: `The couple had never bought stationery and asked for honest numbers. A single total hides which piece is expensive and why.`
   - chose: `An itemized quote: size, paper, ink and finish for each of the seven pieces, so the couple can drop or simplify any one.`
   - faqQuestion: `Can a wedding invitation quote be itemized so we can cut to budget?`
2. label `Twenty guests, twenty-five suites`
   - wanted: `Twenty paper invitations for the guests who will keep them. Everyone else gets a digital invitation.`
   - constraint: `At this size, setup is most of the cost: hand-mixed ink, plates and cutting dies. A bent or lost piece can't be cheaply reprinted later.`
   - chose: `Quote 25 of every piece. Five spares cost little once setup is paid, and they cover keepsakes and accidents.`
   - faqQuestion: `How many extra wedding invitations should I order?`
3. label `Put the colour in the paper`
   - wanted: `A blue die-cut jacket around an off-white invitation.`
   - constraint: `Printing blue onto white card leaves a white line on every die-cut edge, and a solid flood of letterpress ink mottles.`
   - chose: `GF Smith Colorplan New Blue, dyed through to the core, so every cut edge is the same blue as the face.`
   - faqQuestion: `Why do die-cut invitations show white edges?`
4. label `Matte, not shiny`
   - wanted: `Floral outlines that read on the blue jacket, with no shine.`
   - constraint: `A blind emboss shows the shape but no darker line. Clear and pearlescent foils add contrast, but they catch the light.`
   - chose: `Tone-on-tone letterpress: one hand-mixed blue on New Blue, pressed in. The lines carry colour and a soft pillow, no sheen.`
   - faqQuestion: `What is tone-on-tone letterpress?`
5. label `One face, or a reveal inside`
   - wanted: `The couple's monogram revealed when the jacket opens.`
   - constraint: `Opened flat, all the jacket's artwork sits on one face. Printing the inside too is a second pass, and there is no rule for where a monogram belongs.`
   - chose: `Quoted with a second pass so the monogram can sit inside as a reveal. At 25 copies it adds little, and it can be dropped.`
   - faqQuestion: `Should the monogram go inside or outside the invitation jacket?`
6. label `Off-white from the fibre`
   - wanted: `A thick off-white main invitation with one soft blue.`
   - constraint: `Bright white stock is bleached and reads cold next to blue. The couple wanted warm, but not a full ivory.`
   - chose: `5 × 7 in, 700gsm 100% cotton, unbleached warm white, letterpressed one side in one hand-mixed baby-blue PMS.`
   - faqQuestion: `What paper is best for letterpress wedding invitations?`
7. label `Give the small piece contrast`
   - wanted: `A die-cut floral insert with the date on the back, floating over the detail cards.`
   - constraint: `In the same New Blue as the jacket it gets lost against it. A deep cobalt may be too dark for a pale suite.`
   - chose: `Priced in New Blue, with a darker blue or natural white cotton ready to swap in once the couple lays out the stack.`
   - faqQuestion: `How do you choose paper colours for a wedding invitation suite?`
8. label `Envelopes are made, not bought`
   - wanted: `Cotton envelopes that match the suite, lined inside, with the guests' addresses printed.`
   - constraint: `A custom envelope is printed flat, die-cut, glued and folded. At this quantity that is a real line item, and a stock printed envelope may carry a 100-piece minimum.`
   - chose: `Cotton envelopes made from flat sheets, a four-colour liner inside, and each guest's address printed, not handwritten.`
   - faqQuestion: `Can you print guest addresses on wedding envelopes?`

### swaps
0. `givenImage`: `edge-white`, `printedImage`: `edge-blue`, `givenLabel`: `Blue printed on white card — the cut shows white`, `printedLabel`: `Colorplan New Blue — the cut stays blue`, `why`: `The same scalloped die line two ways. Printed blue sits on top of white card, so every cut exposes a thin white core and a large solid flood can mottle. A dyed-through sheet is blue all the way through, so the edge disappears into the face. Production simulations.`
1. `givenImage`: `blind-emboss`, `printedImage`: `tone-on-tone`, `givenLabel`: `Blind emboss — shape, no ink`, `printedLabel`: `Tone-on-tone letterpress — shape and a little colour`, `why`: `Both are matte. A blind emboss pushes the outline up with no ink, so it only shows when light rakes across it. Letterpress in a slightly deeper blue presses the line in and gives it colour, so it reads from across a table. The price is about the same, so it is a matter of taste. Production simulations.`

### specItems
```
"Main invitation: 5 × 7 in, 700gsm 100% cotton, unbleached warm white",
"One hand-mixed baby-blue PMS, letterpress, front only",
"Gate-fold jacket: about 14 × 5 in, two scores, closes to 5 × 7 in",
"Jacket stock: GF Smith Colorplan New Blue, dyed through, 300–350gsm",
"Jacket: die-cut floral ends, one PMS tone-on-tone letterpress",
"Die-cut floral insert: 4.4 × 3.4 in, date on the back",
"Two detail cards: 3 × 2.5 in, 100lb text, torn edges",
"Envelopes: 5.25 × 7.25 in, 130–150gsm cotton, four-colour liner",
"Guest addresses printed on every envelope",
"Self-adhesive wax seal stickers with the couple's monogram",
"25 of every piece: 20 guests plus spares",
"Client-supplied vector artwork from Illustrator",
"Itemized quote, one line per piece"
```

### materials (all verified against the registries; tell me if any don't resolve)
- `paperIds`: `["colorplan_new_blue", "colorplan_cobalt"]`
- `foilIds`: `[]` (clear gloss and pearl white were offered on the call and set aside; not tagged so the study does not list under "printed with" on those foil pages)
- `inkIds`: `[]`
- `techniqueIds`: `["letterpress", "deboss", "blind-emboss", "blind-deboss", "die-cut", "folding", "one-color", "spot-color", "envelope-liner", "wax-seal", "hand-torn", "foil-clear"]`
- `studioRecipe`: `{ product: "wedding-invitations", paperId: "colorplan_new_blue", techniqueIds: ["letterpress", "die-cut"] }`

### faq
1. q `How many wedding invitations should I print if most guests get a digital invite?` a `Count the households you want to hold paper, then add about a quarter for spares: keepsakes for the couple and parents, and one for anything bent in the post. At small runs the setup is most of the cost, so a few extra copies add very little.`
2. q `Why do die-cut invitations show white edges?` a `When a colour is printed onto white card, the cut exposes the white core, so every die-cut edge shows a thin white line. A dyed-through paper like GF Smith Colorplan is coloured all the way through, so the cut edge matches the face.`
3. q `What is the difference between blind embossing and letterpress?` a `A blind emboss pushes a shape up out of the paper with no ink, so you see it only in light and shadow. Letterpress presses inked type or artwork down into the paper, so you get colour and a recess you can feel. On soft cotton or Colorplan, both stay matte.`
4. q `Is 100% cotton paper white or ivory?` a `Unbleached cotton is a warm natural white: softer than bright white, lighter than cream. Cotton is also made in ivory shades for a fuller, creamier look. Seen next to blue, the natural white reads warm without turning yellow.`
5. q `Will ordering fewer wedding invitations make them much cheaper?` a `Not much. Mixing inks, making plates and cutting dies costs the same whether you print twenty-five or a hundred. To bring a luxury suite down in price, drop a piece or simplify a process, such as printing the jacket colour instead of using a coloured paper.`
6. q `Can you print guest addresses on the envelopes?` a `Yes. Each envelope is printed with its own address from your guest list, so nothing has to be handwritten, and the addressing matches the rest of the suite.`
7. q `What is a gate-fold invitation jacket?` a `A single strip of card scored twice so two flaps fold in and meet in the middle, wrapping the invitation like a pair of doors. The flap edges are often die-cut into a shape, which is why a dyed-through paper matters.`

`isConcept`: leave unset. This is a real client and a real quote, not spec work.

## 3. After the edit
- Run the validator and `src/__tests__/case-studies.test.ts`, then the build, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/hansi-rodriguez-wedding-suite-new-blue-die-cut?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the twelve rehosted roles with measured aspect and well, and any id that did not resolve. Do not publish.
