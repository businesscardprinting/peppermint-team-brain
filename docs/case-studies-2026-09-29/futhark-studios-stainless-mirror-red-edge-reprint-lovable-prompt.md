# Add case study: Futhark Studios — a stainless steel card, reprinted

Add ONE new code-registry case study to `src/data/case-studies/studies.ts`, same conventions as the Soundtoys and Kismet entries. Place it directly after the most recently added code-registry study (Kismet, or whichever study was appended after it), before the `// ── Remaining stubs` block. It must SSR, appear in `/case-studies`, and be picked up by the sitemap and llms.txt generators at build.

Do not change any shared component, layout, validator or other study. Content plus image rehosting only. If anything below conflicts with the validator or the `CaseStudy` type, stop and tell me rather than working around it.

## 1. Images — rehost first

Same rule and mechanism as Soundtoys and Kismet: download each source, store `portfolio/case-studies/futhark-studios-stainless-mirror-red-edge-reprint/<role>.png` in `ai-visualizer` with a `<role>-1600.webp` sibling (`scripts/rehost-from-urls.py`), measure `aspect` and `well` at rehost time, and add a `futhark` block to `renders-2026-09.ts` with the `r()` helper (camelCase keys: `hero`, `artworkFront`, `mirrorMacro`, `taglineMacro`, `finishMap`, `studioSeed`, `edgePaper`, `edgeSteel`, `thickness`, `nfcBuilds`, `nfcPocket`). Never hotlink.

| role | source | size |
|---|---|---|
| `hero` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210457_afb0aa53-8723-4947-8e5a-23bd02aeb627.png | 2752×1536 |
| `artwork-front` | https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/5f86a89e-8499-4dc8-a0e0-7787ef99e114.png | 2600×1800 |
| `mirror-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210457_33bd4ab2-ef41-42d1-a8e5-d0e8436ee81e.png | 1856×2304 |
| `tagline-macro` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210457_fd78179a-7350-411a-b3e7-889171c8d944.png | 1856×2304 |
| `finish-map` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210457_842cf81c-8592-4c80-9718-3d490da25454.png | 2752×1536 |
| `studio-seed` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210457_c9be6ad9-c6b2-4dc6-b0c9-35927a9b5645.png | 2752×1536 |
| `edge-paper` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203916_2dc9afc6-11e5-4323-a7b8-ce759b153972.png | 1856×2304 |
| `edge-steel` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_203916_6f731b4c-1a9e-4066-a3d1-c6e00fcf582e.png | 1856×2304 |
| `thickness` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210500_de830da1-8204-4916-b541-10e1efcaecd8.png | 2752×1536 |
| `nfc-builds` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_204301_dd2a47f0-85ec-41fc-9dab-208fd3f11de0.png | 2752×1536 |
| `nfc-pocket` | https://d8j0ntlcm91z4.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/hf_20260929_210500_e12eb761-70dd-478b-aa43-a5ca53b4088a.png | 1856×2304 |

Non-plinth wells, measure them separately:
- `artwork-front` is the client's own approved front artwork shown flat on a warm off-white page (light well, about `#f6f4f0`). It is not a production simulation.
- `finish-map` and `nfc-builds` are flat spec-sheet diagrams on warm off-white (about `#f4f0e8`).

Everything else sits on the house black plinth.

## 2. The study entry

Header comment in the house style:

```
// ───────────────────────────────────────────────────────────────────────
// DRAFT (publishedAt: null) until Austin confirms client consent. A reprint that has been made and
// shipped, but we hold no publishable photographs of the real cards, so
// every photograph is a production simulation built from the approved
// artwork, and the captions and prose say so. artwork-front is the
// client's own approved front artwork, shown flat. finish-map and
// nfc-builds are diagrams.
// Confirm Futhark Studios (Turpal "Alex" Saytiev) is happy to be shown
// before this goes live, including the "What went wrong on our side"
// section, which describes our delivery failure on this order.
// No ink ids: the black and red colour fills have no Pantone on record.
// Delivery of the 16 Sep shipment is not confirmed; update "Where it
// stands" when it is.
// ───────────────────────────────────────────────────────────────────────
```

Fields (use names that exist on `CaseStudy`):

- `slug`: `futhark-studios-stainless-mirror-red-edge-reprint`
- `title`: `Futhark Studios: reprinting a stainless steel card with a mirror wordmark and a red edge`
- `displayTitle`: `Fifty more of the first one`
- `constraintLine`: `Fifty more of the first steel card, red edge and all, on a metal that won't hold paint.`
- `clientName`: `Futhark Studios`
- `clientUrl`: `https://futharkstudios.com/`
- `productFamily`: `business-cards`
- `publishedAt`: `null` (draft; reachable at `/case-studies/futhark-studios-stainless-mirror-red-edge-reprint?preview=1`. Austin sets the date once the client has agreed)
- `cluster`: `story:cgi-studio-metal-card-reprint`
- `heroImage` / `heroWell` / `heroAspect`: from the rehosted `hero` (`R.futhark.hero`)
- `heroFit`: `"contain"` (landscape hero, the cards sit near the frame edges)
- `heroAlt`: `A stack of Futhark Studios stainless steel business cards and one loose card on a black plinth: pale sandblasted matte steel, the two-bar F mark and FUTHARK wordmark in mirror-polished steel, a thin red rim around the face of every card, and cut edges in bare steel. Production simulation.`
- `seoTitle`: `Futhark Studios Metal Cards: Mirror, Matte and a Red Edge | Print Peppermint`
- `seoDescription`: `A reprint of Futhark Studios' stainless steel card: sandblasted matte, mirror-polished type, a red edge paint can't hold on steel, and three ways to add NFC.`
- `keywords`: `["metal business cards", "stainless steel business cards", "mirror finish metal business card", "matte and mirror metal card", "red edge metal business card", "painted edge metal card", "nfc metal business card", "metal business card reprint", "CGI studio business cards"]`

### summary
`Futhark Studios is a CGI film studio in Trollhättan, Sweden. Its founder, Turpal "Alex" Saytiev, came back for fifty more of his first stainless steel card: a pale sandblasted field, the wordmark in mirror polish and a red edge. Earlier deliveries had gone wrong, so the job was to pin down exactly which card he meant, be straight about what steel will and won't hold, and get it to him. We did the first two well. The third took longer than it should have.`

### sections (in this order)

1. `prose` (no heading — becomes "The idea"):
   - `Alex had ordered this card before. After that, things kept going sideways: one set went out with an old address, another sat at a border for months. So when he booked a call to order fifty more, Austin's first question was which card, exactly.`
   - `The answer was the first one: pale matte steel, the wordmark in mirror polish, a thin red rim around the face. The cut edge itself is bare steel, and Alex said he wished it were red there too. It is the one that gets the reaction. People pick it up and say it's heavy.`

2. `prose` heading `The client`:
   - `Futhark Studios is a CGI film studio in Trollhättan, Sweden. It directs and produces full-CG trailers, announcements and launch films for game publishers, brands and sports leagues, with a Need for Speed trailer and the NFL's London Games on its reel.`
   - `Turpal "Alex" Saytiev is its founder and executive producer. The studio's line, See the unseen., runs across the back of his card in mirror-polished steel.`

3. `image` — `artworkFront`, alt `Futhark Studios' approved front artwork for the steel card: a two-bar slanted F mark top left and the FUTHARK wordmark along the bottom in white on pale grey, inside a red rounded border`, caption `The approved front. White becomes mirror-polished steel; grey is the sandblasted field.`

4. `decision` n 1
5. `decision` n 2

6. `image` — `mirrorMacro`, alt `Close view of a Futhark Studios steel card: the letters F U T H in mirror-polished steel set flush in a pale sandblasted matte field, a thin red rim on the face and a bare steel cut edge. Production simulation.`, caption `Mirror letters, matte field: dark or bright as it tilts. Production simulation.`

7. `image` — `taglineMacro`, alt `The lower half of a Futhark Studios steel card with the line See the unseen. in mirror-polished steel across pale matte steel, a thin red rim around the face and a bare steel cut edge. Contact lines are left out. Production simulation.`, caption `The tagline in mirror steel, contact lines left out. Production simulation.`

8. `prose` heading `What the finish does`:
   - `Austin's read on why this card works is simple: the matte background with the mirror finish on the words. Sandblasting scatters light, so the field stays pale and even from every angle. Polished steel reflects whatever is in front of it, so the letters go dark in one hand and flash bright in the next. No ink does that.`
   - `The small type on the back and a red dot beside the name are etched into the steel and filled with colour, black and red, so they sit in the metal rather than on it.`
   - `The card is 0.8 mm stainless steel, 85 × 55 mm with rounded corners. That is about the thickness of a bank card and a good deal heavier, and the weight is what people mention.`

9. `image` — `finishMap`, alt `Flat diagram of one steel card in cross-section: a sandblasted matte zone, a mirror-polished zone flush beside it, shallow etched grooves filled with charcoal and red including a thin red rim near each end, bare steel at both cut edges, and three plan views below. Diagram, production simulation.`, caption `Matte, mirror, colour-filled etch, red rim on the face. Diagram, production simulation.`

10. `image` — `studioSeed`, alt `Three blank stainless steel cards fanned on a black plinth, each with a pale sandblasted matte field, one mirror-polished band across the lower third, a thin red rim on the face and bare steel cut edges. Production simulation.`, caption `The finish with no mark on it: matte, a mirror band, red rim. Production simulation.`

11. `decision` n 3
12. `swap` index 0

13. `prose` heading `Why paper forgives and steel doesn't`:
   - `On paper, edge colour soaks into the fibres. It wears with the card and it forgives a lot. On steel it sits on top of a hard, smooth surface that absorbs nothing, so it has nothing to hold on to.`
   - `Austin put it plainly on the call: you can paint it, but the moment the cards go in a pocket the paint flakes off, and a really high-class card starts to look janky. Getting the red on the first run took experimenting in production. One route tried was to colour the whole steel blank red and then print white back over the face, a backwards method just to get a red edge. On metal, gaining one small thing tends to cost you something more important.`
   - `That is the real difference between materials. With paper there is a lot of room to play. With steel, plastic and wood, the production approach is different from the ground up, and the list of finishes that survive a wallet is shorter.`

14. `image` — `thickness`, alt `A short stack of stainless steel business cards seen edge-on at plinth level: bare silver 0.8 mm cut edges, a thin red rim on the top faces, one card leaning against the stack. Production simulation.`, caption `0.8 mm stainless: bank-card thin, far heavier. Production simulation.`

15. `decision` n 4
16. `decision` n 5

17. `prose` heading `What went wrong on our side`:
   - `Alex paid for the reprint on 8 July and approved the second proof on 9 July. The cards were made. What failed was everything after that.`
   - `The shipping notice and tracking number never reached him. The parcel came back to us undelivered, and he only found out by asking in late August, weeks past the date we had given him. Our replies were slow.`
   - `None of that is about metal. It is about keeping a customer informed, one who had already been let down by earlier deliveries, and we didn't.`

18. `decision` n 6

19. `image` — `nfcBuilds`, alt `Flat diagram of three ways to build an NFC metal card, in cross-section and plan: a steel face bonded to a plastic back with the chip between, a chip sticker on the back of the steel, and a chip set into a pocket milled into the steel. Diagram, production simulation.`, caption `Behind, on or into the steel: three ways out. Diagram, production simulation.`

20. `image` — `nfcPocket`, alt `The back of a blank stainless steel card on a black plinth with a small chip module set flush into a pocket milled into the steel, like the contact chip on a bank card, a thin red rim on the face and a bare steel cut edge. Production simulation.`, caption `A chip set in a milled pocket, like a bank card. Production simulation.`

21. `decision` n 7

22. `prose` heading `NFC in a metal card`:
   - `Alex asked whether a phone could read his card. It can, but metal blocks the signal, so the chip has to sit where the signal can get out.`
   - `There are three ways to do that. Bond the steel face to a PVC back and sandwich the chip between them. Stick a chip sticker on the back, which Austin calls a little less sexy, but it works. Or mill a shallow channel into the steel and set the chip in it, so it shows the way the gold contact does on a bank card.`
   - `Paper, plastic and wood are easier: the chip goes between two layers and the signal passes straight through. Either way the link isn't locked in. We can load it, or the owner can write and rewrite it with a free phone app called NFC Tools.`
   - `This reprint went out as it was, without a chip. NFC stays an option for a later run.`

23. `prose` heading `Why simulate`:
   - `These cards exist, but we have no clean photographs of them that we can publish. So every photograph on this page is a production simulation built from the approved artwork: the same steel, the same two finishes, the same red edge. The flat front is the client's own file. Real photographs replace the simulations when we have them.`

24. `prose` heading `Where it stands`:
   - `On 16 September Austin mailed the cards by DHL and sent Alex the tracking number. Delivery had not been confirmed in our records when this was written.`

### decisions
Every `label` and `chose` is written free of the words the ledger filter drops (render/rendered/rendering, reference, model, prompt, constraint, ai, kive, pinterest, exercise method). Don't reword them into those terms.

1. label `Reprint the first run`
   - wanted: `Fifty more of the card people react to, exactly as it was.`
   - constraint: `The card had been made more than once, with different addresses and different attempts at the red edge, and the files on hand did not all match.`
   - chose: `Match the first run, one name only, and confirm it on a fresh digital proof before any steel is cut.`
   - faqQuestion: `How do you reprint a metal business card exactly?`
2. label `Matte field, mirror type`
   - wanted: `The effect of the first card: the one people pick up and comment on.`
   - constraint: `On stainless steel the contrast comes from the finish, not from ink. Anything printed on top sits on a hard, smooth surface.`
   - chose: `Sandblast the field pale and matte, and leave the mark, wordmark and tagline mirror-polished, flush with the surface.`
   - faqQuestion: `What is a matte and mirror finish on a metal business card?`
3. label `Don't paint a steel edge`
   - wanted: `Red all the way around the cut edge of the card.`
   - constraint: `Screen ink has nothing to grip on stainless steel. In a pocket it chips off, corners first, and the card starts to look cheap.`
   - chose: `No painted cut edge. Keep the thin red rim on the face as the first run had it, and say plainly what steel won't hold.`
   - faqQuestion: `Can you paint the edges of a metal business card?`
4. label `Proof the new address`
   - wanted: `Everything the same as the first card except the address.`
   - constraint: `The file we found carried an old address, the type was live rather than outlined, and one line was set in the wrong cut of the typeface.`
   - chose: `Work from his current file and fonts, switch that line to mono, and approve on the second digital proof.`
   - faqQuestion: `What should I check on a metal business card proof?`
5. label `Ship inside the EU`
   - wanted: `Cards in hand, not held at a border.`
   - constraint: `An earlier parcel to Norway sat in customs for months. Norway is outside the EU customs union; Sweden is inside it.`
   - chose: `Ship to his Swedish address instead, so the parcel from Germany crosses no customs border.`
   - faqQuestion: `Do business cards shipped to Norway go through customs?`
6. label `Getting a chip through steel`
   - wanted: `A card a phone can read with a tap.`
   - constraint: `The NFC signal can't pass through metal, so a chip buried in solid steel won't scan.`
   - chose: `Three builds: steel face on a PVC back with the chip between, a chip sticker on the back, or a chip in a milled pocket.`
   - faqQuestion: `Can you put an NFC chip in a metal business card?`
7. label `Let the owner rewrite the chip`
   - wanted: `A link that can change after the cards are made.`
   - constraint: `A metal card is permanent. Whatever the chip opens shouldn't have to be.`
   - chose: `We can load the link, or the owner writes and rewrites it himself with the free NFC Tools app.`
   - faqQuestion: `Can I change what my NFC business card opens?`

### swaps
0. `givenImage`: `edgePaper`, `printedImage`: `edgeSteel`, `givenLabel`: `Paper — edge paint soaks in`, `printedLabel`: `Steel — edge paint sits on top`, `why`: `On thick paper, edge paint soaks into the fibres and wears with the card. On stainless steel it has nothing to grip, and pocket wear chips it away, corners first. That is why we don't paint steel edges. Both are production simulations.`

### specItems
```
"85 × 55 mm, 1/8 in rounded corners",
"0.8 mm stainless steel",
"Sandblasted matte field, both sides",
"Mirror-polished mark, wordmark and tagline, flush",
"Black and red colour-filled etching on the back",
"Thin red rim on the face, cut edge bare steel, as on the first run",
"One name, 50 cards",
"Two digital proofs: address and one type line corrected",
"Shipped within the EU, Germany to Sweden",
"NFC options: steel on PVC with inlay, chip sticker, or chip in a milled pocket (not on this run)"
```

### materials (all must resolve; tell me if any don't)
- `paperIds`: `["metal_two_finish_combo", "metal_mirror"]`
- `foilIds`: `[]`
- `inkIds`: `[]` (the black and red colour fills have no Pantone on record)
- `techniqueIds`: `["laser-engraving", "two-color", "rounded-corner", "edge-paint", "nfc", "hybrid-lamination"]`
- `studioRecipe`: `{ product: "business-cards", paperId: "metal_two_finish_combo", techniqueIds: ["laser-engraving", "rounded-corner"] }`

### faq
1. q `Can you paint the edges of a metal business card?` a `You can, but it won't last. Edge paint on steel sits on a hard, smooth surface with nothing to grip, and pocket wear chips it off, starting at the corners. Paper takes edge colour far better, because the paint soaks into the fibres.`
2. q `Can you put an NFC chip in a metal business card?` a `Yes, but not buried in solid steel, because metal blocks the signal. The chip goes behind a PVC back bonded to the steel face, on a sticker on the back, or into a pocket milled into the metal like the contact chip on a bank card.`
3. q `Can I change what my NFC business card opens?` a `Yes. The chip can be written and rewritten. We can load the link for you, or you can do it yourself with a free phone app such as NFC Tools.`
4. q `What is a matte and mirror metal business card?` a `A stainless steel card with two surface finishes: a sandblasted field that scatters light and stays pale and matte, and polished areas that reflect like a mirror. The polished type goes dark or bright as the card tilts, with no ink involved.`
5. q `How thick is a metal business card?` a `Futhark's card is 0.8 mm stainless steel, close to the thickness of a bank card but noticeably heavier. That weight is what people tend to comment on.`
6. q `Do business cards shipped to Norway go through customs?` a `Yes. Norway is outside the EU customs union, so parcels from Germany have to clear customs and can be charged import VAT or held. Sweden is inside the EU, so the same parcel crosses no customs border.`
7. q `Is paper or metal better for special finishes?` a `Paper gives you far more options: foil, letterpress, deboss, painted edges and duplexed colours all work on it. Metal's strengths are weight, finish contrast and durability, but fewer processes survive on it.`

`isConcept`: leave unset. This is a real client and a real order.

## 3. After the edit
- Run the validator / tests (`src/__tests__/case-studies.test.ts`) and the build, and confirm zero errors for this slug, including the asset-host check (no third-party hosts).
- Because `publishedAt` is `null`, confirm the study renders at `/case-studies/futhark-studios-stainless-mirror-red-edge-reprint?preview=1` and is NOT yet in `/case-studies`, `public/sitemap-case-studies.xml` or `public/llms.txt`.
- Reply with the eleven rehosted roles with measured aspect/well, and any id that did not resolve. Do not publish.
