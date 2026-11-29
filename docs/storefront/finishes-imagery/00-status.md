# Finishes imagery (FINISHES-IMAGERY-1): 00-status

Owner: this Cowork chat (Austin, 10 Oct 2026). Lane: storefront imagery, Finishes section only. Mega-menu imagery (`claude/mega-menu-imagery/`) is a separate lane and was not touched.

## Brief (Austin, 10 Oct)
Finishes images were off-brand: light backgrounds, inconsistent, not showing what each page teaches (the die-cut page showed one die cut out of four; foil pages repeated the same macro in different colours; emboss shots looked AI). Wanted: dark background, the editorial black stone plinth, consistent like one series, a unique teaching subject per image. Foil ideas he named: raised (Scodix-type) foil, hot foil, foil on laminate, matte laminate vs uncoated, foil + emboss, foil + deboss, multiple foils over each other. Tool: Higgsfield, Nano Banana Pro.

## Shipped
- **75 images** (15 pages × hero 21:9 + 4 gallery tiles 4:5), Higgsfield `nano_banana_pro` 2K, all referenced to one empty-set frame (job `efa9d7fe-adf2-40bf-95d5-986d7957b3d5`) so plinth, void and light match. Abstract marks only, no type. Two QC passes; 18 rerolls for crinkled foil, cards balanced on edge, sculpture-deep emboss, look-alike comparisons. ~190 Higgsfield credits (1,253 → ~1,060).
- **Review page (all picks, by page, with captions):** https://claude.ai/artifact/EG2LTVHzEfnc8sDFZMh4pg
- **Lovable build sent** 10 Oct ~04:00 UTC, message `umsg_01m4hzbwwhezhv4pvwk5zycbc8`: rehost to `ai-visualizer/finishes/v2/<key>` (png + 1600/800 webp), swap heroes, galleries (blind-deboss goes 2 → 4), hub cards, og:image, alt text and caption chips. No publish. The full manifest (source URL, alt, chips per slot) is in that message.
- **Rule recorded:** photo plates kit now has **plate 9 "plinth"** (`claude/brand/te-style-juice/photo-plates.md`), overriding the kit's no-stone rule for Finishes and quote renders, with the set reference and the foil-crinkle gotcha.

- **Build done** 10 Oct ~05:10 UTC, commit `f5f82ac`, 7.7 Lovable credits. All 75 rehosted (+150 webp), 225 objects return 200; Lovable's tests (11) and browser checks (15 pages, hub, lightbox, 320px) green. New `src/data/finishes/imagery.ts` + folder `AGENTS.md`; root `AGENTS.md` pruned to ~5 KB.
- **Preview checked by this chat** (built-in browser, 1024px, 2x): custom shapes, foil stamping, blind deboss all show the new hero + 4 gallery tiles with caption chips and new alt text; files are true 800/1600 px webp. Gallery tiles are lazy-loaded (blank for ~1 s on fast scroll, then fill). Hero crops to the viewport (object-cover), not a fixed 21:9 box; subject stays centred.

## Pending
- **Austin: publish** (Austin-only). Default if silent: nothing publishes.
- Weak spots Austin may want re-rolled: `fe-1` (silver edges faint), `gsc-1` (mirror gold shows cotton texture), `fm-4` (cards propped upright), `el-hero` (emboss vs deboss subtle).

## Next step
Austin's verdict on the review page → re-roll any named slots (same plate 9 reference) and send one small Lovable swap; then the side ideas in the inbox (mega-menu thumbnails, product pages).
