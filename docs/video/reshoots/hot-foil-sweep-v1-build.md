# Hot Foil Sweep: build status (v3, 8 Oct 2026, video chat)

**v1 log** is on Google Drive (`video__reshoots__hot-foil-sweep-v1-build.md`, id `1JPKn9hCxK7fSsVTRWUrQU7aWgX-iJfCa`).

## v3 (8 Oct, evening): reshoot from Austin's real photos
- **Source:** Austin's iPhone stills of the swatch card: 14 unique front shots and 8 back shots. Five were duplicates and were dropped.
- **No generative video. Every foil pixel comes from his photos.**
  - Each photo was registered to one rectified plate (SIFT plus homography, 114 to 2,225 inliers) and white-balanced to the paper.
  - Each swatch's real appearance range (dark, mid, bright) was measured across the angles. Mirror Yellow Gold 101 swings about 9×; Matte Gold 171M about 3×; Blue 150-5 about 10×.
  - A light sweep blends those real states. The holos cycle through their real rainbow states.
- **True aspect:** solved by metric rectification across 7 photos. Width:height = 0.865:1, so the card is slightly taller than wide. v2's "square" guess was close; v1 was about 17% too tall.
- **Scene:** a 3D camera (perspective projection) over a procedural black honed stone slab in a black void, with one soft key from the upper left and a contact shadow. GPT plinth plates were made (jobs be885f10, fe985131) but not used; the procedural slab gives clean perspective.
- **Shots:** wide hero, golds macro, silvers mirror vs matte, colour rows, back holos, top-down. 23 s plus endcard = 25.6 s. Music bed slow_a with room tone at −16 LUFS, no SFX.
- **Output:** `/mnt/user-data/outputs/hot-foil-sweep-v3-9x16.mp4`, also in Austin's "video reshoot" folder.
- **Code:** `/tmp/sw3/` (`r3.py` compositor, `shot.py`, `shots.py`, `swatches.json`, `states.json`), plus `v5x/sweep3.py`. Rebuildable from the photos.
- **Disclosure:** "Built from photos of our real swatch card." No AI label is needed, because nothing is AI-generated.

## Paper × Foil Set concept (same day)
- 24 Colorplan colour × foil pairs at business-card size, rendered with the real foil textures from the photos.
- Outputs:
  - `paper-x-foil-set-concept-9x16.mp4`
  - `paper-x-foil-still-flatlay.jpg`
  - `paper-x-foil-still-closeup-4x5.jpg`
- Code: `/tmp/set/` (`cards.py`, `fan.py`, `setshots.py`).
- Recommendations doc: Claude Doc "Hot Foil Swatch Card V2 + Colorplan × Foil Bundle" (https://claude.ai/code/artifact/9de8d23a-9170-4738-b6a3-466838238ce5).

## Posting
- Queue item `IG-2026-10-09-foilsweep` (Fri 9 Oct 22:00 UTC) now points to **v3** (CloudFront 30ae27b1…mp4). The caption says "Built from photos of our real swatch card". No AI label is needed.

## Pending / next
- Austin to review v3 and the set concept.
- Antique Gold 176-2M in the set concept is approximated from 171M (desaturated and darkened). Clear Gloss is simulated. Replace both with real photos once samples are shot.
- Per-foil 3 s loops for the /foil picker can now be cut from the same pipeline: one swatch, one sweep.
