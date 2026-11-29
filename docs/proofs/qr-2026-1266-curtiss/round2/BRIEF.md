# BRIEF · PP-2026-0781 Andre @ Curtiss Construction · new CC fill patterns (17 Oct 2026)

## The job
5,000 cards, 48pt black uncoated triplex, PAID. The face ply has the CC monogram cut through it (a window, ~23 x 26 mm).
One ply down, a gold layer shows through the window. Andre is obsessed with his AI mockup (ref/0a9cd035-image.png,
crop ref/mockup_cc_crop.png): the gold inside the CC is NOT flat. It looks like old hand-laid gold leaf: crinkled,
veined, patchy, several shades of gold, a bit like leaf veins and a bit like OSB / particle board.

We can't make "several shades" with one foil. The trick: ONE colour (foil 179M antique gold, or metallic gold ink),
with a pattern KNOCKED OUT of it so black paper shows through. Density and scale of the knockouts fake the shading:
dense knockouts read as a darker, older patch; open gold reads bright. Think engraving, mezzotint, crackle, veining.

Already sent to Andre on 16 Oct and NOT what he wants (don't repeat them): P1 craquelure, P2 loose leaf (bigger plates),
P3 gilder's seams, P4 worn press specks, P5 timber grain. See ref/sent_16oct_P1-P5_sheet.jpg. They were all "thin black
crack lines on flat gold". They miss the TONAL variety and the crinkled-leaf skin of his mockup.

Extra references from Austin: ref/e5157ec4-image.png (scratched/brushed gold leaf), ref/c95fe564-image.png (gold-leaf
squares with seams), ref/1876fa34-image.png, ref/89526b6f-image.png, ref/887da276-image.png (OSB strand board).

## Harness (use it, don't rewrite it)
/home/claude/cc/cc_lib.py — read its docstring. 40 px/mm. load_mask() -> CC window. Your generator returns KNOCK
(bool, True = black shows). enforce(knock, M) applies house foil rules; save_all(prefix, foil, M, rep, name) writes
_2d (flat), _foil (macro sim in foil), _ink (metallic-ink version, knockouts auto-fattened to 0.25 mm), _plate, _loupe.
Draw over the whole block (block(M), CC + 1.5 mm), not just inside M: the window cut can shift +-0.5 mm.

## Production rules (house spec v2)
- Knockout (black showing) width: target 0.25 mm, floor 0.15 mm (enforce holds 0.16). DRAW knockouts at >= 0.2 mm;
  thinner ones get deleted by enforce, so check black_pct before vs after cleanup (losing > 15% of it = redraw thicker).
- Foil line/neck: >= 0.15 mm. Islands/specks < 0.08 mm^2 are removed.
- Black share of the gold area: aim 10-30%. Above ~35% it stops reading as gold.
- Two-foil options: second foil overlaps the first by 0.3 mm on shared edges (trap); foil-to-foil registration +-0.25 mm,
  so never design a detail that needs a tighter fit.
- The CC silhouette must stay strong and crisp at 26 mm. Don't let knockouts chew the outline into blobs.

## Quality bar
At true size (26 mm tall) it must read as gold LEAF with tone variation, not grey noise and not cracked mud.
LOOK at your _foil.png and _2d.png (Read tool) and iterate. Compare against ref/mockup_cc_crop.png.
Deliver at most 2 finished options per lane, best first. Write out/<ID>_note.md: name, 1-line customer description,
1-line how it's built, what's risky in production, metrics from _rep.json. Keep your generator script in gen/<ID>.py
(seeded, reproducible). Do not message customers, do not send anything anywhere, do not publish artifacts.
