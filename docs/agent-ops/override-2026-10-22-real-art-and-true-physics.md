# Override · 22 Oct 2026 · Real card art in AI shots, and true-to-life physical actions

Source: Austin's notes on the Gmund hemp v2 film (22 Oct): "the top line of the design … warbled and wonky, AI looking"; the tear "really should be a clean tear … from left corner to right"; the rolled filter "looks like there's way too much material … loop around maybe two or three times, maximum four".

1. **When a card's printed art is readable on screen, it must be the real art.** AI models redraw icons and type, and it reads as fake. Composite the real scan or flat art over the AI shot: plane tracking with a homography, colour-matched, plate shading, a touch of blur and grain. Tools: `claude/case-studies/gmund-hemp-filter/track_card.py` (moving shots) and `comp.py` (stills).
2. **Physical actions have to look physically right.** For tears, folds, rolls and peels, check real-world scale and count. Example: a ~2 in strip makes a filter tip of 2–4 wraps, about pencil-thick and slightly squashed.
3. **If a model keeps getting an action wrong, stop re-rolling it.** Do the motion procedurally from the real art over a clean plate, as with the Gmund tear (`tear_anim.py`). Austin accepts hands-free actions ("show it ripping itself without the hands").
