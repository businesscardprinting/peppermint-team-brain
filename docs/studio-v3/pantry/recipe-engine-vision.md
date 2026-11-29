# Peppermint Studio: the Pantry & Recipe engine (vision + plan)

*From Austin, 5 Oct 2026 ~01:30 Berlin, after test-bench round 1. His words are condensed; the plan is Claude's.*

## Austin's vision
- **Every finish is the star of its own show:**
  - the tooth of the paper;
  - the debossed *pillow* of letterpress;
  - the shimmer and shine of foil or spot UV;
  - the depth of a blind deboss or emboss.

  Each element shines on its own, then they come together as a cast, "a masterpiece of a film or a play".
- **That's the essence of Print Peppermint.** The right material with the right print method, finish, curated Pantone and type: an orchestra, super-coordinated.
- **Typography must be interesting, unique, creative and fun.** Not the same few free fonts on repeat. The whole Google Fonts library is enough *if* the Opus orchestrator can scan it efficiently and pick the right face for the job.
- **Research like a human designer.** Designers had shelves of books; now the internet. Build a catalogued, coded library of references and pull from it per brief. Austin is fine with feeding a font picture as a seed reference at render time: "it does a good job of curbing and steering the image model."
- **Kive-style @ingredients.** Everything lives in the pantry as high-res references:
  - papers (GF Smith Colorplan…);
  - foils (CHENHUI 171M…);
  - PMS chips;
  - typography;
  - monograms;
  - textures.

  A prompt composes them: "business card with @Colorplan New Blue, @CHENHUI 171M, @PMS 247U". That's a **recipe**.
- **The digital chef.** Every cook uses the same ingredients (salt, pepper, oil); the difference is proportion, restraint and focus. The Studio should cook a private-chef masterpiece for each customer, whatever they print: invitations, stickers, boxes, cards, pocket folders. Over time we get smarter at recipes.
- **Purpose:** help people go into the world with a tangible piece of their brand. As things get more digital, the niche is the physical, atom-based reality ("Tangible", or "Atoms").

## What already exists (checked 5 Oct, live DB)
| Ingredient | In the DB | Used by photo-first today? |
|---|---|---|
| Paper swatches | `sn_reference_assets` SWATCH_FLAT: 362; `sn_catalog_substrates`: 453 (409 with `swatch_url`) | **No.** Hero renders send `refs: []` |
| Foil macros | FINISH_MACRO: 241; `sn_catalog_foils`: 263 (238 with swatch) | **No** |
| Inks / PMS | `sn_catalog_inks`: 1,074 | Only as words |
| Finish knowledge | `sn_finish_kb`: 22 entries | Partly, as words |
| Type | 26 Pangram families (`fonts.library = pangram_licensed`) | Passed as a raw name string inside JSON ("Typography: {…}"). The image model never *sees* the face |
| Scene sets | 14 | Yes |

So most of the pantry is already stocked. **The renderer just isn't using it.** This is the cheapest big win on the table.

## New: the Google Fonts type pantry (built 5 Oct)
- The pantry file `gf-pantry.jsonl` (330 KB; too big for this project, which is at its size cap) is in the Cowork outputs `recipe-lab/` folder, and PF-RECIPE-1 loads it into a Studio table. It's rebuildable any time from Google's public fonts metadata and tags CSV. It holds **1,231 Latin open-source families** with:
  - Google's own expressive tags (loud, rugged, vintage, sophisticated, calm, playful…, weighted 0–100);
  - classification (Fat Face, Woodtype, Didone, Stencil, Inline, Upright Script…);
  - Google's quality scores;
  - popularity rank;
  - weights and axes;
  - a print-risk flag (hairline scripts and didones → ink, or a large cap in foil).
- `pick.py` turns a brief's mood into a scored shortlist. It skips the 40 most-used faces so we stop looking like everyone else.
- **Demo** for "rock-and-roll Berlin club wedding": 24 faces including Alfa Slab One, Rye, Fascinate Inline, Bungee Inline, Monoton, Rubik Dirt and Emblema One (`outputs/type-pantry-wedding-shortlist.jpg`).
- **Opus picks 1–2 from the shortlist** and says why. Then the server renders a specimen of the actual words in that face and hands it to the image model as a reference image.
- **Licensing:** every face is OFL, so print, logos and commercial use are fine. Per `type-library-v1.md` §6, we render our **own** specimens and don't scrape Creative Market (its terms forbid scraping). Pinterest and Fonts In Use stay link-only inspiration.

## The plan
1. **PF-RECIPE-1 (Lovable):**
   - ingredients become labelled seed references on every hero render: the paper swatch, the finish macro, the type specimen, a PMS chip and the monogram;
   - every finish is the star: tactile language per finish plus one raking-light macro "finish hero" view;
   - the type pantry with Opus choosing;
   - a `recipe.composed` log;
   - clean prompts, with no raw JSON.
2. **Recipe book:** sessions the test bench grades SHIP (and orders that convert) are saved as recipes. The director sees the top 3 relevant ones as exemplars. It's the chef's notebook and it grows every day.
3. **Fill pantry gaps with agents:**
   - letterpress pillow, blind deboss and emboss, spot UV, edge-paint and duplex macros: generate a curated set once, then Austin approves them;
   - monogram starter shapes;
   - Pantone chips rendered from the hex values.
4. **Test bench:** it grades tactility and typography as their own axes from now on (rubric v2), so we can see whether the recipes move the needle.
