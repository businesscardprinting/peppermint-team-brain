# Gmund hemp filter-tip card: status (22 Oct 2026, v3 sent)

## What it is
- Our own 2020 sample card (IG https://www.instagram.com/p/CDcD_OUnMSF/, 3 Aug 2020). The paper is **Gmund Bio Cycle Cannabis** (Austin confirmed): up to 50% plant fibres incl. cannabis/hemp, fine ribbed laid texture, 300 gsm. It is NOT Gmund Hanf 100.
- Seven perforated lines; printed instructions: tear off the edge, wrap round a pencil, use as a filter. 4-colour offset; Austin says soy-based inks.
- Copy rules: no health claims (no "chemical-free", no "no carcinogens"). Say "soy-based inks" and "uncoated hemp-fibre paper". Show tearing and rolling a filter tip only: no smoking, no joints.
- Goal: ego bait for backlinks. Tag Gmund (@gmundpaper, re-verify) on every social post; link Gmund's product page from our page (override-2026-10-22-tag-the-maker-ego-bait.md).

## Film v1 (16:9, 22 Oct, superseded)
- Lens: The Big Lebowski · DP Roger Deakins (Austin's pick; an on-theme homage). Prompts use craft words only. No characters, no actor voices, no film music.
- VO: original cowboy narrator, ElevenLabs voice "Wyatt" YXpFCvM1S3JbWEJhoskW, take vo_w2 (vgRIUT830zXuEUr04uqF).
- Score: m3 cJli2ju7YOsKqgdXv3WW (flow Ny9thV0nPf7s0oiSLbOn), no vocals, offset 6 s, ducked under the VO.
- Higgsfield keyframes k1–k7 and clips c1, c2, c4, c7 (IDs in the v1 notes, ledit.py). The amber grade and teal caption panel were rejected (see below).
- gmund_hemp_16x9_v1.mp4, 35.9 s. On the Mac: round-23-gmund-hemp.

## Austin on v1 (22 Oct)
- "Pretty good." But the tear shot is wrong: it should peel one skinny strip (the top one with the alien heads) slowly left to right, then roll it.
- The teal caption boxes came from the house template and don't belong in this film.
- The grade and sets don't read obviously as the film; they look AI-ish. He sent 99 reference stills (zip, in /tmp/leb/filmref).
- Rule written: override-2026-10-22-lens-reference-stills-first.md.

## v2 (16:9, sent 22 Oct)
- Research: contact sheets of Austin's stills. The real look is bright, naturalistic, high-key 90s 35mm:
  - bowling alley with flat fluorescent ceiling panels, cream walls, salmon-orange trim and seats, a blue-white starburst, marbled balls;
  - the bungalow has off-white walls, a red/navy Persian rug, hi-fi, LPs and a worn sofa.
  - v1's amber crush was wrong.
- People-free crops of 3 bowling frames were used as palette/set references (no faces).
- ElevenLabs flow oc2wY7BwNV88ooizPdqi:
  - Refs: card front 34MsyjDrv6FRYzMzzEYs; bowling crops CkGj3qCdjEe3hgzi55MR, B2VWC8bb69eoHLauh1NU, JS4zd3FWIJALQ4CbJxI9.
  - Keyframes (NB Pro):
    - tear start t1 4jpm3vGX → t1b U5GZ2Vn6 (left-end pinch)
    - bowling b1 bfcLqj8B
    - room l1 pOKUAj3V
    - table l2 qBObFGvp
    - tip p1 zNjHjUNU
    - roll r1 9SZx9fip
    - t2 dOSGnyn9 (unused: hands swap)
  - Kling 3.0 Pro clips:
    - bowl ahiXJJtY
    - room hGzZguUx
    - table c1OuAFad
    - tip xDI2opBq
    - tear (6 s) H4OzogJ4
    - roll BavT4h6d
- Edit: ledit2.py.
  - VO lines re-spaced so the tear (5.5 s) and roll get time.
  - Captions in warm off-white serif with a soft shadow, no panel.
  - Gentle 35mm grade (light warmth, halation, grain).
  - The paper macro is still the v1 Higgsfield clip.
- Output: gmund_hemp_16x9_v2.mp4, 41.8 s, −14.1 LUFS, −1.5 dBTP. VO transcript clean. On the Mac: round-23-gmund-hemp.
- Spend (ElevenLabs) ≈ $8:
  - 8 images ≈ $3.30;
  - 6 clips ≈ $4.20.
- Known nits:
  - the tip's icons print larger than on the card;
  - in the roll shot the background card still shows its strip.

## Austin on v2 (22 Oct, later)
- Better; he likes the grade.
- From ~4 s the top strip of the card (smileys, logo) looked warbled and AI-made, and it kept looking that way.
- The tear at ~14 s was wrong: it looked torn in two places. It should be one clean tear, corner to corner (either direction). A hands-free tear is fine.
- The roll at ~22 s had far too much paper. A ~2 in strip wraps only 2–4 times, tight and a bit squarish because a person rolled it.
- Rolling it on the pencil was fine; so was the rest.

## v3 (16:9, sent 22 Oct ~16:40 UTC)
- **Table shot:** the real card scan (`/tmp/leb/ref/card_front.jpg`, cropped to the card) is tracked onto the Kling table clip. Planar homography from LK features, corners smoothed, colour-matched to the plate, plate shading, light blur and grain. Script `track_card.py`. The AI art is gone; the steam and push-in are kept.
- **Tear:** hands-free and procedural, using the real art. Clean plate cleanA (R1L39Fnn) is the table with the card removed (NB Pro edit of the end frame pWlyHNJq). Body + strip are composited in the card plane; the strip unzips from the left corner (rotating about its right end), lets go, and settles above the card. It casts a lift shadow, has a ragged perforation edge and a slow push. Script `tear_anim.py` (helpers `comp.py`).
- **Filter tip:** tip2A (nzvQ71y5) is a small, tight, imperfect roll, about pencil-thick with ~3 wraps. NB Pro edit of p1, still + slow push.
- Edit: `ledit3.py` (same timeline, VO and score as v2). Output `gmund_hemp_16x9_v3.mp4`, 41.8 s, −14.1 LUFS, −1.5 dBTP. On the Mac: round-23-gmund-hemp.
- **Spend (ElevenLabs):** 10 NB Pro images ≈ $3.90. No video generations (the tear is procedural).
- **Still open:** in the hands-on-pencil shot (kept from v2) the background card still shows its strip.

## Pending
1. Austin's verdict on v3.
2. On approval:
   - 9:16 cut;
   - case-study page (SEO/AEO/LLM, FAQ, "About the paper" block linking https://www.gmund.com/shop/en_int/gmund-bio-cycle-cannabis-hanf.html and /paper/gmund-bio-cycle/cannabis-hanf, no health claims);
   - social plan tagging @gmundpaper (re-verify);
   - Gmund outreach template for Austin's OK.
3. Backfill audit: tag GF Smith / Colorplan (and other mills) on past posts.
