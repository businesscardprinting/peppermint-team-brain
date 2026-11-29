# Foilco foil library · 00-status

Owner: Cowork (Austin chat, 25 Nov 2026). Lane: materials library / /foil.
Ask (Austin): render every Foilco foil colour as an on-brand chip (same look as the Chenhui chips), add it to the materials library under Foilco names and codes for SEO/AEO/LLM, then send Lovable the build instructions (images, foil landing page rework). These colours are NOT in our sample pack. Austin approved: "Go, full run" and "Yes, name Foilco" (rule: `claude/agent-ops/override-2026-11-25-foilco-name-public.md`).

## Shipped (25 Nov)
- **222 chips rendered** (Higgsfield, house chip Chenhui 115-9 + iPhone crop + Foilco sphere as refs; label typed in the prompt).
  - Credits: 1,985 → 1,477, so **~508 credits** for the full run + fixes, plus 14 for the test.
  - ⚠ Requested `nano_banana_pro` ran as **nano_banana_2** (same silent swap as 2 Nov).
- QA fix pass:
  - 34 bright metallics had copied the manufacturer sphere's V-swoosh or room reflection. They were fixed by an image edit on the flawed job (keep the card and label, replace the foil with soft ripples), and all came back clean.
  - Regenerated: 4018 (NSFW flag), 6075 (failed), 646 (stuck), 614 (came out metallic; it's a matt grey), 774 (broken framing).
  - Accepted as-is: slight bevel on 755/746, a swirl on 6759, a hot spot on 6080 Haze Purple. Re-roll 6080 if anyone minds.
- Files: `foilco-<code lowercase>-chip.jpg` (1600 px) + `.webp` (600 px, matches `scripts/optimize-foil-chips.ts`). Hex values sampled from each chip's foil square.
  - Mac: `FOILCO Samples/_renders/final/` (4 jpg zips, webp zip, 3 contact sheets, 2 before/after sheets, `foilco_manifest.csv`).
- Seed: 222 `colourants` rows, `foil:foilco:<series>:<code>`, manufacturer='foilco', active=false.
  - Copy says "AI concept render guided by real photos of the Foilco swatch" and "not in our sample kit".
  - Aliases: foilco-<code>, "Foilco <code>", "Foilco <name>". The bare code was dropped to avoid colliding with Chenhui lookups.
  - Hubs: coloured-metallic 52, pigment 47 (new hub?), holographic 38, matte-gold 19, copper-bronze 18, bright-gold 17, satin-silver 9, pearlescent 8, black 5, bright-silver 4, clear 3 (new hub?), opaque-white 2.
- **Lovable FOILCO-LIB-1 sent** ~11:45 UTC, umsg_01m8986vrre2sa3xrzqtk19t4k, project 29d6005c (Print Peppermint Studio).
  - Attached: FOILCO-LIB-1.zip (444 chip files + the seed SQL + the manifest). The seed goes in as a migration through Lovable, not Cowork SQL.
  - Scope:
    - public/foil-chips + the storage mirror;
    - generated projections;
    - the foilco allowance in the firewall test;
    - /foil: Foilco maker blurb + maker filter + series section;
    - /foil/foilco/<slug> pages with JSON-LD, sitemap and llms;
    - pigment-foil / clear-foil hubs;
    - Studio/admin picker with a "not in sample kit" badge;
    - active=true once every URL resolves.
  - Build only. Austin publishes. (⚠ Publishes are currently not going live; see the send-log top entry, PUBLISH-BUILD-1.)

## Not covered
- 10 web-only foils with no reference image (skipped): INDEX, 7466, 7547, 7561, 7562, 7563, 7590, 7704, 7847, 7882.
- 499 and 799 rendered from the label only (no refs). Check them against the book when it's handy.
- Book vs site codes: the book's fluorescents 6638/6639/6640/6725 are the site's 7441/7432/7433/7435 (used the book images). Duplicate site images: 7366←5220, 7367←6058, 7397←6037, 7398←6072, 7399←6063, 7400←6814, 7401←6443, 7402←6210, 7403←5710, 901←601.

## Next
1. Check FOILCO-LIB-1's report (get_message umsg_01m8986vrre2sa3xrzqtk19t4k): migration name, hub decisions, unresolved rows.
2. After Austin publishes and the publish actually goes live: spot-check /foil (Foilco filter), 3 per-colour pages, the sitemap, and one Studio render using a Foilco reference.
3. Optional: re-roll 6080.
