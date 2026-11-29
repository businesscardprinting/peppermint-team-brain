# Director-style treatments: status (6 Oct 2026, round 3)

The series is called **"Very Particular Printing"**: pastel, symmetrical and deadpan (house style "A"). It is Peppermint's first episodic social and commercial format.

The production playbook is the Claude skill **`peppermint-video-production`** (saved 6 Oct). Read it before any video job.

## Austin's verdicts
- **6 Oct, round 3. Model strategy (standing rule):**
  - Draft and iterate everything in **Kling 3.0**.
  - Re-render only the **2–3 hero shots per spot in Seedance 2.5** (1080p).
  - On Chapter One he saw little difference, so "not 8× the credits' worth for fun social things".
  - Seedance won in Chapter Two.
  - AI glitches are tolerable in this fantastical format. Its value isn't hyperrealism.
- **6 Oct, round 3:** the "rather small door" line needs a genuinely tiny door that opens onto a huge hidden room. The reference was an optical-illusion tiny-door reveal; it's done as an original idea with a kneeling clerk and a small brass key, no copied beats. Bundles vanishing under tables look unnatural, so avoid them.
[line removed: personal]
- **Earlier:**
  - A beat B.
  - Real logos only, composited from the vector.
  - Blush-nude tone-on-tone box with a rose-gold pinwheel.
  - Machinery must be production-plausible.
  - No director, film or character names in prompts.

## Current cuts
- **Chapter One, "The Order"**: final (Kling v2). `peppermint_ch1_the_order_final`.
- **Chapter Two, "The Factory"**: final candidate.
  - New C1: the clerk kneels and unlocks a tiny knee-high coral door, and the camera passes through it into a cathedral-sized hall. Seedance, start and end frames.
  - C2–C4 from the Seedance round.
- **Chapter Three, "The Delivery"**: v1, all Kling with one hero considered.
  - D1: overhead of hands tying a mint bow on a blush box.
  - D2: post-room bellhop stamps a parcel.
  - D3: exterior pastel facade with the real gilt wordmark tracked onto the sign; the staff wave in unison as the coral van leaves.
  - D4: a young designer opens the box and gives the faintest smile.
  - VO: "Chapter three. The delivery. Every box is wrapped in tissue… and tied by hand. Every parcel is weighed, stamped… and personally waved goodbye. And somewhere, someone opens a box… and feels very particular indeed. Peppermint. Very particular printing."
  - Music: musA2 from 80 s.

## Round 4 (6 Oct, ~21:30 UTC): logo animation on the end cards
- **Ask (Austin):** put the website's logo animation on every chapter, 16:9 and 9:16; test one first, roll out after his approval.
- **Source of the motion:** the site's own `PeppermintSpinner` (`animate-organic-turn`): the coral pinwheel turns 120° with a breathing scale (1 → .9 → 1.05 → .92 → 1) over 2.4 s, cubic-bezier(.65,0,.35,1) per keyframe. Wordmark entrance reuses the site's `pp-reveal` (fade + 28 px rise).
- **End card sequence:** pinwheel fades in large at centre → one full site turn → glides and shrinks into the lockup → "peppermint" rises in → holds on the exact static lockup (last frame matches `endA.png`).
- **Tools:** `film/logo_sting.py DUR OUT` renders the card; `film/swap_end.sh FINAL OUT` swaps it in frame-exactly (normalises the source first, because the finals mix 4:2:0 and 4:4:4 segments and ffmpeg resets filters mid-stream).
- **Test sent:** `TEST_ch1_logo-animation_16x9.mp4` + `_9x16.mp4`. **Waiting on Austin's verdict.**
- **Default if silent:** Ch1 posts 22:00 UTC 6 Oct with the static card (already scheduled on IG + FB); Ch2, Ch3 and the trilogy get the animated card before they post once he approves (swap hosted files, IG queue `video_url`, re-create FB scheduled posts, re-prepare TikTok widgets).

## Method notes
- Exact logos: blank plate → animate → `track_overlay.py` (optical-flow affine) → digital camera push. Assets:
  - `gilt_logo.png` (mint walls);
  - `gilt_logo_dark.png` (cream panels);
  - `cardface_overlay.png`.
- Kling start_image + end_image gives a seamless transition (the tiny-door push-through).
- Preset hijacks happen. Decline both "IN THE DARK" (24bae836…) and "EXIT THE DREAM" (3c00b5c4…) via `declined_preset_id`.
- Seedance can hit 429 rate limits when several jobs go out at once. Resubmit after about 60 s.
- Kling start+end-frame jobs take noticeably longer (more than 8 min) than single-frame ones.

## Spend
- Round 1: about 60 credits.
- Round 2: about 55.
- Seedance comparison: 480.
- Round 3: about 6 keyframes, 5 Kling shots and 2 Seedance shots, roughly 175 credits.
- ElevenLabs VO: about 0.7k per chapter.

## IDs (round 3)
- Keyframes: tiny door d9142519, hall reveal 9476bdee, D1 028eab4b, D2 f08fa7f7, D3 75327dd5, D4 9779771a.
- Video: C1 Kling 451a712c, C1 Seedance c94a0697, D1 dcc1bd70, D2 152bfd22, D3 Kling 736d0a83, D3 Seedance 2600a763, D4 48e9dbac and re-roll 9008fd0c.
- ElevenLabs flow for Chapter Three VO: `cSU8YXYQEbC08JB5XDAd`.

## Next
1. Austin reviews the Chapter Two final and Chapter Three v1.
2. Make 9:16 cuts of all three for Reels, Shorts and TikTok. Post through the IG channel lane, with the AI label on.
3. Template the series (cards, narrator, grade, music theme) so a new chapter is only script plus stills. Move assembly to Creatomate once that's stable.
[line removed: personal]
