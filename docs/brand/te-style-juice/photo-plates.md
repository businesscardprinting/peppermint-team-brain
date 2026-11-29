# Peppermint photo plates (v1, 9 Oct 2026; plate 9 added 10 Oct)

Eight fixed photo setups ("plates"), plus plate 9 (plinth) for the Finishes section and quote renders. Every product image on the site uses one of them, so the range reads as one family and pages get rhythm instead of the same black-slate shot on repeat. Approved by Austin 9 Oct 2026 for a pilot (12 images, he reviews them himself). Owner: art direction. Source: `claude/brand/te-style-juice/`.

## Rules for every plate

**The one idea.** The product is the only colour in the frame. Backdrop, light and props stay quiet.

**Reference handling.**
- Seed with a REAL photo of the job (site image, case study, Austin's own photo). The reference is used only for the object: artwork, stock, finish, edge, die line. Never for backdrop, light or angle.
- The prompt says: reproduce the artwork exactly; do not redraw, re-letter or add text.
- The Peppermint pinwheel is never trusted to the model. If our mark appears, composite it from `printpeppermint.com/favicon.svg` afterwards (per-material treatment: foil gradient, engraved steel, burn on wood, ink multiply on paper).
- Small text the model garbles gets composited from the real file, or the shot is rejected.

**Model.** Higgsfield `nano_banana_pro`, 2k, image-to-image with one `image_references` seed. One seed per job; a second seed only for a second piece of the same job.

**Prompt order (always).** 1 organizing idea (one sentence) → 2 object from the reference, exactly → 3 scene and composition → 4 camera → 5 backdrop → 6 light → 7 material physics → 8 palette (three values max) → 9 forbidden list.

**Global forbidden list (paste on every prompt).** text overlays, captions, labels, watermarks, extra logos, invented text, duplicated words, slate, stone, plinths, marble, wood tables (unless the plate says so), props not named in the prompt, gradients on the product, glow, bevel, chrome shading, inner shadows, lens flare, bokeh lights, sparkles, god rays, vignette, warm or yellow colour cast, plastic-looking skin, extra fingers, jewelry, tilted horizon. *(Plate 9 drops "slate, stone, plinths": the stone plinth is its set.)*

**Production truth (the pressman's checks).** Reject on sight:
- painted edge drawn as a printed border on the face (edge colour lives only on the thickness);
- hot foil that looks like gold leaf (crinkles, flakes, texture); hot foil is a smooth continuous film with crisp edges, slightly pressed in;
- letterpress or deboss with no visible impression under raking light;
- duplex or triplex plies that don't line up, or a seam shown where there is none;
- rounded corners or die lines that differ from the real job;
- the wrong thickness (32pt ≈ 0.8 mm, 48pt ≈ 1.2 mm; a card should never look like a tile).

**Captions.** Never baked into the image. The site sets them in HTML, bottom-left, lowercase, small: `client or build code · one literal spec line` (e.g. `tusk · blind deboss, black letterpress` or `HF-32 · hot foil on 32pt cotton`). No marketing words. For design explorations with invented brands, the caption names the build, never the fake brand.

**Files.** `plate-<plate>-<subject>-<aspect>.jpg`, long edge 2400 for the master, web copies at 1600 / 800 WebP. Alt text describes the object and finish in one sentence.

**Dark twin.** A catalogue-plate image can get a second render on graphite (#2B2926) for the site's dark mode, served with `<picture>` + `prefers-color-scheme`. Optional; tiles first.

**The four judges.** Before anything ships: would a Pentagram art director, an SF engineer, a young letterpress designer and a grumpy offset pressman all accept it? If one would say "AI", it's out.

---

## 1. catalogue: the product tile

- **Use for:** every product tile, "choose your card", Google Shopping images, product page first image.
- **Backdrop:** seamless matte paper sweep, warm putty `#E4E0D9`, no horizon line, no texture. Dark twin: graphite `#2B2926`.
- **Camera:** table height, 8–12° above, perfectly front-on and symmetrical. 100 mm, f/11, all sharp.
- **Composition:** one card standing upright, face to camera, leaning back about 10° against a short stack (8–40) of the same cards lying flat behind it. Single-piece products (metal, NFC): a stack of 5. Product width 34–40% of frame; centred horizontally; base sits at 62% of frame height; empty space above.
- **Aspect:** 4:3 for tiles, 1:1 for Shopping, 16:9 for wide bands. Same scale across a grid.
- **Light:** one very large soft overhead source, gentle top-to-bottom falloff on the sweep, a short soft contact shadow under the stack. No rim light.
- **Template:**
  > Organizing idea: a business card photographed like a new instrument in a design-led catalogue: one object, a lot of air, total calm. Use the reference ONLY for the object: {OBJECT}. Reproduce the card artwork exactly; do not redraw, re-letter or add text. Scene: {STACK_SCENE}. Composition: camera at table height about 10 degrees above, perfectly front-on and symmetrical, product centred, about {WIDTH}% of frame width, its base at about 62% of frame height, empty space above. Background: seamless matte warm putty-grey paper sweep (hex E4E0D9), no horizon line, no texture, no props. Lighting: one very large soft overhead light, gentle top-to-bottom falloff on the backdrop, a short soft contact shadow under the stack. Materials: {PHYSICS}. Palette: putty grey plus {PRODUCT_COLOURS}. 100mm lens, f/11, everything sharp. Forbidden: {GLOBAL_FORBIDDEN}.
- **Plate forbidden:** rim light, dramatic shadows, hands.

## 2. drawing: dead flat from above

- **Use for:** material library, guides, spec close-ups, proofs-in-context, letterhead and flat stationery.
- **Backdrop:** matte cool pale grey `#D9DADC`.
- **Camera:** perfectly orthographic overhead, zero perspective, edges parallel to the frame.
- **Composition:** one piece, centred, 70–75% of frame width (cards) or 60% of frame height (sheets).
- **Light:** one low raking soft light from upper left at 10–15° so deboss, letterpress and paper tooth read; a thin soft shadow along the lower-right edge showing thickness.
- **Aspect:** 4:5 or 1:1.
- **Template:**
  > Organizing idea: the piece as an industrial-design drawing: dead flat, dead square, every millimetre honest. Use the reference ONLY for the object: {OBJECT}. Reproduce the artwork and all text exactly; do not invent text. Scene: the single piece lying perfectly flat, face up, edges parallel to the frame, centred, filling about {WIDTH}% of the frame. Camera: perfectly orthographic overhead, zero perspective. Surface: matte cool pale grey seamless (hex D9DADC). Lighting: one low raking soft light from the upper left at about 12 degrees so {RELIEF} reads as soft shadowed relief and the paper tooth is visible; a thin soft shadow along the lower-right edge showing the thickness. Materials: {PHYSICS}. Palette: pale grey plus {PRODUCT_COLOURS}. Forbidden: hands, perspective tilt, {GLOBAL_FORBIDDEN}.

## 3. scale: in a hand, on black

- **Use for:** hub heroes, social, anything where size, thickness or "how it feels" matters.
- **Backdrop:** pure black void `#0B0B0C`, no floor.
- **Camera:** 85 mm, f/8, eye level with the piece, piece square to camera.
- **Composition:** a real hand enters from lower right and holds the piece, thumb on the lower-left corner. Piece centred, 40–50% of frame width (cards) or 55% of frame height (invitations, sheets). Hand stays in the lower right third.
- **Hand:** natural skin with pores, short clean nails, sheer nude polish, no rings, no sleeve. Same hand style across the site.
- **Light:** one soft key from upper left; a thin rim on the top edge so painted or foiled edges read as a fine line.
- **Aspect:** 4:5 (tiles, social) or 16:9 with the hand on the right third (hub heroes).
- **Template:**
  > Organizing idea: the piece held like a beloved pocket instrument, a quiet hand on a black void. Use the reference ONLY for the object: {OBJECT}. Reproduce the face exactly; do not redraw or invent text. Scene: a real woman's hand, natural skin with visible pores, short clean nails with sheer nude polish, enters from the lower right and holds the single piece {ORIENTATION}, face square to camera, thumb on the lower-left corner. {EDGE_NOTE} Background: pure black void, no floor. Lighting: one soft key from the upper left, a thin rim catching the top edge. Composition: piece centred, about {WIDTH}% of frame width. 85mm, f/8, piece fully sharp. Materials: {PHYSICS}. Palette: black plus {PRODUCT_COLOURS}. Forbidden: rings, jewelry, watches, sleeves, extra fingers, {GLOBAL_FORBIDDEN}.

## 4. family: the range, knolled

- **Use for:** hub pages, the sample pack, comparison tables, packaging kits, wedding suites.
- **Backdrop:** pale warm white `#EDECE8` (flat lay) or putty `#E4E0D9` (front row).
- **Camera:** two variants. Flat lay: directly overhead. Row: front-on, 30° above.
- **Composition:** every piece parallel, exactly equal gaps, grouped by size (big left, small right, or a grid), generous margins (at least 12% each side). Nothing overlaps unless a piece physically sits in or on another.
- **Light:** soft diffuse overhead daylight, very soft short shadows, neutral white balance.
- **Aspect:** 16:9 (hub heroes), 4:3.
- **Template:**
  > Organizing idea: the whole family laid out like a product system on a lab bench, a knolled catalogue spread. Use the reference ONLY for the objects: {OBJECTS}. Keep every mark, word and colour exactly as in the reference; do not add text. Scene: {ARRANGEMENT}, exactly equal gaps, all pieces parallel, wide margins. Camera: {CAMERA}. Surface: seamless matte {SURFACE} paper (hex {HEX}), no texture. Lighting: soft diffuse overhead daylight, very soft short shadows, neutral white balance. Materials: {PHYSICS}. Palette: {SURFACE_NAME} plus {PRODUCT_COLOURS}. Forbidden: overlapping pieces, scattered or random placement, {GLOBAL_FORBIDDEN}.

## 5. stage: graphite fade

- **Use for:** launches, foil and holographic heroes, anything that needs one big highlight.
- **Backdrop:** polished graphite floor; cyclorama falling from near-black at top to a pale silver horizon band behind the product.
- **Camera:** front, 20–30° above the floor, 120 mm, f/11.
- **Composition:** product centred, 35–40% of frame width, soft mirror reflection of its front edge, lots of dark space above.
- **Light:** one overhead strip softbox giving one clean highlight across the foil.
- **Aspect:** 16:9.
- **Template:**
  > Organizing idea: the piece presented like a hero instrument on a glossy stage, graphite fading into pale light. Use the reference ONLY for the object: {OBJECT}. Reproduce the artwork exactly; add no text. Scene: one piece {POSE} on a polished dark graphite surface, a soft mirror reflection of its front edge. Background: smooth tonal fall from near-black at the top to a pale silver-white horizon band behind the piece. Lighting: one overhead strip softbox, one clean highlight across {FINISH}. Composition: centred, about 38% of frame width, true proportions and correct perspective. 120mm, f/11. Palette: black, graphite plus {PRODUCT_COLOURS}. Forbidden: {GLOBAL_FORBIDDEN}.

## 6. lab: under test

- **Use for:** "how we check" pages, proofing and quality pages, tech clients.
- **Backdrop:** out-of-focus pale grey acoustic foam wedges filling the frame.
- **Camera:** front-on, eye level, 100 mm, f/4.
- **Composition:** piece upright in a small machined aluminium clamp on a thin rod, centred, 50–55% of frame width.
- **Light:** soft frontal top light.
- **Aspect:** 4:5.
- **Template:**
  > Organizing idea: the piece as an object under test, mounted like a microphone in an anechoic chamber. Use the reference ONLY for the object: {OBJECT}. Reproduce the face exactly; no invented text. Scene: the single piece upright in {ORIENTATION} orientation, held at its bottom edge by a small minimal clamp of machined brushed aluminium on a slim rod. Background: out-of-focus pale grey acoustic foam wedges filling the frame. Camera: front-on, eye level, piece square to camera, centred, about 55% of frame width. Lighting: soft frontal top light. 100mm, f/4. Materials: {PHYSICS}. Palette: pale grey, aluminium plus {PRODUCT_COLOURS}. Forbidden: logos on the clamp, {GLOBAL_FORBIDDEN}.

## 7. world: the story set

- **Use for:** case studies and campaigns only, 2–4 new worlds a year. Never the catalogue, never a product tile.
- **Backdrop:** a real place that belongs to the client's story (forest, studio, bar, desert), built in camera, not fantasy.
- **Camera:** low, 20–30° above the surface, three-quarter front, 50–85 mm, shallow depth.
- **Composition:** piece in the centre third, sharp; world falls into soft focus.
- **Light:** one motivated natural source.
- **Aspect:** 16:9.
- **Template:**
  > Organizing idea: the piece placed in its own world, a cinematic still where the product lives in {PLACE}. Use the reference ONLY for the object: {OBJECT}. Reproduce the artwork exactly. Scene: {SCENE}. Camera: low, about 25 degrees above the surface, three-quarter front, piece in the centre third. Lighting: {MOTIVATED_LIGHT}. Depth: background softly out of focus, piece sharp. Palette: three values: {PALETTE}. Forbidden: fantasy lighting, {GLOBAL_FORBIDDEN}.

## 8. build: the exploded view

- **Use for:** duplex, triplex, NFC inlays, boxes, education and guides.
- **Backdrop:** putty `#E4E0D9`.
- **Camera:** front three-quarter, about 25° above.
- **Composition:** the layers float apart vertically with equal gaps, perfectly parallel; the finished piece sits below them. Tall, centred, 40% of frame width.
- **Light:** large soft overhead light; each layer casts a faint soft shadow.
- **Aspect:** 4:5.
- **Template:**
  > Organizing idea: an exploded view showing how the piece is built, calm as an engineering diagram, but photographed. Use the reference for material and colour only: {OBJECT}. Scene: {LAYERS} floating apart vertically with equal gaps, perfectly parallel, centred; below them the finished piece {FINISHED_NOTE}. Background: seamless warm putty-grey paper (hex E4E0D9). Lighting: large soft overhead light, each floating layer casts a faint soft shadow on the backdrop. Palette: putty grey plus {PRODUCT_COLOURS}. Forbidden: arrows, labels, {GLOBAL_FORBIDDEN}.

## 9. plinth: the finishes set (Austin, 10 Oct 2026)

- **Use for:** every image in the Finishes section (`/finishes` hub and all finish landing pages: heroes and "Start with the finish" galleries). Also the default for quote renders (no render, no send) as before.
- **Austin, 10 Oct:** finishes images "need a dark background, our editorial stone plinth, and some consistency in the shot and some uniqueness in what each image is supposed to be showing." This plate **overrides the global forbidden list's "slate, stone, plinths"** for the finishes section and quote renders only.
- **Set reference (always attach):** Higgsfield job `efa9d7fe-adf2-40bf-95d5-986d7957b3d5` (empty honed black basalt slab on charcoal void, 4:5). Pass it as `image_references` with "use the reference ONLY for the set"; use it for 21:9 heroes too (the 21:9 empty-set render had a purple cast and studio panels).
- **Backdrop:** low wide slab of honed black basalt, eased edges, fine matte grain; seamless charcoal-black void behind, no horizon.
- **Camera / light:** 100 mm macro, f/11, 30–45° above, three-quarter front; one large soft key upper left, 5500K neutral, plus a low ~15° rake so impressions, edges and tooth read; faint white bounce right.
- **Aspect:** gallery tiles 4:5; heroes 21:9.
- **Subject rules:** one subject per slot that teaches that page (a comparison, a macro, a build); abstract marks only, no type or logos; every card lies flat or on a flat stack (models balance cards on edge: say "lies FLAT" for comparisons).
- **Known model failure:** Nano Banana Pro draws mirror foil on cotton as crinkled leaf. Put "perfectly smooth continuous mirror film" in every foil prompt; on cotton a slight paper-tooth texture is real, crinkle is not.
- **Shot list, prompts and picks (v1, 75 images):** `claude/storefront/finishes-imagery/00-status.md`.

---

## Which plate where (first pass)

| Surface | Plate |
|---|---|
| "Choose your card" tiles, product tiles, Shopping | catalogue (all tiles in one grid use the same composition and scale) |
| Product page gallery | catalogue first, then drawing, then scale |
| Hub heroes | family or scale, alternating hub to hub |
| Material library, guides, letterhead | drawing |
| Foil and holographic launches | stage |
| Proofing and quality pages | lab |
| Case studies, campaigns | world (plus the job's own real photos) |
| Duplex, triplex, NFC, boxes explained | build |
| Finishes section (hub + every finish page), quote renders | plinth (plate 9) |
