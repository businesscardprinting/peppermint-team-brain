# Add case study: Sarrah Sayami — a wedding suite drafted as a picture, rebuilt for matte gold foil

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and same mechanism as Soundtoys/Kismet: download each source, store `portfolio/case-studies/sarrah-sayami-wedding-suite-foil-rebuild/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `sayami` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source |
|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203954_9bc6d527-b3f3-40ce-aef4-cccfc5768473.png |
| `raster-vector` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_567fa55e-064c-49a0-8606-515de811f9a1.png |
| `glass-hairline` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204630_458a715f-3320-47f0-a483-afde435334a5.png |
| `glass-rebuilt` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203954_310d2e42-2f24-419d-ba69-975452cbb942.png |
| `rsvp-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_72e01031-780c-45c9-90c6-3c3d5973f945.png |
| `palette` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_35ebe5d3-3ec3-4bf6-9cb9-836315a4897e.png |
| `stair-step` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_ecd3cf81-9611-49fb-a2c1-7998ed5a4956.png |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203954_eaa23eba-add3-4dbf-934d-66a9970028af.png |
| `liner` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_e22b76b2-eb00-4073-8205-22bf3a21305e.png |
| `envelope-blank` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203756_d3c1abf5-fcf9-4c1d-b84e-18b9c3e68e42.png |

Not on the black plinth: `raster-vector` and `envelope-blank` are flat diagrams on a warm off-white page (#F4F0E8), so their wells will measure light. Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. Pre-production: the quote is open
// and nothing has been printed. Every photograph is a production simulation
// made before any die exists, and the captions and prose say so. The
// simulations deliberately carry none of the couple's names, date or venue.
// Confirm Sarrah Sayami is happy to be shown before this goes live. Keep the
// couple (her sister and fiancé) unnamed.
// No clientUrl: a private commission for a family wedding.
// Twilight and Olive (Stationery Works sample names) have no registry row,
// so only Colorplan Claret is tagged. The matte gold is tagged as CHENHUI
// Matte Gold; the final gold is chosen with the client at proof.
// Sarrah's own draft board is not shown yet (held for her consent).
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `sarrah-sayami-wedding-suite-foil-rebuild`
- `title`: `Sarrah Sayami: a wedding suite drafted as a picture, rebuilt for matte gold foil`
- `displayTitle`: `It looked finished on screen`
- `constraintLine`: `A wedding suite that looked finished on screen, drawn as a picture that no foil die can be cut from.`
- `clientName`: `Sarrah Sayami`
- no `clientUrl`
- `productFamily`: `wedding-invitations`
- `publishedAt`: `null` (draft; reachable at `/case-studies/sarrah-sayami-wedding-suite-foil-rebuild?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:wedding-suite-image-draft-to-foil`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.sayami.hero`)
- `heroFit`: `"contain"` (landscape hero with cards near the right edge)
- `heroAlt`: `A three-piece wedding suite lying stepped on a black plinth: a midnight navy invitation, an olive details card and a claret RSVP card with RSVP in matte gold foil, beside an open navy envelope lined with a leopard in palm leaves. Production simulation, before press.`
- `seoTitle`: `Wedding Invitations From an AI Draft: Vector Rebuild for Foil | Print Peppermint`
- `seoDescription`: `How we took an image-generated wedding suite to press: a vector rebuild for matte gold foil, dyed Colorplan papers, 32pt invites and a QR code sized to scan.`
- `keywords`: `["AI wedding invitation printing", "vector artwork for foil stamping", "matte gold foil wedding invitations", "Colorplan wedding invitations", "32pt wedding invitations", "wedding suite card sizes", "QR code RSVP card", "custom lined envelopes", "variable envelope addressing"]`

### summary
`Sarrah Sayami was planning her sister's wedding and arrived with the whole suite already designed: an invitation, a details card, an RSVP card with a QR code, and a navy envelope with a jungle-print liner, all drafted with an image tool. It looked finished. But a picture has no paths, and foil stamping is cut from paths. We specced 125 suites on dyed navy, olive and claret papers in matte gold foil, and priced a designer's rebuild of every piece before anything goes near a press.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Image tools can now draft a wedding suite that looks printed: the type, the gold, the paper texture, even the shadow under the envelope flap. What they produce is still a picture. A grid of coloured squares, with no edges a machine can follow.`
   - `Foil stamping needs edges. The gold is pressed on by a heated metal die, and the die is cut from the outlines in the artwork, so every letter and every line has to exist as a path. This is a suite that looked finished and still had to be redrawn, and the choices made to keep the cost in check.`

2. `prose` heading `The client`:
   - `Sarrah Sayami produces television for a living. Her sister asked her to take the stationery off her plate. Sarrah built the look herself, in two long hours of instructions to an image tool, and met local suppliers to choose paper in person. By her own account, she has expensive taste.`
   - `She emailed the draft while we were on the call. Four pieces: a 5 × 7 invitation on navy, a details card on olive with a cocktail glass drawn in gold, a burgundy RSVP card with a QR code, and a navy envelope lined with a leopard hiding in palm leaves. Every gold element was meant to be foil. Menus, a program, a seating chart and a welcome sign might follow.`

3. `image` — `palette`, alt `Three blank cards fanned on a black plinth, midnight navy, olive and claret dyed paper, each with a thin matte gold foil border. Production simulation.`, caption `Three dyed papers and one matte gold. Production simulation.`

4. `decision` n 1
5. `image` — `raster-vector`, alt `Diagram: the same curve of a glass rim drawn twice. Left, enlarged into blurry square pixels with stepped edges. Right, a clean vector outline with anchor points and handles. Production simulation diagram.`, caption `Left, an image file. Right, what a foil die is cut from. Production simulation.`
6. `prose` heading `Why a picture can't be foil stamped`:
   - `A vector file describes shapes as paths: this curve, this corner, this line exactly this wide. The die maker cuts along those paths. An image file only describes squares of colour, and at the edge of every gold line the squares fade from gold to navy through a few in-between shades. There is no edge to cut along.`
   - `On the call Austin put it plainly: the tools aren't yet at the point where they can output vector, scalable files. The draft still saves a lot of time, because the typography, spacing and palette are already decided. But a designer redraws every piece so the die maker has something to cut. Some of that work is assisted; a person manages every file.`
   - `The liner is the exception. It is a picture to begin with, printed in full colour, so it can print from a high-resolution image file. Only the gold has to be rebuilt.`
7. `decision` n 2
8. `swap` index 0
9. `decision` n 3
10. `image` — `rsvp-macro`, alt `Close view of a claret RSVP card under low raking light: RSVP in tall thin capitals and a thin rule with a small diamond, in satin matte gold foil pressed slightly into the felt paper. Production simulation.`, caption `Matte gold on Claret: a satin sheen, not a mirror. Production simulation.`
11. `decision` n 4
12. `prose` heading `One gold across three colours`:
   - `Foil is opaque, so gold sits on navy, olive and burgundy with the same brightness it has on white. Ink can't do that on a dark sheet. A matte gold reads as satin rather than chrome, which suits deep dyed papers and the draft's thin, tall lettering.`
   - `Sarrah cared less about matching the exact sample names than about the suite feeling like her draft in the hand. So we pick the paper and foil pairings ourselves, send photographs and video of the golds, and confirm the final gold with her at proof.`
13. `decision` n 5
14. `image` — `thickness`, alt `Three cards seen edge-on at plinth level: a navy invitation made of two sheets pressed together with a faint seam, and thinner single sheets of olive and claret stepped on top. Production simulation.`, caption `Two navy sheets make the 32pt invitation; the others are one. Production simulation.`
15. `decision` n 6
16. `image` — `stair-step`, alt `Overhead view of three blank card backs stacked from one corner: a navy 5 × 7, an olive 4 × 6 and a claret 3 × 5, each an inch smaller. Production simulation.`, caption `5 × 7, 4 × 6, 3 × 5: an inch down each time. Production simulation.`
17. `decision` n 7
18. `decision` n 8
19. `image` — `liner`, alt `An open midnight navy envelope on a black stone plinth, its pointed flap lined with a full-colour print of palm and banana leaves and a leopard. Production simulation.`, caption `The liner is printed in full colour, then cut and glued in. Production simulation.`
20. `image` — `envelope-blank`, alt `Diagram: an envelope's flat die-cut blank with dashed fold lines and glue strips, the separate liner blank, and the folded envelope with the liner inside, joined by arrows. Production simulation diagram.`, caption `Cut, score, fold, glue, then line it. Every step is per piece. Production simulation.`
21. `prose` heading `Why the envelope costs what it does`:
   - `People are surprised by how much of a wedding budget a custom envelope takes. Unfolded, it is the biggest sheet in the suite. It has to be die cut, scored, folded and glued, then a second printed sheet is cut to shape and set inside the flap, and only then is each guest's address added.`
   - `That is why we told Sarrah before the quote landed: don't be shocked. If the total needs to come down, the cards carry the design. A ready-made dark blue envelope from an envelope specialist, perhaps with one of their stock liners, keeps the personality of the suite for less.`
22. `prose` heading `Later pieces`:
   - `Menus, a program, a seating chart and a welcome sign can all carry the same typefaces and colours. Large-format printing is a different set of materials and methods, though, and large-format foil is a different animal from a 5 × 7 card. Those get specced on their own once the suite is settled.`
23. `prose` heading `About the images`:
   - `A screen shows matte gold, mirror gold and gold ink as the same colour, and it shows a picture of a suite as if it were already printable. Nothing here has been printed yet.`
   - `So for this page we built production simulations of the papers, the gold and what foil can and can't hold, without the couple's names or details. Every photograph on this page is a production simulation made before any die exists; real photographs replace them if the suite runs.`
24. `prose` heading `Where it stands`:
   - `We sent the quote the day after the call: 125 complete suites with matte gold foil dies, a four-colour liner and a digital proof, and the designer's rebuild of all four pieces as a separate one-time line. The envelope addresses are set for variable foil.`
   - `It came in above the budget range Sarrah booked the call with, and in August we asked her plainly how far over it was. The quote is still open. If the numbers need to move, the envelope is the first place to look. The cards and the rebuild are what we would keep.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops (including the standalone word "ai"). They're written that way below.

1. label `Rebuild every piece as vector`
   - wanted: `Print the suite exactly as drafted, with every gold element in foil.`
   - constraint: `The draft was image-generated. Raster art has no paths, and a foil die can only be cut from paths.`
   - chose: `A designer redraws all four pieces as vector, true to the draft, priced as a one-time line in the quote.`
   - faqQuestion: `Can you print a wedding invitation designed with an AI image tool?`
2. label `Thicken the hairlines before the die is cut`
   - wanted: `The cocktail glass on the details card as delicate as it looks on screen.`
   - constraint: `Foil holds fine detail, but the thinnest strokes can break up or fill in, and each card would come out slightly different.`
   - chose: `The designer keeps the glass, cherry and frond, and gives the finest strokes enough weight to stamp the same on every card.`
   - faqQuestion: `How fine can a line be in foil stamping?`
3. label `Foil on all three cards`
   - wanted: `Sarrah offered to print the RSVP in gold ink instead, since it is the least important piece.`
   - constraint: `One card in ink stops looking like part of the suite, and with the gold already on press, switching saves little.`
   - chose: `Matte gold foil on the invitation, details and RSVP cards. One gold, one family.`
   - faqQuestion: `Is it cheaper to print the RSVP card in gold ink instead of foil?`
4. label `Keep the QR code out of the foil`
   - wanted: `A QR code on the RSVP card that takes guests to the wedding website, in the same gold as the rest.`
   - constraint: `Foil is less precise than ink. Small squares can fill in or break from card to card, and a shiny code is harder for a phone to read.`
   - chose: `We recommend the code in flat ink, sized up at proof. The gold stays on the lettering and the ornament.`
   - faqQuestion: `Can you foil stamp a QR code on a wedding RSVP card?`
5. label `Dyed paper, not a printed colour`
   - wanted: `Navy, olive and burgundy grounds that feel like the samples Sarrah chose in person.`
   - constraint: `A colour printed onto white card shows white at every cut edge and dulls the feel of the sheet.`
   - chose: `Dyed-through stocks matched to her Twilight, Olive and Claret samples, with the final papers confirmed at proof.`
   - faqQuestion: `What paper is best for coloured wedding invitations with gold foil?`
6. label `32pt for the invitation, 16pt behind it`
   - wanted: `A dense invitation that feels expensive, without feeling like cardboard.`
   - constraint: `48pt triple-thick costs more and can tip into board. Single-ply 16pt is too light for the main piece.`
   - chose: `Double-thick 32pt navy for the invitation, about 0.76 mm, as stiff as a bank card. Details and RSVP stay 16pt.`
   - faqQuestion: `What thickness should a wedding invitation be?`
7. label `Step the sizes down an inch`
   - wanted: `An RSVP card about the size of a business card, and a details card smaller than the invitation.`
   - constraint: `A US business card is 2 × 3.5 in, smaller than the RSVP in the draft, and the details card carries the most information.`
   - chose: `A 5 × 7 invitation, 4 × 6 details card and 3 × 5 RSVP. The pieces nest, and all three are blank on the back.`
   - faqQuestion: `What sizes should the cards in a wedding invitation suite be?`
8. label `Save on the envelope, if anywhere`
   - wanted: `A custom navy envelope with the printed jungle liner, every guest's address already on it, and the couple's monogram on the invitation back.`
   - constraint: `The lined envelope is the biggest sheet and the most steps in the suite. A foiled back would add a new die and a second pass.`
   - chose: `The monogram went. The envelope is quoted in full with foiled addresses; if the total runs high, buy ready-made envelopes.`
   - faqQuestion: `Why are custom lined wedding envelopes so expensive?`

### swaps
0. `givenImage`: `glass-hairline`, `printedImage`: `glass-rebuilt`, `givenLabel`: `Drawn too fine — the foil breaks and fills in`, `printedLabel`: `Rebuilt — every line thick enough to stamp`, `why`: `Foil transfers cleanly down to a minimum line weight. Below it, hairlines break into dashes and crossing lines bridge into blobs, and no two cards match. The rebuild keeps the glass, the cherry and the frond, and gives each stroke the weight to print the same on card one and card 125. Both are production simulations.`

### specItems
```
"125 suites for about 230 guests",
"Invitation: 5 × 7 in, double-thick 32pt dyed navy (to match her Twilight sample), matte gold foil, one side",
"Details card: 4 × 6 in, 16pt dyed olive, matte gold foil, one side",
"RSVP card: 3 × 5 in, 16pt Colorplan Claret, matte gold foil, one side",
"QR code: flat ink recommended, sized up at proof",
"All cards blank on the back; monogram dropped",
"Custom navy envelope, about 5.25 × 7.25 in, matching dyed paper",
"Full-colour process liner, die cut and inserted",
"Guest addresses in variable foil",
"Designer rebuild of all four pieces from image-generated drafts",
"Matte gold chosen against each paper at proof",
"Digital proof before press"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["colorplan_claret"]`
- `foilIds`: `["chenhui-chenhui-matte-matte-gold"]`
- `inkIds`: `[]`
- `techniqueIds`: `["foil", "foil-gold", "foil-matte-gold", "duplex", "envelope-liner", "die-cut", "folding"]`
- `studioRecipe`: `{ product: "wedding-invitations", paperId: "colorplan_claret", foilIds: ["chenhui-chenhui-matte-matte-gold"], techniqueIds: ["foil-matte-gold", "envelope-liner"] }`

### faq
1. q `Can I print a wedding invitation I designed with an AI image tool?` a `Yes, but not straight from the image if it uses foil, letterpress or embossing. Those processes need vector artwork, because the die or plate is cut from outlines, and an image-generated draft is only pixels. A designer rebuilds it as vector, keeping the layout, type and colours. Full-colour pieces like an envelope liner can print from a high-resolution image.`
2. q `Can you foil stamp a QR code?` a `It is risky. Foil is less precise than ink, so small squares can fill in or break, and the metallic surface is harder for phones to read. We print QR codes flat in ink, large enough to scan every time, and keep the foil for type and ornament.`
3. q `What thickness should a wedding invitation be?` a `32pt, about 0.76 mm, is where most of our wedding invitations land. It is stiff like a bank card and has weight in the hand without feeling like board. It is made from two 16pt sheets pressed together. 48pt triple-thick is available but costs more, and single-ply 16pt suits the smaller cards.`
4. q `What sizes should the cards in a wedding suite be?` a `There is no single right answer, but stepping down an inch at a time works well: a 5 × 7 invitation, a 4 × 6 details card and a 3 × 5 RSVP. The pieces nest in the envelope and the details card keeps enough room for the most information.`
5. q `Does gold foil work on dark coloured paper?` a `Yes. Foil is opaque, so it keeps its brightness on navy, olive or burgundy where gold ink would sink into the sheet. Matte gold reads as satin rather than mirror, which suits deep dyed papers. We confirm the exact gold against each paper at proof.`
6. q `Why do custom lined envelopes cost so much?` a `Unfolded, the envelope is the largest sheet in the suite, and every one is die cut, scored, folded and glued, with a second printed sheet cut and inserted as the liner before it is addressed. If the budget is tight, ready-made envelopes save the most while the printed cards keep the design.`
7. q `Can wedding envelopes be addressed to each guest?` a `Yes. Variable addressing puts a different name and address on each envelope, by foil, by digital white toner or by hand, depending on the envelope colour and the look. For this suite we quoted the addresses in variable foil to match the cards.`

`isConcept`: leave unset. This is a real client and a live quote.

## 3. After the edit
- Run `src/__tests__/case-studies.test.ts` (vitest) and the build, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/sarrah-sayami-wedding-suite-foil-rebuild?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the ten rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
