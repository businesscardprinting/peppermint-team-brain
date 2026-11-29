# Override 20 Oct 2026: new wordmark in every rendered video

Austin, 20 Oct: "start using our new logo, the word mark that has the swirl on the eye … in our videos that we render. We don't need to re-render the old ones."

## Rule
- New videos end on the **peppermint wordmark**, with the coral asterisk swirl (#FF4F5E) as the dot of the i. This replaces the old swirl-then-icon-front lockup end card (`turn2_*.mp4`).
- **Animation.** The swirl spins in at centre, then arcs into the i and lands as its dot with a small settle. The wordmark (cream #F3EFE6 on near-black #080808) rises in under it. "Very particular printing." appears below in Kyoto Light Italic. The card runs 3.9 s.
- **Logo files.** Always the real vector, composited; never drawn by an AI model.
  - The source SVGs (wordmark, icon-front lockup, swirl) are in `claude/brand/logo-svg/`.
  - The end-card script is `claude/video/end-card/wm_end.py` (`python3 wm_end.py out.mp4 W H`).
  - The last frame is checked pixel-for-pixel against the static SVG render.
- The icon-front lockup stays available for other uses, but video intros and outros use the wordmark.
- Old films are not re-rendered. The Leader film (v3, 20 Oct) is the first with the new end card.
