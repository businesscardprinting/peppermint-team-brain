# Glass lens hover (iris.international-style loupe) · status

Owner lane: storefront / Speed Team rules apply. Started 11 Nov 2026 (Cowork, Austin chat "iris.international glass hover").

## What iris.international actually does (checked 11 Nov from their live bundles)
- Next.js site, custom React components, no plugin.
- The "VIEW" lens over the image accordion is a **three.js WebGL canvas** (lazy-loaded) that distorts the photo around the cursor; a small 86 px DOM disc with an SVG gradient rim + "VIEW" label rides on top.
- Their glass buttons/menu use the open-source **React Bits `GlassSurface`** pattern: SVG `feDisplacementMap` run three times (R, G, B at slightly different scales = the rainbow fringe), applied with `backdrop-filter: url(#filter)`. That only works in Chromium; Safari, Firefox and every iPhone get a plain frosted blur (their own code sniffs the browser).
- They switch the heavy effects off for touch / screens ≤1024 px (`isConstrainedGpu`). So on an iPhone their site doesn't show it either.

## Our version
- Prototype (private artifact): https://claude.ai/artifact/2cSok3Z6qMt7Hvmuu7AFLo. Real Peppermint photos, two presets, live sliders. Tested headless in Chromium (WebGL2), lens renders correctly.
- Approach: one tiny WebGL canvas the size of the lens, drawn only on hover; no dependencies (~4 KB); works in Chrome, Safari and Firefox; press-and-hold loupe on phones; plain magnifier fallback; respects reduced motion.
- Brand angle: a **printer's loupe** on materials (/paper, /foil large photos) and a quiet "View" lens on case-study tiles. Not on buttons, heroes, checkout or admin.
- Our stack has no three.js and PERF-7 removed gsap/lenis from public routes, so no library: hand-built component, lazy chunk ≤6 KB, zero bytes until first hover.

## Pending
- **GLASS-LENS-1 Lovable prompt drafted, NOT SENT**. The project was too full to hold the prompt doc, so it's stored as a file in the prototype artifact (`lovable-prompt-GLASS-LENS-1.md`, artifact slug 0d0c12f5-9d07-4e8b-8fe4-87480f03d2bc; read it with the artifact read_file tool) and in this chat. The send was refused by this session's permission check because Austin hadn't said "send it". BUILD-only, preview-only, no publish.
- Austin: play with the prototype, then say "send GLASS-LENS-1" (any chat can send it in the 06–12 UTC window). Default if silent: stays parked; no credits spent.

## Next step
Austin's go → send GLASS-LENS-1 → check the report (chunk size, LCP before/after on a case-study page and /paper) → Austin publishes.
