# Paper library fill: status (2026-10-02, updated 2026-10-12)

**Goal:** every stock on printpeppermint.com/paper has a correct, on-brand swatch photo, and none are broken.

## 12 Oct 2026: hero fan clipped on range pages (PAPER-FAN-2)
- **Austin** (screenshot /paper/gmund-bio-cycle): the big hero fan is cut off by a hard edge above the Mill / Colours / Weights / Surface row; looks accidental. Either a thin divider or move the specs down so the full rounded corners show; his call was "either way".
- **Cause:** `src/components/paper/range-fan.css` (already carries PAPER-FAN-1): non-small `.paper-range-fan` is a fixed 440px (260px <640px) with `overflow: hidden`; cards rotate ±26° around bottom centre and then `translateX(±34%)`, which also pushes the outer cards down, lowest corner ~470px. So PAPER-FAN-1 alone does not fix this.
- **Pick (both):** full fan always visible (geometry-sized box, no vertical clip, no page horizontal scroll) + ~56/32px gap + 1px `--color-border` hairline above the spec row. Small "By mill" fans untouched.
- **Sent:** PAPER-FAN-2 `umsg_01m4qb0rsvfqs85d98rnc2a5gf` (12 Oct ~05:5x UTC, BUILD, wait=false), queued behind I18N-2.
- **Next:** check preview /paper/gmund-bio-cycle + a Colorplan, Gmund Cotton and single-swatch range at 1440 and 390, light and dark. Ships with Austin's publish alongside PAPER-FAN-1.

## 12 Oct 2026: "By mill" fan thumbnails (PAPER-FAN-1)
- **Austin asked** whether the fanned paper bundles under "By mill" are meant to have images that don't fill the cards. **Verdict: a bug, not intent.**
- **Causes (live CSS `RangeFan-*.css`, screenshots at 2x):** (1) `object-fit: contain` with border/radius on the `<img>`, so mixed-aspect photos float in empty outlined 4:3 frames (Colorplan sheets are portrait 1078×1431 → thin strips); (2) many sources are sheet-on-backdrop scene photos, so black/white backdrop wedges show inside the cards (Gmund rows worst); (3) `.paper-range-fan-small` only changes height to 140px and keeps the 760×440 geometry, so cards clip at the bottom, and the fixed nth-child angles make 1–3-image ranges (8 of 40) look half-built.
- **Sent:** PAPER-FAN-1 `umsg_01m4q5zktqew1tkreby33y9e9g` (12 Oct ~04:35 UTC, BUILD, wait=false): card wrapper with overflow hidden, `object-fit: cover` + ~1.35 centre zoom so only paper shows, soft shadow, small-fan geometry re-tuned, angles computed from index/count, single image = one straight card. No data or URL changes. Built 04:43, unpublished.
- **Next:** check the preview "By mill" section at 1440 and 390 (Colorplan, Gmund Cotton, Gmund Colors, Sirio Color, Cordenons, house stocks). Needs Austin's publish. Longer-term idea: generate flat centre-cropped swatch tiles server-side (see inbox note 2026-10-12-paper-fan-swatch-crops).

## Audit (live page, 07:20 Berlin)
- 209 stocks. 52 had no image; 4 were broken (Gmund Urban Black/Dust/Grey/Powder → 400). All other 153 return 200.
- 32 Gmund Colors Matt images are 306×236 thumbnails (soft at 640 px). Not touched in this pass; candidate for a later upgrade.

## What was done
1. **Gmund Urban (4):** the files existed at `refs/paper/specialist/gmund-urban-architect-*.jpg`. Updated `substrates.swatch_url` and the 4 `sn_reference_assets` rows directly (SQL). The live pages still show the old path, so the directory reads from another source: Lovable is told to find it and repoint (Part 0 of the prompt).
2. **Constellation Jade (7): real mill photos.** E02 Satin, E43 Laser, E46 Onda, E49 Country, E54 Armadillo are official Fedrigoni flats (`specialpapers.fedrigoni.com/wp-content/uploads/2021/09/CONST_JADE-*.jpg`, 2362×3543, resized to 1280×1920). E27 Spring is from the ArtProgressive shop (cropped to remove a warm spot); E53 Lizard from netuno24.eu. These two are third-party merchant photos: swap for owned shots when we photograph the sample book.
3. **House stocks (41) generated with Nano Banana Pro (Higgsfield, 2K, 4:3).** Every prompt was conditioned on an existing library photo for composition and light (Gmund Cotton Max White = light sheet on black; Materica Pitch = dark sheet on light grey) and used the production notes from each stock's own page for material physics (soft-touch is never velvet, the 32pt black is dyed through, the triplex core shows, etc.). First pass was 41; 7 were regenerated (rigid box, soft-touch 32pt, triplex black core, bamboo, clear acrylic, gunmetal, vellum). Brushed rose gold replaces the old 420×149 image. About 115 credits spent.
4. **Rehost + wiring sent to Lovable** (`umsg_01m3xjngctfdmavraayy87xn64`, 2026-10-02 ~07:55 Berlin, wait=false). The zip with manifest is on Higgsfield CDN: `https://d2ol7oe51mr4n9.cloudfront.net/user_351ha6yt89GsFn7MyJYDu9ug765/14a19849-3e6c-43a0-aa4c-a521dd8ccbe6.zip`. Storage paths: `ai-visualizer/refs/paper/house/<slug>.jpg`, `ai-visualizer/refs/paper/constellation_jade/<eXX_name>.jpg`.

## Lovable result (checked 10:25 Berlin)
- Done in the preview, **not published**. 204/209 cards have working images (only the 5 Colorplan rows lack one), all 48 files verified byte-for-byte in storage, `swatch_url` set on all 48 rows, rose-gold SWATCH_FLAT ref repointed.
- Root cause of the Gmund Urban miss: /paper reads a generated file (`src/data/papers/papers.generated.ts`, built by `bun run paper:data` from `supabase/functions/_shared/paper-registry.ts`). The generator now overlays `substrates.swatch_url`, so the table is the single source of truth for directory photos (re-run `paper:data` after changing it). SEO head snapshot paths fixed too.
- Lovable flagged: the Cotton 32pt page lists "Thermography" as a technique, which breaks the no-thermography rule. Left untouched.
- Live site still shows the old state until Austin publishes.

## Open decisions for Austin
- **5 Colorplan rows aren't real Colorplan shades** (Beauty Coral, Bright Orange, Mid Blue, Rose Quartz, Sand; 4 weights each = 20 rows). shop.gfsmith.com returns "Not Found" for all five and they're not in the 50/50, Extracted or renamed lists. Likely sources: Sand = Papier Direkt's name for Colorplan **Mist**; Rose Quartz is a **Stardream** colour; Bright Orange ≈ **Mandarin**; Mid Blue may be a slip for **Mid Green**; Beauty Coral appears only on printpeppermint.com. Options: deactivate and 301 to the real shade, or rename them to Stardream etc. Their pages currently claim to be G.F Smith Colorplan.
- **Realism check** of the 41 generated house swatches (contact sheet in the chat). Once approved, register them in `sn_reference_assets` as `source=house-generated, license=generated` so Studio/Gus gets them as SWATCH_FLAT refs.
- Optional: replace the 32 Gmund Colors Matt thumbnails with full-size images.

## Generated image sources (Higgsfield job → stock)
Prompts are in `claude/materials/paper-fill-2026-10-02/prompts.py` style: a shared frame + a per-stock MATERIAL line; see the Lovable prompt doc next to this file.
