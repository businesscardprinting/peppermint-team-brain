# Add case study: Tackett Group — raised spot UV on a full-colour photo card

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Append it after the most recently added code-registry study, before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Content plus image rehosting only. Do not change any shared component, layout, validator or other study. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Soundtoys/Kismet: download each source, store `portfolio/case-studies/tackett-group-raised-spot-uv-soft-touch/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `tackettGroup` block to `renders-2026-09.ts` with the `r()` helper. Never hotlink.

| role | source | expected size |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204144_ee79578c-7869-4877-8f01-e15a805bdd14.png | 2752×1536 |
| `client-artwork` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/078acc67-5efa-4108-9404-67339ef09562.png | 2430×835 |
| `uv-layers` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/e711cf20-68e1-4215-a643-1fb46b907133.png | 2752×1536 |
| `logo-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203848_81048c72-4da0-45fa-a224-d4ce69ee7ea7.png | 1856×2304 |
| `name-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203849_bbb3ecb5-f861-4641-b312-1f7a0f9726e2.png | 1856×2304 |
| `laminate-compare` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204145_a4701ca1-cb52-48a2-8158-f768dd5072df.png | 2752×1536 |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204144_63a69654-c13c-4e89-bca2-44c16feeb35b.png | 2752×1536 |
| `raised-uv-stack` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203849_f3f97fa5-b979-4195-9b5d-480aeb10e7cc.png | 1856×2304 |
| `folder-open` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203848_d9f6b082-b2c2-42ab-9ddc-2b96ad9cb7cd.png | 2752×1536 |
| `folder-flat` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203849_982c46a9-30fd-421b-8428-d9fb047b196e.png | 1856×2304 |
| `folder-raised` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204144_ab1f8f8c-59e1-4be4-a790-ac2f4375d88e.png | 1856×2304 |

Two files are NOT on the black plinth, so their wells will be light: `client-artwork` is the client's own flat card artwork on a light warm-grey board (#ecEAE6-ish), and `uv-layers` is a flat diagram on warm off-white (#F4EDE2-ish). Measure both. Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. The order shipped (PP-2026-0522,
// 500 cards, 2026-08-19), but no photographs of the printed run exist, so
// every photograph is a production simulation made from the client's own
// files after the fact, and the captions and prose say so. `uv-layers` is
// an illustrative diagram, not the production mask. `client-artwork` is
// the client's own card artwork with the phone and email lines blurred.
// Confirm Ben Tackett / Tackett Group is happy to be shown (name, headshot
// and card) before this goes live.
// The ordered stock is 20pt soft-touch; there is no 20pt soft-touch paper
// row, so it lives in specItems and prose only. soft_touch_32pt (the
// double-thick option quoted alongside) and silk_matte_16pt (the laminate
// discussed as the alternative) are tagged as compared options.
// The folders were quoted, not ordered: folder images are simulations of
// the quoted spec and say so.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `tackett-group-raised-spot-uv-soft-touch`
- `title`: `Tackett Group: a realtor's photo card with a raised logo, inside the budget he named`
- `displayTitle`: `Raised where a thumb lands`
- `constraintLine`: `A full-colour photo card that feels special, at a per-card price he named at the start of the call.`
- `clientName`: `Tackett Group`
- `clientUrl`: `https://tackettgroup.com/`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/tackett-group-raised-spot-uv-soft-touch?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:realtor-raised-spot-uv-soft-touch`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.tackettGroup.hero`)
- `heroAlt`: `A Tackett Group business card on white soft-touch stock, the TACKETT GROUP wordmark raised in clear gloss over black, lying in front of a stack of the same cards on a black plinth. Production simulation.`
- `seoTitle`: `Tackett Group Business Cards: Raised Spot UV on Soft-Touch | Print Peppermint`
- `seoDescription`: `How we specced a Fort Worth realtor's full-colour photo card: 20pt soft-touch, raised spot UV on logo, name and phone, 20pt vs 32pt quoted, plus folders.`
- `keywords`: `["raised spot uv business cards", "soft touch business cards", "realtor business cards", "business cards with photo", "silk matte vs soft touch", "20pt vs 32pt business cards", "raised spot uv presentation folders", "pocket folder business card slit", "real estate agent business cards"]`

### summary
`Ben Tackett, a Fort Worth broker with Monument Realty, wanted a cooler card: his logo raised on the back, his name and phone number raised on the front, a silky feel, and a firm price per card. His headshot and colour badges meant full-colour printing, so the feel had to come from the laminate and a clear raised coat. We quoted 20pt and 32pt side by side. He chose 20pt soft-touch, and 500 cards shipped two weeks after he ordered.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Ben Tackett asked for a cooler business card. Not necessarily a thicker one, and not a dollar a card. He wanted a smoother, silky card with a different touch, his logo raised on the back, and his name and phone number raised on the front.`
   - `His card carries a headshot, his logo, his brokerage's mark and three award badges. That decides the printing before anything else does: it's full colour. So the feel had to come from the laminate and a clear coat on top, and the whole thing had to land inside the per-card number he gave us on the call.`

2. `prose` heading `The client`:
   - `Ben Tackett is a broker associate with Monument Realty in Fort Worth, Texas, selling homes, land and farm-and-ranch property across North Texas under his own name, Tackett Group Real Estate Advisors. He grew up on a farm, and the land side of his business shows it.`
   - `He had just refreshed his branding. The day before the call he uploaded his current card to our site and asked for 500, soft-touch with raised spot UV, thicker if possible. On the call he added a second job: 250 pocket folders to match.`

3. `image` — `client-artwork`, alt `Ben Tackett's business card artwork as he sent it: the front with his headshot in a grey cowboy hat, his name, title, contact lines and three award badges; the back with the Tackett Group Real Estate Advisors wordmark, a tagline and his brokerage's marks. Phone and email blurred.`, caption `Ben's card as he sent it. Contact lines blurred; everything else is his artwork.`

4. `decision` n 1

5. `prose` heading `Why the photo decides the finish`:
   - `With one or two flat colours, we'd have taken Ben down a spot-colour route: mixed inks, foil or letterpress. A photograph can't be printed that way. It needs the four process colours laid down as fine dots, and so do the coloured badges.`
   - `That rules out the pressed finishes too. Embossing and debossing don't seat cleanly on a laminated card, and a laminate is what gives the silky feel he asked for. Raised spot UV is the finish that fits: the card prints in full colour, gets laminated, and a clear coat is built up on top only where it's wanted. It's a popular finish, it's easy to do, and it sits comfortably at this price point.`

6. `decision` n 2

7. `swap` index 1

8. `image` — `uv-layers`, alt `Flat diagram of how a raised spot UV card is built: a full-colour layout, a black mask with white shapes where the clear coat goes, the finished card with those areas outlined, and a cross-section showing clear domes sitting on the laminate. Illustrative diagram, not the production file.`, caption `Two files per side: full colour, and a mask for the coat. Illustrative diagram.`

9. `decision` n 3

10. `image` — `laminate-compare`, alt `Two white Tackett Group cards side by side under one light, the TACKETT GROUP wordmark raised in clear gloss on both: left, silk matte laminate with a soft satin sheen; right, dead-matte velvety soft-touch. Production simulation.`, caption `Silk matte left, soft-touch right, same raised coat. Production simulation.`

11. `prose` heading `Silk matte or soft-touch`:
   - `Both are thin films laminated over the printed card, and both take raised spot UV well. Silk matte is the one most people have already held: the smooth, satin-matte paper that phone and laptop packaging comes in.`
   - `Soft-touch, sometimes sold as velvet, is made the same way but feels different. It's hard to describe without sounding strange: somewhere between the fuzz on a peach and a good kind of rubber. It also kills reflections, which is why a raised gloss logo looks brighter on it than on silk.`

12. `decision` n 4

13. `image` — `thickness`, alt `Two small stacks of twelve white business cards seen edge-on on a black plinth: left, 20pt cards; right, double-thick 32pt cards made of two bonded plies, standing noticeably taller. Production simulation.`, caption `Twelve cards each: 20pt left, double-thick 32pt right. Production simulation.`

14. `decision` n 5

15. `decision` n 6

16. `prose` heading `Rebuilding the files`:
   - `The design Ben sent was a quick image for the call, and it had a history. His logo used to sit beside his previous brokerage's mark, and he'd had software swap Monument's logo in. His headshot was a phone photo.`
   - `None of that is a problem if the source files exist. He sent the logo as a vector file and the original photo straight off the phone, the biggest version he had. The designer rebuilt the lockup cleanly, worked from the original photo so his face stays sharp at card size, and set the front and back exactly as he described: the same card as before, with the new logos.`

17. `decision` n 7

18. `image` — `raised-uv-stack`, alt `A stack of blank white soft-touch cards on a black plinth, the top card printed with three black bars under a thick raised clear gloss coat that catches the light. Production simulation.`, caption `The finish alone: velvet white, black print, raised clear coat. Production simulation.`

19. `decision` n 8

20. `image` — `folder-open`, alt `An open white uncoated 9 by 12 inch presentation folder with two pockets on a black plinth, a Tackett Group business card tucked into a die-cut slit in the right pocket. Production simulation of the quoted folder.`, caption `The quoted folder: two pockets, a card slit on the right. Production simulation.`

21. `swap` index 0

22. `prose` heading `Why simulate`:
   - `The cards shipped before anyone photographed them. Rather than show a flat proof, we rebuilt the finished object from Ben's own files under one light, so the difference between silk and soft-touch, 20pt and 32pt, flat print and raised coat is visible side by side. Every photograph on this page is a production simulation; real photographs replace them when we have them.`

23. `prose` heading `Where it stands`:
   - `Ben ordered the 20pt soft-touch cards the same night as the call: 500, full colour on both sides, raised spot UV front and back. He approved the second proof minutes after it arrived, and the cards shipped two weeks after he ordered.`
   - `The 32pt version and both folder options were left open on his quote at the same pricing. The folders haven't been ordered yet, and a raised logo on a folder hasn't been priced: that needs a laminated folder, and it's the next conversation if he wants the folders to match the cards.`

### decisions
Keep every `label` and `chose` free of the words the ledger filter drops. They're written that way below; don't reword them into those terms.

1. label `Full colour, because of the photo`
   - wanted: `A cooler card with his headshot, his logo, his brokerage's mark and three award badges.`
   - constraint: `A photograph and several coloured logos can only be printed in four-colour process. Spot-colour inks and foils print flat shapes, not photographs.`
   - chose: `Full-colour CMYK on both sides, and let a clear raised coat do the tactile work instead of an ink.`
   - faqQuestion: `Can you add raised spot UV to a full-colour business card with a photo?`
2. label `Raise the logo, the name and the phone`
   - wanted: `The logo raised on the back, and the name and phone number raised on the front.`
   - constraint: `Raised spot UV is a clear coat laid through a mask. The more of the card it covers, the less the raised parts stand out.`
   - chose: `Raise the back logo, the front name and the phone number. Leave everything else flat so the raised parts read.`
   - faqQuestion: `Which parts of a business card should get raised spot UV?`
3. label `Soft-touch over silk matte`
   - wanted: `A smoother, silky card with a different touch.`
   - constraint: `Both laminates take raised spot UV. Silk matte feels like premium phone packaging. Soft-touch is velvet, closer to peach skin with a slight rubbery grip.`
   - chose: `Soft-touch laminate on both sides. Against dead-matte velvet the raised gloss looks brighter.`
   - faqQuestion: `What is the difference between silk matte and soft-touch business cards?`
4. label `20pt and 32pt, side by side`
   - wanted: `A thick card, if the budget allowed it.`
   - constraint: `Ben had a firm per-card number. Double-thick 32pt is two sheets bonded together, so it costs noticeably more per card than 20pt.`
   - chose: `Quote 500 cards in 20pt and in 32pt with the same finish, so Ben could see what the extra thickness costs.`
   - faqQuestion: `Is 32pt worth it over 20pt for business cards?`
5. label `Drop the painted edge`
   - wanted: `The first quote included coloured painted edges.`
   - constraint: `Edge painting is a hand-finishing step on every card, and it pushed the price past Ben's per-card budget.`
   - chose: `Drop the coloured edges and keep the raised coat, the part of the upgrade Ben actually asked for.`
   - faqQuestion: `How can I lower the cost of a premium business card?`
6. label `Rebuild the files before printing`
   - wanted: `The same card as before, with the Monument Realty logo in the new lockup.`
   - constraint: `The design was a low-resolution image, the logo lockup had been patched from an older version, and the headshot was a phone photo.`
   - chose: `Rebuild from his vector logo and the original phone photo: lockup redrawn, file repaired, then proofed.`
   - faqQuestion: `What files do I need to send for a business card with a photo?`
7. label `A second proof`
   - wanted: `A straight dividing rule between Farm & Ranch and Luxury, and the phone number raised as he'd asked on the call.`
   - constraint: `On the first proof the divider wasn't straight and the phone number wasn't raised. The raised coat follows its own mask, so the mask had to change too.`
   - chose: `Straighten the rule and add the phone number to the raised coat. Ben approved the second proof.`
   - faqQuestion: `What should I check on a raised spot UV proof?`
8. label `Folders first, raised logo second`
   - wanted: `250 two-pocket 9 × 12 folders with a card slit and his logo in black, raised like the cards if it cost 25 to 50% more, not double.`
   - constraint: `Spot UV won't cure on uncoated paper, and a folder is a far bigger sheet than a card, so a raised coat jumps in price.`
   - chose: `Quote the everyday uncoated folder first. A raised logo needs a coated or laminated folder, so price it as its own step.`
   - faqQuestion: `Can you put raised spot UV on presentation folders?`

### swaps
0. `givenImage`: `folder-flat`, `printedImage`: `folder-raised`, `givenLabel`: `Uncoated folder — logo printed flat`, `printedLabel`: `Laminated folder — logo raised`, `why`: `The folder Ben asked for is natural uncoated stock, the kind you can write on in pencil, and spot UV won't cure on uncoated paper. A raised logo means a laminated or coated folder and a coat on a sheet many times the size of a card. Both are production simulations.`
1. `givenImage`: `logo-macro`, `printedImage`: `name-macro`, `givenLabel`: `Back — the logo, raised`, `printedLabel`: `Front — the name, raised`, `why`: `The coat goes where a thumb lands: the Tackett Group wordmark on the back, the name and phone number on the front. The smaller lines stay flat, so the raised parts read. Both are production simulations.`

### specItems
```
"3.5 × 2 in, 500 cards",
"20pt white board, soft-touch laminate both sides",
"Full-colour CMYK, front and back",
"Raised spot UV: back logo, front name and phone number",
"32pt double-thick soft-touch quoted alongside",
"Silk matte laminate discussed as the alternative",
"Coloured painted edges dropped to meet the budget",
"Logo rebuilt from the client's vector file; headshot set from the original phone photo",
"Two digital proofs, the second approved",
"Folders quoted: 250 × 9 × 12 in, two 4 in pockets, card slit on the right",
"Folder stock: 14pt uncoated cover, printed on the outside",
"Raised spot UV on folders: needs coated or laminated stock, not yet priced"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["soft_touch_32pt", "silk_matte_16pt"]`
- `foilIds`: `[]`
- `inkIds`: `[]`
- `techniqueIds`: `["raised-spot-uv", "spot-uv"]`
- `studioRecipe`: `{ product: "business-cards", paperId: "soft_touch_32pt", techniqueIds: ["raised-spot-uv"] }`

### faq
1. q `Can you put raised spot UV on a full-colour business card with a photo?` a `Yes. The card prints in full colour first and is laminated, then a clear coat is built up on top through a separate mask, only where you want it raised. The photo underneath is unchanged; the coat adds height and gloss.`
2. q `What is the difference between silk matte and soft-touch business cards?` a `Both are thin laminates over a printed card. Silk matte is smooth with a faint satin lustre, the feel of premium phone packaging. Soft-touch is dead matte and velvety, somewhere between peach skin and rubber. Both take raised spot UV; on soft-touch the gloss stands out more.`
3. q `Is 32pt worth it over 20pt for business cards?` a `32pt is two sheets bonded together, stiffer and clearly thicker in the hand, and it costs more per card. A 20pt laminated card with a raised coat already feels premium. We quote both side by side so you can see the difference in price before you choose.`
4. q `Can you put raised spot UV on presentation folders?` a `Yes, but the folder needs a coated or laminated surface for the coat to cure, and a 9 × 12 folder is a much larger sheet than a business card, so the price rises more than people expect. For a simple black logo on a natural uncoated folder, flat printing is the cost-effective route.`
5. q `What files do I need to send for a business card with a photo?` a `Your logo as a vector file (AI, EPS or PDF) and the largest original version of the photo, straight off the phone or camera, not a screenshot or a social media copy. We rebuild and clean up both before sending a digital proof.`
6. q `Can the phone number be raised with spot UV?` a `Yes, if the type is bold and large enough for the coat to hold its shape. Raising the name and phone number gives the front something to feel without coating the whole card.`
7. q `What is a business card slit on a pocket folder?` a `A small die-cut slot in one of the pockets, usually the right, that holds a business card at an angle so it's the first thing seen when the folder opens.`

`isConcept`: leave unset. This is a real client and a shipped order.

## 3. After the edit
- Run the validator, `src/__tests__/case-studies.test.ts` and the build, including the asset-host check, and confirm zero errors for this slug.
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/tackett-group-raised-spot-uv-soft-touch?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the eleven rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
