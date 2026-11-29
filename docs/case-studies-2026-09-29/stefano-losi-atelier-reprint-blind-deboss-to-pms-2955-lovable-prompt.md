# Add case study: Stefano Losi Atelier — the .com we added, and a blind deboss that read too quiet

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, and once `publishedAt` is set it must appear in `/case-studies` and be picked up by the sitemap and llms.txt generators at build.

Content plus image rehosting only. Do not change any shared component, layout, validator or other study. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Soundtoys/Kismet: download each source, store `portfolio/case-studies/stefano-losi-atelier-reprint-blind-deboss-to-pms-2955/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `losi` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source | expected size |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203739_fcab7d7f-d209-4926-9462-e987f396e849.png | 2752×1536 |
| `client-photo` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/3c596924-8727-4ac8-93e3-15bf9eae82df.jpg | 1578×888 (JPEG source; store as `.png` like the others) |
| `artwork` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/42cce4ee-6f1c-498c-b55b-09710bb59de8.png | 3200×1500 |
| `blind-raking` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203941_54f1359a-185c-4664-9bc2-4d606f04a27e.png | 1856×2304 |
| `blind-flat` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204336_304cc47e-b922-4630-880e-10db8beba6af.png | 1856×2304 |
| `inked-back` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203739_ae9e97b2-117c-465e-b0d3-23a66c710ec5.png | 1856×2304 |
| `deboss-section` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203941_67eb2062-c8d0-4764-9014-41277c5d8526.png | 2752×1536 |
| `front-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203739_0d4bc004-a37f-4888-aa2b-d0b631cb9ce6.png | 1856×2304 |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203738_b11a1f85-8b06-4460-b735-0ffd698638fb.png | 2752×1536 |
| `studio-seed` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203941_0a32f509-c21d-41c1-9653-3fa87b6ff010.png | 1856×2304 |

Wells that are NOT the black plinth — measure them, they will be light:
- `client-photo` is the client's own phone photograph of the first run on a grey concrete surface (his email is blurred). Real photo, not a simulation.
- `artwork` is the client's own flat artwork, front and back, on a warm off-white board (email blurred).
- `deboss-section` is a flat diagram on warm off-white (#F4F0E8-ish).

Everything else sits on the house black plinth. `studio-seed` is rehosted for later Studio use only; do NOT place it in `sections`.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. A reprint story, told plainly:
// our prepress added ".com" to the client's Instagram handle (not in his
// artwork; it got through proof approval), and the blind deboss on the
// back read too quiet. Full reprint (RPP-2026-0305), back changed to
// PMS 2955 U letterpress + deboss. Shipped 2026-08-31.
// client-photo is the client's own photo of the first run (email blurred);
// artwork is his own flat file (email blurred). Every other image is a
// production simulation, not a photo of the reprint; captions say so.
// Swap real reprint photos in when we have them.
// Confirm Stefano Losi is happy to be shown before this goes live.
// Confirm with Austin: reprint ran at no charge (the discounted RPP
// invoice was cancelled 2026-08-09; RPP total is 0).
// No clientUrl: stefanolosi.com is still a holding page. Add it when live.
// PMS 2955 has no ink detail page; chips link to the blues family page.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `stefano-losi-atelier-reprint-blind-deboss-to-pms-2955`
- `title`: `Stefano Losi Atelier: a reprint for a mistake we made, and a blind deboss that read too quiet`
- `displayTitle`: `Four characters we shouldn't have added`
- `constraintLine`: `We added a .com to his Instagram handle, and the blind deboss on the back was too faint to read. So we reprinted the whole card.`
- `clientName`: `Stefano Losi Atelier`
- no `clientUrl` (see header comment)
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/stefano-losi-atelier-reprint-blind-deboss-to-pms-2955?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:reprint-blind-deboss-to-inked-letterpress`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero`
- `heroFit`: `"contain"` (landscape, two cards near the edges)
- `heroAlt`: `Two Stefano Losi Atelier card backs side by side on a black plinth: left, the S monogram, name and ROMA blind debossed into off-white cotton; right, the same impression letterpressed in navy PMS 2955 U. Production simulation.`
- `seoTitle`: `Stefano Losi Atelier Cards: Blind Deboss vs PMS 2955 Letterpress | Print Peppermint`
- `seoDescription`: `Why we reprinted Stefano Losi Atelier's 48pt cotton cards: a .com we added to his Instagram handle, and a blind deboss too faint to read, now PMS 2955 U.`
- `keywords`: `["blind deboss", "blind deboss vs letterpress", "letterpress deboss", "blind deboss hard to read", "48pt cotton business cards", "PMS 2955 U", "navy letterpress business cards", "business card reprint", "business card proof mistakes", "jewelry brand business cards"]`

### summary
`Stefano Losi, the New York sculptor and poet, ordered 48pt cotton letterpress cards for the launch of his jewellery line, Stefano Losi Atelier. Two things went wrong. We added a .com to his Instagram handle that wasn't in his artwork, and it got through the proof. And the blind deboss on the back read too quiet to see. We reprinted the whole card: the handle as he wrote it, and the back letterpressed in his brand navy, PANTONE 2955 U.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `We made a mistake on Stefano Losi's business cards. His Instagram handle is @stefanolosiroma. The cards said @stefanolosiroma.com. The .com wasn't in his artwork. It was added on our side, and it got through the proof he approved.`
   - `The back had a second problem. His monogram, name and ROMA were blind debossed into 48pt cotton, the impression came out lighter than he had been led to expect, and the thinnest letters were too quiet to see. We reprinted the whole card, with the handle as he wrote it and the back letterpressed in his brand navy, PANTONE 2955 U.`

2. `prose` heading `The client`:
   - `Stefano Losi is an Italian sculptor and poet, born on Lake Como and working in New York. For more than thirty years he has made work in bronze, steel, glass and stone, shown across Europe and the United States. In June 2026 he introduced the first pieces of Stefano Losi Atelier, a sculptural jewellery line that grows out of the same language as the sculpture.`
   - `The card was for that launch. STEFANO LOSI and FOUNDER on the front, with a website, an email and an Instagram handle along the bottom. On the back, a tall S monogram, his name and ROMA. All of it in one dark navy that his brand team chose for everything that follows, from letterhead to boxes.`

3. `image` — `artwork`, alt `Stefano Losi's own flat artwork for the card: STEFANO LOSI and FOUNDER over a contact line ending @stefanolosiroma on the front, and an S monogram over STEFANO LOSI and ROMA on the back, in dark navy on white. Email blurred.`, caption `His artwork as uploaded. The handle ends @stefanolosiroma. No .com.`

4. `decision` n 1

5. `prose` heading `What arrived`:
   - `The first run reached him in late July. He loved the paper, and said so on the call and in writing: the stock was beautiful and the colour right.`
   - `Then three things. The handle on the front carried a .com. The blind deboss on the back was much lighter than he expected, and ROMA was almost impossible to read. And some letters on the front sat deeper in the cotton than others.`
   - `He asked, politely, for a reprint, with one change: the back letterpressed in PMS 2955 U instead of blind.`

6. `image` — `client-photo`, alt `Stefano Losi's own photo of the first run on a concrete surface: the navy letterpress front with the contact line ending @stefanolosiroma.com, and the blind debossed back where ROMA is barely visible. Email blurred.`, caption `His photo of the first run. The .com on the front, and ROMA almost gone on the back.`

7. `decision` n 2

8. `prose` heading `How a .com gets onto a card`:
   - `His uploaded file is clear: stefanolosi.com, his email, then @stefanolosiroma. Somewhere in prepress the handle picked up a .com. Next to a web address and an email address it looks like it belongs, which is exactly why nobody caught it on the proof.`
   - `Stefano was quick to take his share. He had approved the proof, and said he should have read it more closely. Austin's answer on the call was that the proof exists to catch mistakes like this one, but that nobody on our team, and no automated step, should ever add anything to a client's artwork that wasn't in it. That one is ours.`
   - `He also gave the context straight. The studio runs 250 to 300 projects a month, files arrive in every state, and designers move fast. It is a human process. That explains how it happened. It doesn't change who owns it.`

9. `decision` n 3

10. `swap` index 1

11. `prose` heading `Why a blind deboss reads quiet`:
    - `A blind deboss uses no ink. The die presses the shape into the sheet and the paper stays one colour, so the only thing that draws the shape is shadow: a low light catches one wall of the impression and the opposite wall falls dark.`
    - `That works for broad shapes. His S monogram is a solid slab, and in his own photo it reads. The name is set in a fine, high-contrast serif with hairline strokes, and ROMA is small and widely spaced. A hairline has almost no wall, so it throws almost no shadow. On soft off-white cotton, under the flat light of a table or a shop counter, those letters sink into the fibre.`
    - `Austin agreed on the call: too subtle. Part of that is on us. Stefano had asked before ordering whether his fine lettering would stay visible as a blind deboss, and the first run's impression was shallower than it should have been. We should have flagged the risk with his thinnest letters then. A deeper bite helps, but a hairline still throws little shadow in flat light. When a blind back has to be read, the fix is width or colour. His lettering wasn't going to change, so the colour went in.`

12. `image` — `deboss-section`, alt `Flat cross-section diagram of a card: a wide and a narrow impression under low raking light. Blind, the wide one casts a clear shadow and the narrow one only a sliver; with navy ink on their floors, both read. Production simulation.`, caption `Wide strokes throw a shadow, thin ones barely do. Ink needs none. Production simulation.`

13. `swap` index 0

14. `decision` n 4
15. `decision` n 5
16. `decision` n 6

17. `image` — `front-macro`, alt `Close view of the Stefano Losi Atelier card front: STEFANO LOSI and FOUNDER letterpressed in navy PMS 2955 U into off-white 48pt cotton under raking light. Production simulation.`, caption `The front: one navy, pressed into thick cotton. Production simulation.`

18. `image` — `thickness`, alt `A stack of off-white 48pt cotton business cards seen edge-on at plinth level, each card about 1.2 mm thick, bare fibrous edges. Production simulation.`, caption `48pt cotton, about 1.2 mm a card, bare edges. Production simulation.`

19. `decision` n 7

20. `prose` heading `Making it right`:
    - `Austin had a designer make a new digital proof the same day: the handle back to @stefanolosiroma, and the back set in PMS 2955 U. Stefano promised to read it carefully this time, and he did. He wrote back to check that the words blind deboss on the proof meant the pressed finish, with the back still printed in navy. It did, and we confirmed it in writing.`
    - `The reprint ran at no charge, as our first reply to his complaint had promised.`
    - `Austin put the goal in one line on the call: he wanted Stefano proud to hand the cards out, not embarrassed by them.`

21. `prose` heading `About the photographs`:
    - `The photograph of the first run is Stefano's own, with his email blurred. Every other photograph on this page is a production simulation of the cards as specified, made to show how a blind deboss and an inked one behave under the same light. They are not photographs of the finished reprint; those replace them when we have them.`

22. `prose` heading `Where it stands`:
    - `The reprint shipped on 31 August 2026: 250 cards on 48pt cotton, a navy letterpress front with the handle as he wrote it, and the back letterpressed in PMS 2955 U with a deboss, from new plates for both sides.`
    - `PMS 2955 U is now the navy for what comes next at Stefano Losi Atelier: letterhead, stationery and boxes.`

### decisions
Every `label` and `chose` below is already clear of the ledger-filter words (render/rendered/rendering, reference, model, prompt, constraint, ai, kive, pinterest, exercise method). Don't reword them into those terms. Every `chose` is under 140 characters.

1. label `Own it and reprint everything`
   - wanted: `Cards Stefano could hand out with pride at the launch of his jewellery line.`
   - constraint: `One error sat in the contact line on the front. The back needed a different process. A partial fix would still leave a card he didn't want.`
   - chose: `A full reprint of both sides on new plates, after a fresh digital proof he checked line by line.`
   - faqQuestion: `What happens when a printer makes a mistake on your business cards?`
2. label `Print only what the client sent`
   - wanted: `His Instagram handle exactly as he set it: @stefanolosiroma.`
   - constraint: `A .com was added on our side before proofing. Next to a website and an email it looked plausible, so it got past the proof.`
   - chose: `Take every character back to his uploaded file. Nothing goes onto client artwork unless the client asked for it.`
   - faqQuestion: `If I approved the proof, who is responsible for an error on it?`
3. label `Judge a blind deboss by its thinnest stroke`
   - wanted: `The monogram, his name and ROMA pressed blind into the back, with no ink.`
   - constraint: `A blind impression is seen only through the shadow on its walls. Hairline serifs and small spaced capitals have almost no wall to cast one.`
   - chose: `The broad monogram read. The name read faintly. ROMA all but vanished, so the blind back had to change.`
   - faqQuestion: `Why is my blind deboss hard to read?`
4. label `Put the navy in the bite`
   - wanted: `A back as clear as the front, without losing the pressed feel.`
   - constraint: `A deeper bite helps, but hairlines still throw little shadow in flat light. Colour reads in any light.`
   - chose: `Letterpress the back in PMS 2955 U with a deboss. The impression stays, and ROMA reads across a table.`
   - faqQuestion: `How do you make a debossed logo easier to read?`
5. label `Match the Pantone, not the hex`
   - wanted: `His exact dark navy, which he first sent as a hex and CMYK value.`
   - constraint: `A hex or CMYK value has no single Pantone twin. The first letterpress proof named PMS 289 U as nearest; his brand navy is PMS 2955 U.`
   - chose: `Proof and print in PMS 2955 U, the same ink his letterhead, stationery and boxes will use.`
   - faqQuestion: `Should I give my printer a Pantone number or a hex code?`
6. label `48pt cotton, one navy ink`
   - wanted: `The most elegant of the four versions he priced: flat navy, copper foil, navy letterpress, or a navy-inked deboss.`
   - constraint: `Copper foil would replace the brand navy entirely. Flat print on 32pt cotton loses the pressed feel he was after.`
   - chose: `48pt cotton letterpressed in navy. It keeps the brand colour and has the thick, pressed feel of an atelier card.`
   - faqQuestion: `Is 48pt cotton worth it for letterpress business cards?`
7. label `Read the words on the proof too`
   - wanted: `Certainty that the reprinted back would be inked.`
   - constraint: `The reprint proof still carried the words blind deboss from the first order, beside artwork showing navy.`
   - chose: `He asked before approving, and we confirmed in writing: PMS 2955 U with a deboss, not a blind one.`
   - faqQuestion: `What should I check on a business card proof?`

### swaps
0. `givenImage`: `blind-raking`, `printedImage`: `inked-back`, `givenLabel`: `First run — blind deboss`, `printedLabel`: `Reprint — PMS 2955 U in the impression`, `why`: `The same impression, with and without ink. Blind, the thin letters need a low light to exist at all. With navy laid into the floor of each stroke, every letter reads, and the bite is still there under a fingertip.`
1. `givenImage`: `blind-raking`, `printedImage`: `blind-flat`, `givenLabel`: `Blind deboss, raking light`, `printedLabel`: `Blind deboss, flat light`, `why`: `A blind deboss is a lighting effect. Rake a lamp across it and the shape appears. Under the flat light most cards are handed over in, the thin strokes go first.`

(Every swap image is a production simulation; the page's "About the photographs" prose says so.)

### specItems
```
"3.5 × 2 in, square corners, 250 cards",
"48pt 100% cotton, off-white, about 1.2 mm",
"Front: PMS 2955 U letterpress, one ink",
"First run back: blind deboss, monogram, name and ROMA",
"Reprint back: PMS 2955 U letterpress with deboss",
"Instagram handle restored to @stefanolosiroma",
"No edge colour",
"Full reprint, both sides, new plates, fresh digital proof",
"Brand navy PMS 2955 U, carried to letterhead, stationery and boxes"
```

### materials (all verified against the registries; tell me if any don't resolve)
- `paperIds`: `["cotton_48pt", "cotton_32pt"]`
- `foilIds`: `[]`
- `inkIds`: `["pms_2955_c", "pms_2955_u"]`
- `techniqueIds`: `["letterpress", "deboss", "blind-deboss", "one-color", "spot-color"]`
- `studioRecipe`: `{ product: "business-cards", paperId: "cotton_48pt", inkIds: ["pms_2955_u"], techniqueIds: ["letterpress", "deboss"] }`

### faq
1. q `Why is my blind deboss hard to read?` a `A blind deboss has no ink, so you only see it where light throws a shadow along the walls of the impression. Broad shapes read well. Thin strokes and small, widely spaced letters barely cast a shadow, and under flat room light they can almost disappear.`
2. q `How do you make a blind deboss more visible?` a `Give it width, or give it colour. Bold shapes read better blind than hairlines. If the lettering has to stay fine, print ink into the impression as a letterpress deboss, so colour does the work shadow can't. For Stefano Losi Atelier we kept the deboss and inked it in PMS 2955 U.`
3. q `What is the difference between a blind deboss and letterpress?` a `Both press the paper down. Letterpress carries ink into the impression; a blind deboss uses none, so it reads only by touch and shadow. On thick cotton, letterpress gives you colour and bite together.`
4. q `Should I give my printer a Pantone number or a hex code?` a `A Pantone number, if your brand has one. Hex and CMYK values sit near more than one Pantone ink, so a printer converting them has to pick the closest. Stefano Losi's hex led our first proof to PMS 289 U. His brand navy was PMS 2955 U.`
5. q `If I approved the proof, who pays for a mistake on it?` a `Approving a proof matters, and it is a shared check. But if the printer put the error there, the printer owns it. The .com on Stefano Losi's handle came from our side, so we reprinted the whole card.`
6. q `What should I check on a business card proof?` a `Every character of your contact line against your own file: handles, emails and web addresses, where an extra .com or a dropped letter is easy to miss. Then the ink by Pantone number, and the process named for each side, so a word like blind means what you think it means.`
7. q `How thick is a 48pt business card?` a `About 1.2 mm, three times a 16pt card. It is the heaviest cotton card in our range, and soft enough to take a deep letterpress impression.`

`isConcept`: leave unset. This is a real client and a real order.

## 3. After the edit
- Run the case-study validator / vitest (`src/__tests__/case-studies.test.ts`) / build and the asset-host check, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/stefano-losi-atelier-reprint-blind-deboss-to-pms-2955?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the ten rehosted roles and their measured aspect/well (flag the three light wells), and any id that did not resolve. Do not publish.
