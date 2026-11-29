# Add case study: Azurium — from raised clear gloss to raised silver foil, in time for the conference

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Append it after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, and once `publishedAt` is set it must appear in `/case-studies` and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Kismet: download each source, store `portfolio/case-studies/azurium-raised-silver-foil-soft-touch/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add an `azurium` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source |
|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204656_7e822e06-2987-47db-b3ed-d7bdf96b7b2c.png |
| `artwork-first-vs-final` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/7587df56-ec77-4d47-8416-dad7480f7a3f.png |
| `first-run-card` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204253_4ebacc13-2239-49f7-9bab-467672094b6b.png |
| `final-card` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_6d924f71-9cc9-4512-a357-b20c426ed902.png |
| `uv-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_e74775d2-faee-4939-b1d2-f057fc58390c.png |
| `foil-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_847bde60-a01d-4e3f-b184-e7ff7877fb10.png |
| `gold-silver` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_1c9a87eb-0f51-46cb-9259-81ac985a6776.png |
| `edges` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204656_fb1abfd3-90bf-4afe-af96-cb2e4025c453.png |
| `dyed-paper-option` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_a64ec844-e06e-4173-90a5-aa89ff33e834.png |
| `print-test` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203905_2cd6c7fc-568d-47a6-90b2-01be240f88a1.png |
| `studio-seed` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203904_8fa3c717-e149-453c-a818-3adcb8cbc462.png |

- `artwork-first-vs-final` is the client's own flat artwork (first-run logo side on white beside the final logo side on green), on a light warm-grey board, NOT the black plinth. Its well will measure light. Everything else sits on the house black plinth.
- `studio-seed` is a mark-free material shot (blank green soft-touch card, one raised silver foil ring). Rehost it and add it to the `azurium` renders block, but do NOT place it in `sections`. It is held for the case-study → Studio image-seed plumbing.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. The cards were printed and
// shipped (July 2026), but we have no photographs of them: every plinth
// image is a production simulation, and the captions and prose say so.
// artwork-first-vs-final is the client's own flat artwork (logo sides
// only, no contact details).
// Confirm Giang Hoang and the Azurium founders are happy to be shown
// before this goes live.
// HELD: the stock is 20pt soft-touch and the registry only has 16pt and
// 32pt soft-touch rows, so no paperId is tagged. Raised digital foil is
// not a hot-foil roll, so no CHENHUI foilId is tagged. Both stay in
// specItems and prose. The brand green is a CMYK build, not a PMS ink.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `azurium-raised-silver-foil-soft-touch`
- `title`: `Azurium: from raised clear gloss to raised silver foil, in time for the conference`
- `displayTitle`: `The second set, in silver`
- `constraintLine`: `The sample pack arrived after the first set went to press. The conference was nineteen days away.`
- `clientName`: `Azurium`
- `clientUrl`: `https://www.azurium.io/`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/azurium-raised-silver-foil-soft-touch?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:founders-card-raised-foil-upgrade`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero`
- `heroFit`: `"contain"` (landscape hero, the leaning card sits near the right edge)
- `heroAlt`: `Azurium business cards in deep bottle-green soft-touch, the AZURIUM wordmark in raised silver foil, one card leaning against a stack on a black plinth. Production simulation, before press.`
- `seoTitle`: `Azurium Business Cards: Raised Silver Foil on Soft-Touch | Print Peppermint`
- `seoDescription`: `Azurium's founders' cards went from raised clear spot UV on white to raised silver foil on brand green, 20pt soft-touch, shipped 11 days before a conference.`
- `keywords`: `["raised foil business cards", "raised silver foil", "raised spot uv vs raised foil", "soft touch business cards", "dark green business cards", "founder business cards", "fast turnaround foil business cards", "digital foil no die", "business card font size"]`

### summary
`Azurium is a finance firm run by three co-founders across New York, Boston and Saigon. Their designer, Giang Hoang, ordered founders' cards in raised clear spot UV on white soft-touch and printed one name first. Then our sample pack arrived and showed her raised foil. With a conference on July 21, we moved all three founders' sets to raised silver foil on a solid brand-green background, 100 cards per founder, and the cards shipped eleven days before the event.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `The first Azurium cards were fine. Clean white soft-touch, the wordmark in the brand's dark green, raised clear gloss on top. The designer's word for them was fine, and she meant it. They just weren't the card she had in mind for three founders.`
   - `The card she had in mind turned up in our sample pack after the first set had gone to press. So the job became an upgrade on a deadline: the look from the sample pack, on the brand colour, in the founders' hands before a conference.`

2. `prose` heading `The client`:
   - `Azurium is led by three finance operators, Jason Aroesty, Anurag Kakar and Hieu Le, whose backgrounds include Siemens, Oliver Wyman and McKinsey. The firm does bookkeeping and CFO support for growing companies, from New York, Boston and Saigon.`
   - `Giang Hoang designs for the company. She is a designer, but not one who prints often, and this was her first order with us: three names, the brand's deep green, and a brief that came down to one word. The founders wanted the card to look expensive.`

3. `image` — `artwork-first-vs-final`, alt `Azurium's own flat artwork for the logo side of the card, twice: on the left the first run, AZURIUM in deep green on white above the line New York, Boston, Saigon; on the right the final version, AZURIUM in silver on a solid deep green field`, caption `The designer's own files, logo side. First run on the left, the upgrade on the right.`

4. `prose` heading `The first run`:
   - `The first order was three sets of 250 on our 20pt soft-touch, full colour both sides, with raised clear spot UV on the dark green elements. It did not go smoothly, and it is worth saying where.`
   - `Our first proof called her dark green black. On a screen, a green that deep reads as black, and the thread spent two days sorting out which colour the gloss belonged on. She also asked more than once whether the contact type was big enough. Our proofers told her it looked small and offered to take it from 7pt to 9pt. She set it at 8.5pt herself.`
   - `Then she asked to see a printed card before the full run, or failing that, to start with one set. We printed one founder's set and held the other two. When she asked for a photo of it before it shipped, we had to say no: our quick-turn line runs a high volume and can't photograph finished cards. So the other two waited until she had the first in her hand.`

5. `decision` n 2

6. `prose` heading `Then the sample pack arrived`:
   - `The sample pack reached her after the first set was already in production. One card in it stopped her: raised foil on soft-touch. She booked a call and held it up to the camera. Could the two sets we hadn't printed be made like this instead, and could the first set be forgiven?`
   - `Austin's answer on timing was yes, because of how that card is made. There are two ways to put metal on a card. Traditional hot foil stamping needs a metal die cut for the design first. The card she was holding came off a digital foiler, which lays raised foil inline with no die at all. Those turn around much faster: they usually ship about four days after the proof is approved and paid.`

7. `decision` n 1
8. `swap` index 0

9. `prose` heading `Raised gloss and raised foil`:
   - `Both finishes sit on top of the card. Neither is pressed in. Raised spot UV is a clear coat built up thick over the printed colour, so the green shows through a glassy dome. Raised foil is built up the same way, then capped with metal, so the letters stop being green and become silver.`
   - `On the first run, the gloss carried the wordmark on white. On the upgrade, the foil carries it on green. The colour moves from the letters to the field, and the letters become light.`

10. `swap` index 1
11. `decision` n 3
12. `decision` n 4
13. `decision` n 5
14. `decision` n 6
15. `image` — `gold-silver`, alt `Two deep green Azurium cards side by side under one light, the AZURIUM wordmark in raised gold foil on the left and raised silver foil on the right. Production simulation.`, caption `Gold on the call, silver the next day. Production simulation.`
16. `decision` n 7

17. `prose` heading `What she told us`:
   - `On the call Giang said something we should hear more often. She had hoped our designers would look at her layout with professional eyes and tell her if the type was big enough, if things were centred, if the spacing between New York, Boston and Saigon was even. On paper the type came out a touch too big for her taste, and the city line wasn't quite right. On screen she couldn't see it.`
   - `Austin's answer was honest about how proofing works here. We ship several hundred projects a month. The proofing team is trained to catch what will fail: files that can't be made, finishes that won't hold, anything obviously wrong. They are not always the best source for a taste call, and they shouldn't be the last word on one.`
   - `If you want that opinion, ask for it by name. Book a call, or write "please have Austin look at this" on the order, and it comes to the creative director. He added a warning: type size is personal. Some clients are happy with 5pt. Ten others will tell you they need their glasses to read it. Designers often prefer smaller type and more air. Two people on our team might give you two answers.`

18. `decision` n 8
19. `image` — `print-test`, alt `A sheet of office paper on a black plinth printed with Azurium card layouts at actual size in streaky toner, with one finished green card with raised silver foil lying beside its printed twin. Production simulation.`, caption `100% scale, a bad office printer, arm's length. Production simulation.`

20. `prose` heading `The slower way to the same card`:
   - `On the call Austin put one more option on the table, for a round without a deadline. Print green on white board and the core is still white: look at the edge of the stack and you see it. The alternative is a paper dyed green all the way through, matched as close to the brand colour as the mills allow, with traditional hot foil stamped into it.`
   - `That card is a different object. The green runs through the edge, the foil sits in the sheet instead of on it, and it would likely cost at least twice as much, with a die to cut and a longer schedule. Giang asked to see coloured paper samples for the next round.`

21. `image` — `edges`, alt `Two stacks of deep green soft-touch cards seen edge-on at plinth level, each card edge a thin pale line where the white board core shows between dark green faces. Production simulation.`, caption `Printed green on white board: the core shows at every edge. Production simulation.`
22. `swap` index 2

23. `prose` heading `Why simulate`:
   - `We have no photographs of the finished cards, and we are not going to fake them. Every plinth image on this page is a production simulation of the approved spec, made from the client's own artwork. Clear gloss, gold, silver, printed green and dyed green are shown under the same light so the differences are about the finish, not the photography.`

24. `prose` heading `Where it stands`:
   - `Giang sent new files the day after the call. The next proof showed her green as black again: the colour had shifted somewhere between her file and ours. We set it to the brand's #0B2227 at her request, and she lifted it one step to #0C2B2B when that proofed too dark. She approved on July 7.`
   - `All three founders' sets went to production that day and shipped on July 10, eleven days before the conference.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below.

1. label `Raised foil, because it needs no die`
   - wanted: `The raised foil finish from the sample pack on the founders' cards, in hand before a conference on July 21.`
   - constraint: `Traditional hot foil needs a metal die cut first and a longer schedule, and the first set had already shipped.`
   - chose: `Raised digital foil, laid inline with no die. It ships about four days after the proof is approved and paid.`
   - faqQuestion: `Is raised foil faster than hot foil stamping?`
2. label `Print one name first`
   - wanted: `To hold a printed card before committing all three founders' sets.`
   - constraint: `The quick-turn line can't photograph finished cards before they ship.`
   - chose: `Run one founder's set first and hold the other two until she had it in her hand.`
   - faqQuestion: `Can I see a printed business card before the full order runs?`
3. label `Brand green on the whole face`
   - wanted: `A card that looks more expensive than the first one.`
   - constraint: `She had played safe with a white field, and the first run wasn't as luxurious as she wanted.`
   - chose: `Solid brand green across the logo side, with silver foil on top of it.`
   - faqQuestion: `Should a business card have a white or a coloured background?`
4. label `Foil on one side only`
   - wanted: `The raised finish on both sides of the card.`
   - constraint: `On the first run the raised gloss on the small contact type was too fine to register as an effect.`
   - chose: `Foil on the logo side only. The contact side prints flat, with the QR code in ink.`
   - faqQuestion: `Should raised foil or raised spot UV go on both sides of a business card?`
5. label `Same paper, 100 per founder`
   - wanted: `The first printed set written off, and the upgrade charged on its own.`
   - constraint: `The first set was already printed, and raised foil is a different product from raised gloss.`
   - chose: `Same 20pt soft-touch, 100 cards per founder instead of 250, and the upgrade at no extra charge.`
   - faqQuestion: `Can I change my business card order after one set has printed?`
6. label `Gold on the call, silver in the end`
   - wanted: `Gold, the finish she had fallen for in the sample pack.`
   - constraint: `The card was for three founders, and they had the final say.`
   - chose: `The founders chose silver the day after the call. Same process, same price.`
   - faqQuestion: `Gold or silver foil on a dark green business card?`
7. label `Lift the green one step`
   - wanted: `The brand's dark green, #0B2227, exactly.`
   - constraint: `A green that deep reads as black on screen and on the proof, and soft-touch film deepens dark colours further.`
   - chose: `#0C2B2B, one step lighter, used for the field, the type and the QR code alike.`
   - faqQuestion: `Why does my dark brand colour print looking black?`
8. label `Proof at 100% on paper`
   - wanted: `Someone to confirm the type was big enough and the spacing right.`
   - constraint: `Type size is a taste call, and a screen hides what paper shows.`
   - chose: `Print the layout at 100% on a cheap office printer and read it at arm's length. For a second opinion, ask for Austin by name.`
   - faqQuestion: `How do I check if the font on my business card is big enough?`

### swaps
0. `givenImage`: `first-run-card`, `printedImage`: `final-card`, `givenLabel`: `First run — raised clear gloss on white`, `printedLabel`: `The upgrade — raised silver foil on brand green`, `why`: `Same wordmark, same 20pt soft-touch. On the first run the green letters carry a clear gloss on a white field. On the upgrade the field is green and the letters are raised silver.`
1. `givenImage`: `uv-macro`, `printedImage`: `foil-macro`, `givenLabel`: `Raised spot UV, close`, `printedLabel`: `Raised silver foil, close`, `why`: `Both sit up off the laminate; neither is pressed in. Raised UV is a clear dome with the ink showing through. Raised foil is the same build capped with metal, so it reads as light.`
2. `givenImage`: `final-card`, `printedImage`: `dyed-paper-option`, `givenLabel`: `This order — printed green, raised foil`, `printedLabel`: `The next round — dyed-through green, hot foil`, `why`: `Printed green on white board shows a white core at the edge, and the foil stands on top. Dyed-through paper is green to the edge and the foil is stamped into it: a die to cut, a longer wait, likely double the cost.`

### specItems
```
"3.5 × 2 in, square corners",
"20pt soft-touch laminated board, white core",
"Full colour both sides",
"Logo side: solid brand green #0C2B2B",
"Raised silver foil, logo side only",
"Contact side flat, one green, QR code in ink",
"3 founders × 100 cards",
"First run: raised clear spot UV on white, one founder × 250",
"Proof approved July 7, shipped July 10, conference July 21",
"Option for a later round: dyed-through green paper with hot foil"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `[]` (20pt soft-touch has no registry row; see header)
- `foilIds`: `[]`
- `inkIds`: `[]`
- `techniqueIds`: `["foil-silver", "foil-gold", "foil", "raised-spot-uv"]`
- `studioRecipe`: `{ product: "business-cards", techniqueIds: ["foil-silver"] }`

### faq
1. q `What is raised foil on a business card?` a `Raised foil is foil laid on top of a thick, clear raised layer, so the metal stands up off the card and you can feel it with a fingertip. It is applied digitally, with no metal die, and sits on the surface rather than being pressed into the paper.`
2. q `Is raised foil faster than hot foil stamping?` a `Usually, yes. Hot foil stamping needs a metal die made for each design before anything runs. Raised digital foil needs no die, so on our quick-turn line it typically ships about four days after the proof is approved and paid.`
3. q `What is the difference between raised spot UV and raised foil?` a `Both are built up on top of the card. Raised spot UV is clear, so the printed colour underneath shows through a glossy dome. Raised foil adds a metallic layer on top, so the raised shape reads as gold or silver instead of the ink colour.`
4. q `Will a dark background business card have white edges?` a `If the card is white board printed dark, yes: the white core shows as a thin line at every cut edge. For colour all the way through, use a dyed-through coloured paper, or add a painted or foil edge on stocks that allow it.`
5. q `How do I check if the font on my business card is big enough?` a `Lay the card out at actual size on a letter or A4 page, print it at 100% on an ordinary office printer, and read it at arm's length. Low quality is fine. If you can still read it and the spacing still looks right, it will read on the finished card.`
6. q `Why does my dark brand colour print looking black?` a `Very dark colours sit close to black once they are converted to print inks, and a soft-touch laminate deepens them further. If a brand colour has to read as green or navy rather than black, lift it slightly for print and check it on the proof.`

`isConcept`: leave unset. This is a real client and a real, printed order.

## 3. After the edit
- Run the case-study validator, `src/__tests__/case-studies.test.ts` and the build, and confirm zero errors for this slug (including the asset-host check: no third-party hosts).
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/azurium-raised-silver-foil-soft-touch?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the eleven rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
