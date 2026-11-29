# Quick Ship image pass · shot list (23 Oct 2026)

Engine: ElevenLabs flow `YHx8UK7vMorAcpSrVkz6`, model `gemini-3-pro-image` (Nano Banana Pro), resolution 2K, 2 variations per shot, pick the best. ~$0.24 per variation.
Heroes: aspect 4:5. Tiles (stock + Go further): aspect 3:2.

## Prompt = SUBJECT + STYLE

STYLE (append verbatim to every prompt):
> Photographed as a real studio product photograph on a medium-format camera with a 120mm macro lens at f/8: one large softbox from the upper left raking low across the surface, a black flag on the right for natural falloff into shadow, neutral daylight white balance with true blacks and clean whites (no warm or yellow cast). The set is a honed black slate slab with fine natural cleft texture in a dark studio. Restrained, editorial, quiet luxury, like a page from a design annual. Real paper physics: crisp, square guillotine-cut edges, the true thin caliper of the stock (stated above), faint paper fibre, soft contact shadows where paper meets stone. No glow, no lens flare, no bokeh balls, no CGI sheen, no floating or levitating objects, no hands, no props other than those named, no extra text.

Hero composition rules (put the relevant ones in SUBJECT):
- Vertical 4:5 frame, product in the lower-middle two thirds, dark negative space above. Product reads at a glance when the image is shown 500 px wide.
- At most 2–3 pieces. Each card is ONE single sheet lying flat or leaning back on a low slate block; never standing on its own edge, never a fat slab, never a stack that reads as one block (stacks show a visible gap between every card).
- Caliper: 14pt ≈ 0.36 mm, 16pt ≈ 0.4 mm, 18pt ≈ 0.45 mm, 19–20pt ≈ 0.5 mm, 32pt ≈ 0.8 mm. Text-weight paper (70lb letterhead, envelopes) is THIN, flexible paper, ~0.1 mm, with a slight natural curl, never cardstock.
- Design on the piece: short, legible, tasteful typography for an invented brand (names below). Big type only; any small text is just a few soft grey lines. Never a phone number or email that reads clearly. Never a real company, never "Peppermint", never a vendor mark.
- Finishes must be physically right: raised foil = polished metal standing visibly proud of the surface with crisp edge highlights; raised spot gloss = transparent glassy dimensional varnish, never white; hot foil (flat) = mirror-bright metal pressed flat into the sheet; soft-touch suede = dead-matte velvet, no highlight; silk = soft satin sheen; pearl = fine shimmer that brightens where the light hits; kraft = warm brown with visible fibres and flecks; natural = warm cream uncoated with tooth; painted edge = solid even colour on the thick cut edge only (never a border on the face); black edge = black on the cut edge only; black core (triplex) = white/black/white layers visible in the cut edge.
- Envelopes are real paper envelopes with correct flap shape, thin, matching size.

Tile composition rules (3:2):
- Macro of ONE material: a corner of the sheet/card enters from the right and fills ~2/3 of the frame, cut edge running diagonally, dark slate visible upper left. Same camera height, same zoom, same light for every tile (they sit side by side in a chooser and must look like one shoot). The defining feature must read when the tile is shown 180 px wide.

## Output per pick
- Save master PNG: `renders/masters/<stem>.png`
- Export WebP q82 (Pillow, method 6): heroes `<stem>-1600.webp` (1600×2000, centre crop to 4:5) and `<stem>-800.webp` (800×1000); tiles `<stem>-1200.webp` (1200×800) and `<stem>-600.webp` (600×400). Into `renders/final/`.
- Append one line per pick to `renders/manifest-<fork>.jsonl`: `{"id","target","stem","aspect","alt","generation_id","node_id"}`.

## A · Stock tiles (3:2) — target = StockKey in src/lib/buy-now/stocks.ts
| id | target | stem | subject |
|---|---|---|---|
| T-classic | classic | peppermint-stock-swatch-16pt-matte-white | a bright-white 16pt (0.4 mm) smooth matte card, blank, no sheen |
| T-silk | silk | peppermint-stock-swatch-16pt-silk-laminate | a 16pt card printed solid deep navy, silk-laminated: a soft satin sheen band where the light grazes it |
| T-suede | suede | peppermint-stock-swatch-19pt-soft-touch-suede | DONE: generation `Ey1pnbVagodDTsO3ynJl` (node `QcU1hSYeICIM2fC26rrX`) |
| T-pearl | pearl | peppermint-stock-swatch-14pt-pearl-shimmer | a white 14pt pearlescent card: a fine metallic shimmer that brightens to a soft pearly glow where the light hits |
| T-kraft | kraft | peppermint-stock-swatch-18pt-brown-kraft | 18pt recycled brown kraft card: warm brown, visible fibres and darker flecks, a short line of crisp white-ink lettering "hello" near the edge to show the white underprint |
| T-natural | natural | peppermint-stock-swatch-14pt-natural-cream | 14pt warm-cream uncoated card with a soft natural tooth, blank |
| T-rfoil | rfoil | peppermint-stock-swatch-raised-gold-foil | a black soft-touch card crossed by a bold band of raised polished gold foil that stands visibly proud of the surface, crisp highlight on its edge |
| T-rsuv | rsuv | peppermint-stock-swatch-raised-clear-gloss | a black soft-touch card with three bold stripes of raised clear gloss varnish: glassy, transparent, dimensional, catching the light |
| T-dual | dual | peppermint-stock-swatch-raised-foil-and-gloss | a deep navy soft-touch card with a raised gold foil circle and fine concentric arcs of raised clear gloss around it |
| T-duo | duo | peppermint-stock-swatch-two-raised-foils | a black soft-touch card with two parallel bands of raised foil, one polished gold, one polished silver |
| T-foil | foil | peppermint-stock-swatch-hot-foil-on-silk | a deep green silk-laminated card with a flat, mirror-bright hot-stamped gold foil band pressed into it (flat, not raised) |
| T-edge | edge | peppermint-stock-swatch-32pt-painted-edge | three thick bright-white 32pt (0.8 mm) uncoated cards fanned slightly, each cut edge painted solid coral red; faces are clean white with no border |
| T-blackedge | blackedge | peppermint-stock-swatch-32pt-black-edge | three thick bright-white 32pt uncoated cards fanned slightly, each cut edge painted solid black; faces are clean white with no border |
| T-blackcore | blackcore | peppermint-stock-swatch-32pt-black-core-triplex | a thick 32pt triplex card: the cut edge shows three layers, white / black / white, the black middle a crisp line; one corner lifted slightly to show it |
| T-opaque | opaque | peppermint-stock-swatch-70lb-premium-opaque | the corner of a single thin 70lb bright-white smooth text-weight sheet (writing paper, ~0.1 mm) with a gentle natural curl |
| T-linen | linen | peppermint-stock-swatch-70lb-linen | the corner of a single thin 70lb white linen-finish text sheet (writing paper) with a fine woven crosshatch texture visible under the raking light |

## B · Go further tiles (3:2) — target = GoFurther id in src/data/products/majesticPages.ts
| id | target | stem | subject |
|---|---|---|---|
| G-letterpress | letterpress | peppermint-custom-letterpress-cotton | DONE: generation `vMYdGzER2eEQk1r51kLV` (node `xGstZ0Qx04d9RQLLmAQe`) |
| G-hotfoil | hot-foil | peppermint-custom-hot-foil-stamping-cotton | a thick white cotton card (0.8 mm) with a small crest and the word "Atelier" hot-foil stamped in polished copper foil, pressed crisply into the soft cotton with a slight bite |
| G-emboss | emboss | peppermint-custom-blind-emboss-cotton | a thick bone-white cotton card with a large blind-embossed monogram "M" standing up from the surface, only light and shadow, no ink |
| G-cotton | cotton | peppermint-custom-cotton-papers | four thick cotton cards in fog grey, bone, blush and black overlapping in a loose fan, soft felted surfaces and soft cut edges |
| G-size | size | peppermint-custom-die-cut-shapes | white cotton cards die-cut into an arch, a circle and a scalloped rectangle, laid out together |
| G-colours | colours | peppermint-custom-pantone-spot-colours | a thick white card printed with three solid spot-colour blocks (terracotta, sage green, ink blue), flat and dense, each a perfect even solid |
| G-edges | edges | peppermint-custom-gilded-painted-edges | a loose stack of thick white cotton cards with a visible gap between each, edges gilded in polished gold |
| G-suite | suite | peppermint-custom-wedding-suite-rsvp | a flat-lay wedding invitation suite on cotton: invitation, small RSVP card, details card and an envelope, simple serif type, quiet and elegant |

## C · Business cards + cards & stationery heroes (4:5) — target = SKU (BUY_NOW_IMAGES)
| id | target | stem | subject |
|---|---|---|---|
| H-bc-dual | STD-BC-DUAL | peppermint-dual-raised-business-cards-gold-foil-gloss-navy | DONE: generation `iOKF69yv7zsbJCJofvTo` (node `W69DE6p2yICRZASZ9nRf`) |
| H-bc-duo | STD-BC-DUO | peppermint-dual-raised-business-cards-two-foils-black | two 20pt black soft-touch business cards (3.5 × 2 in). Front: wordmark "WREN HALLOWAY" in a clean geometric sans, raised polished silver foil; a thin raised gold foil line beneath and a small gold mark; both foils visibly proud of the velvet surface. One flat, one leaning on a low slate block showing a black back with tiny white lines |
| H-bc-pearl | STD-BC-PEARL | peppermint-pearl-business-cards-shimmer | two 14pt white pearlescent business cards (3.5 × 2 in) printed in soft blush and charcoal: "Lumière Bridal" in a light serif with a small line drawing of a flower; the pearl shimmer visibly brightening where the light hits |
| H-bc-natural | STD-BC-NATURAL | peppermint-natural-cream-business-cards | two 14pt warm-cream uncoated business cards (3.5 × 2 in) printed in terracotta and charcoal: "Fernwood Ceramics" with a small kiln-arch mark; visible paper tooth; a graphite pencil lying beside them |
| H-an-pearl | STD-AN-PEARL | peppermint-announcement-cards-pearl-5x7 | a flat 5 × 7 in pearl shimmer announcement card printed "Clara & Mateo are engaged" in a romantic serif with a soft botanical sprig in sage, lying on its open white A7 envelope |
| H-an-natural | STD-AN-NATURAL | peppermint-announcement-cards-natural-5x7 | a flat 5 × 7 in warm-cream uncoated birth announcement: a soft printed photo of a sleeping newborn's tiny feet (no face) above "Hello, Theo" in a friendly serif; a cream A7 envelope beside it |
| H-an-kraft | STD-AN-KRAFT | peppermint-announcement-cards-kraft-white-ink-5x7 | a flat 5 × 7 in brown kraft moving announcement printed in bright white ink: "We've moved" in a bold hand-lettered style and a simple white line drawing of a house; a kraft A7 envelope beneath |
| H-an-suede | STD-AN-SUEDE | peppermint-announcement-cards-soft-touch-5x7 | a flat 5 × 7 in deep forest-green soft-touch card, dead matte: "Halden is now Halden Studio" in an elegant cream serif; a dark green A7 envelope beside it |
| H-an-edge | STD-AN-EDGE | peppermint-announcement-cards-painted-edge-5x7 | a thick 32pt bright-white 5 × 7 in graduation announcement "Ines Laurent · Class of 2026" in a crisp serif, its cut edges painted solid turquoise (edge only, face clean white), leaning back on a slate block, a white A7 envelope flat in front |
| H-an-blackedge | STD-AN-BLACKEDGE | peppermint-announcement-cards-black-edge-5x7 | a thick 32pt bright-white 5 × 7 in card "Now open · Maison Verre" in a refined black serif, black painted cut edges (edge only), leaning back on a slate block, a white A7 envelope in front |
| H-inv-pearl | STD-AN-PEARL (invitations page) | peppermint-standard-wedding-invitations-pearl-5x7 | a flat 5 × 7 in pearl shimmer wedding invitation "Eleanor & James" in a classic script and serif, details as soft grey lines, a small olive sprig; on its open white A7 envelope |
| H-inv-natural | STD-AN-NATURAL (invitations page) | peppermint-standard-wedding-invitations-natural-5x7 | a flat 5 × 7 in warm-cream uncoated wedding invitation "Sofia & Daniel" in a garden-style serif with terracotta wildflower drawings; a cream A7 envelope and a sprig of dried grass beside it |
| H-inv-kraft | STD-AN-KRAFT (invitations page) | peppermint-standard-wedding-invitations-kraft-5x7 | a flat 5 × 7 in brown kraft rustic wedding invitation printed in bright white ink "Maya & Leo" with a simple white laurel; a kraft A7 envelope beneath |
| H-inv-suede | STD-AN-SUEDE (invitations page) | peppermint-standard-party-invitations-soft-touch-5x7 | a flat 5 × 7 in black soft-touch dinner-party invitation, dead matte, "Supper at Eight" in a tall cream serif; a black A7 envelope beside it |
| H-inv-edge | STD-AN-EDGE (invitations page) | peppermint-standard-wedding-invitations-painted-edge-5x7 | a thick 32pt white 5 × 7 in wedding invitation "Amara & Felix" in a modern serif, its cut edges painted metallic gold (edge only), leaning back on a slate block, white A7 envelope in front |
| H-inv-blackedge | STD-AN-BLACKEDGE (invitations page) | peppermint-standard-wedding-invitations-black-edge-5x7 | a thick 32pt white 5 × 7 in formal black-tie wedding invitation "Charlotte & Henry" in an engraved-style black serif, black painted cut edges, leaning back on a slate block, white A7 envelope in front |
| H-gc | /greeting-cards page | peppermint-folded-greeting-cards-5x7 | a folded 5 × 7 in greeting card on 20pt black soft-touch, standing partly open like a tent on the slate (resting on its fold, stable), "Thank you" in raised gold foil script on the front; a black A7 envelope flat beside it |

## D · Postcards + rack card (4:5) — target = SKU
| id | target | stem | subject |
|---|---|---|---|
| H-pc-classic | STD-PC-CLASSIC | peppermint-postcards-16pt-matte | two 16pt 4 × 6 in matte postcards: a full-bleed landscape photograph of a misty coastal cliff, glare-free; one flat, the other face-down showing a clean printed back with a stamp box and address lines |
| H-pc-silk | STD-PC-SILK | peppermint-postcards-silk-laminate | two 16pt 4 × 6 in silk-laminated postcards with a full-bleed photo of a ceramic vase on a deep blue background; soft satin sheen |
| H-pc-suede | STD-PC-SUEDE | peppermint-postcards-soft-touch-suede | a 5 × 7 in soft-touch postcard printed with a deep black background and a single orange persimmon photograph, dead matte velvet surface, deep glare-free blacks |
| H-pc-pearl | STD-PC-PEARL | peppermint-postcards-pearl-shimmer | a 5 × 7 in pearlescent postcard printed lightly: "Spring Collection" in a delicate serif with pale lilac botanical drawings; the shimmer brightens where the light hits |
| H-pc-kraft | STD-PC-KRAFT | peppermint-postcards-brown-kraft | two 18pt brown kraft 4 × 6 in postcards printed in white ink and forest green: "Saturday Market" with a hand-drawn basket of produce; fibres and flecks visible |
| H-pc-natural | STD-PC-NATURAL | peppermint-postcards-natural-cream | a 5 × 7 in warm-cream uncoated postcard printed in two inks (charcoal and rust): a simple illustration of a coffee cup and "Fernwood Café, now roasting"; a pencil beside it |
| H-pc-rfoil | STD-PC-RFOIL | peppermint-postcards-raised-gold-foil | a 5 × 7 in black soft-touch postcard with "Grand Opening" in raised polished gold foil standing proud of the velvet surface |
| H-pc-rsuv | STD-PC-RSUV | peppermint-postcards-raised-spot-gloss | a 5 × 7 in deep plum soft-touch postcard printed with a moody photo of a perfume bottle; the bottle alone carries raised clear gloss so it looks glassy and dimensional against the matte |
| H-pc-edge | STD-PC-EDGE | peppermint-postcards-painted-edge-32pt | a thick 32pt bright-white 4 × 6 in postcard with a bold graphic print (sun shape in coral), cut edges painted solid coral; a second card leaning behind showing its edge |
| H-pc-blackcore | STD-PC-BLACKCORE | peppermint-postcards-black-core-triplex | a thick 32pt triplex 5 × 7 in postcard: white faces, black middle layer showing as a crisp black line on every edge; minimal black typography "Gallery Night"; tilted so the edge reads |
| H-pc-foil | STD-PC-FOIL | peppermint-postcards-hot-foil | a 5 × 7 in deep navy silk postcard with "Merci" hot-stamped in flat mirror-bright rose-gold foil |
| H-pc-dual | STD-PC-DUAL | peppermint-postcards-raised-foil-and-gloss | a 5 × 7 in black soft-touch postcard: raised gold foil wordmark "NOCTURNE" and a raised clear gloss starfield pattern around it |
| H-rack | STD-RACK | peppermint-rack-cards-3-5x8-5 | two 3.5 × 8.5 in high-gloss rack cards for a spa ("Salt & Cedar Spa"), full-bleed photo of stacked stones and steam, saturated gloss; one standing in a simple clear acrylic holder, one flat |

## E · Notecards, holiday, envelopes, letterhead, hang tags (4:5) — target = SKU
| id | target | stem | subject |
|---|---|---|---|
| H-note-silk | STD-NOTE-SILK | peppermint-flat-note-cards-silk | an A2 (4.25 × 5.5 in) flat note card, silk-laminated, printed deep navy with "Thank you" in white serif; a navy envelope beside it |
| H-note-suede | STD-NOTE-SUEDE | peppermint-flat-note-cards-soft-touch | an A2 flat note card on charcoal soft-touch, dead matte, with a small cream monogram "AE"; a charcoal envelope beside it |
| H-note-pearl | STD-NOTE-PEARL | peppermint-flat-note-cards-pearl | an A2 flat note card on pearl shimmer with "With love" in a soft script, blush ink; white envelope |
| H-note-kraft | STD-NOTE-KRAFT | peppermint-flat-note-cards-kraft | an A2 flat note card on brown kraft with a white-ink botanical and "thanks a bunch"; kraft envelope |
| H-note-natural | STD-NOTE-NATURAL | peppermint-flat-note-cards-natural-cream | an A2 flat note card on warm cream with a printed name "Margot Ellis" at the top in a classic serif, blank below for writing; a fountain pen cap and a cream envelope |
| H-note-blackcore | STD-NOTE-BLACKCORE | peppermint-flat-note-cards-black-core | an A2 thick 32pt triplex note card with a black middle layer on every edge, minimal black monogram "JN"; tilted on a slate block so the edge stripe reads; white envelope |
| H-note-edge | STD-NOTE-EDGE | peppermint-flat-note-cards-painted-edge | an A2 thick 32pt white note card with painted turquoise edges (edge only), "Merci" in turquoise serif; white envelope |
| H-hol-natural | STD-HOL-NATURAL | peppermint-business-holiday-cards-natural | a flat 5 × 7 in warm-cream holiday card printed with a simple green fir branch and "Season's greetings from Fernwood"; cream A7 envelope |
| H-hol-kraft | STD-HOL-KRAFT | peppermint-business-holiday-cards-kraft | a flat 5 × 7 in brown kraft holiday card printed in white ink with snowflakes and "Happy Holidays"; kraft envelope, a small sprig of pine |
| H-hol-pearl | STD-HOL-PEARL | peppermint-business-holiday-cards-pearl | a flat 5 × 7 in pearl shimmer holiday card with "Joy" in a tall serif, soft silver-grey star illustration; white envelope |
| H-hol-suede | STD-HOL-SUEDE | peppermint-business-holiday-cards-soft-touch | a flat 5 × 7 in deep forest-green soft-touch holiday card, dead matte, "Merry & Bright" in cream serif; a dark green envelope |
| H-env-opaque | STD-ENV10-OPAQUE | peppermint-no10-business-envelopes-opaque | two #10 business envelopes (4.125 × 9.5 in) in thin bright-white smooth paper, a small navy logo "HALDEN STUDIO" and three lines of return address top-left; one flap open showing the inside; thin paper, correct #10 proportions |
| H-env-linen | STD-ENV10-LINEN | peppermint-no10-envelopes-linen | a #10 envelope in white linen-finish paper (woven texture visible) with a deep green return address "Marlowe & Pine"; overlapping a matching linen letterhead sheet |
| H-env-a | STD-ENV-A | peppermint-a7-a2-return-address-envelopes | an A7 and an A2 envelope in natural cream with a printed charcoal return address top-left "The Abernathys · 14 Linden Row"; flaps closed; one slightly overlapping the other |
| H-lh-opaque | STD-LH-OPAQUE | peppermint-letterhead-70lb-opaque | a single 8.5 × 11 in sheet of thin bright-white text-weight letterhead (writing paper, ~0.1 mm, gently curling, NOT card) with "HALDEN STUDIO" letterhead in navy at the top and a few soft grey lines of letter text; a matching #10 envelope partly under it |
| H-lh-linen | STD-LH-LINEN | peppermint-letterhead-70lb-linen | a single 8.5 × 11 in thin linen-finish letterhead sheet (fine woven texture, writing paper, NOT card) with "Marlowe & Pine" letterhead in deep green and a few soft grey lines of letter text, one corner lifted slightly to show it's thin paper; a folded copy in thirds beside it |
| H-tag-silk | STD-TAG-SILK | peppermint-hang-tags-silk | three 2 × 3.5 in silk-laminated hang tags printed deep teal with a white logo "Kōen Apparel", each with a drilled 1/8 in round hole near the top, NO string |
| H-tag-suede | STD-TAG-SUEDE | peppermint-hang-tags-soft-touch | two 2 × 3.5 in black soft-touch hang tags, dead matte, white wordmark "ASHBY & OAK", drilled hole, no string |
| H-tag-kraft | STD-TAG-KRAFT | peppermint-hang-tags-kraft-white-ink | three 2 × 3.5 in brown kraft hang tags printed in white ink "Small Batch" with a simple bee mark, drilled hole, no string; resting on a folded oatmeal linen cloth on the slate |
| H-tag-natural | STD-TAG-NATURAL | peppermint-hang-tags-natural-cream | two 2 × 3.5 in warm-cream uncoated hang tags printed in rust "Hearth Candle Co.", drilled hole, no string; a small amber glass candle jar beside them |
| H-tag-foil | STD-TAG-FOIL | peppermint-hang-tags-hot-foil | two 2 × 3.5 in black silk hang tags with "MAISON" hot-stamped in flat mirror-bright gold foil, drilled hole, no string |
| H-tag-rsuv | STD-TAG-RSUV | peppermint-hang-tags-raised-spot-gloss | two 2 × 3.5 in black soft-touch hang tags with a raised clear gloss leaf pattern, glassy and dimensional, drilled hole, no string |
| H-tag-dual | STD-TAG-DUAL | peppermint-hang-tags-raised-foil-and-gloss | two 2 × 3.5 in navy soft-touch hang tags with a raised gold foil wordmark "Odile" and raised clear gloss arcs, drilled hole, no string |
| H-tag-blackedge | STD-TAG-BLACKEDGE | peppermint-hang-tags-black-edge | two thick 32pt white 2 × 3.5 in hang tags with black painted cut edges, a black serif wordmark "Fieldhouse Bindery", drilled hole, no string |
