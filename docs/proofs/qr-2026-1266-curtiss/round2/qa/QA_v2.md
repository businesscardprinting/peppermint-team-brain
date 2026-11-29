# PP-2026-0781 Curtiss CC: v2 re-check (17 Oct 2026)

These are cold checks with my own code (qa/qa_v2.py, qa_n8.py, qa_n8b.py), using the same methods as QA.md. N8's _vis.npy is identical to 179M | foil2 (0 px difference).

| Cand. | Verdict | Key numbers | One line |
|---|---|---|---|
| **H2b v2** | **PASS** | Black 11.7%, and 11.7% at every 0.5 mm cut shift. Knockouts: 0 below 0.15; 25% of knockout area below 0.25 (was 63%); 10 vanish at 0.25. Foil clean; 2 pieces, smallest 0.097 mm²; 0 specks. Cut: 0 notches centred; at 0.5 mm shift up to 18 notches, edge black ≤ 2.3%, longest edge run 0.52 mm (was 27–40 notches, run 1.38). 31 crease pieces, median ~1.2 mm, **8 still under 1 mm**. | Stitching is gone and it's still the closest to the mockup. The warmer sim helps. The creases now read as scattered short cracks or chips rather than a connected leaf network. |
| **H2 v2** | **PASS** | Black 16.8%. Knockouts: 0 below 0.15; 15% below 0.25; 3 vanish. Foil clean; 6 pieces, smallest **0.083 mm²** (just over the 0.08 floor). Cut: 0 notches centred, ≤ 25 shifted, edge black ≤ 3.5%, run ≤ 0.6 mm. 35 pieces, median ~1.6 mm, 8 under 1 mm. | Cleanest plate of the three. Heavier black clusters in the lower spurs make it look more "aged" than the mockup. |
| **N8 v2** | **FAIL** (narrowly; one fix) | **Drift: confirmed 0 mm² new black** at 0.25 mm in 8 directions, and at 0.30 mm on the axes. **Trap p5 0.28 mm** (p1 0.275, median 0.30; 0 butt joins); that's within 1 px of 0.30, so it holds. **Pinholes: 0.** Foil2 die: min width 0.65 mm, 16 pieces ≥ 1.08 mm², no slivers in the die. The only thin visible foil2 is 0.54 mm² where the cut clips a square inside the 0.5 mm band, which is cosmetic. Squares sit ≥ 0.43 mm from any crease. **But: 0.41 mm² of 179M crease knockout is below the 0.15 floor** (36 bits, hairline necks down to ~0.10 mm; worst is 0.10 × 1.10 mm at x16.0 y10.8 mm, see N8_v2_thin_knockouts.png). **Black 9.8%**, under the 10% guide. Cut: 0 notches centred, ≤ 20 shifted, longest run 1.4 mm. | The two-foil mechanics now hold. The hairline crease necks will fill in or break and need widening to ≥ 0.15 mm. Mostly no longer reads as tiles. |

## Notes

- **Crease-free band:** it works. All three have 0 notches at the nominal cut, against 27–108 in v1. Because the band equals the 0.5 mm tolerance, a full 0.5 mm miss still brings creases to the edge in places (18–25 notches, runs ≤ 0.6 mm on H2/H2b, 1.4 mm on N8). Widening to 0.6 mm would clear that; otherwise it's acceptable.
- **"≥ 1 mm segments":** not quite true. 8 knockout pieces per design are under 1 mm end to end (9–12 by span). They're minor, but those are the "chips".
- **N8 diagonal drift:** if the ±0.25 mm foil-to-foil registration is per axis, the corner case is 0.35 mm diagonal. That opens 0.12–0.15 mm² of black. At 0.25 mm in any direction it's 0.
- **N8 look:** the foil2 patches are now soft, paler, burnished zones and mostly no longer read as tiles. One or two still have straight vertical edges (right C upper bowl) that hint at a rectangle. The 179M creases are angular L / Γ shapes, more glyph-like than H2b's.

## Shortlist

1. **H2b v2.** Ship-ready on the plate. The same caveat stands: the look depends on the sculpted die surviving triplex lamination, so get a strike-off from Hank.
2. **H2 v2**, if Andre wants more black. Optionally bump the 0.083 mm² island.
3. **N8 v2**, only after the 179M hairline necks are widened to ≥ 0.15 mm (and black nudged above 10%). Hank must still confirm that gold-on-gold overlap is OK.

Files:
- qa/compare_v2_true_size.png
- qa/N8_v2_thin_knockouts.png (red = < 0.15 mm)
- qa/N8_drift_down025_newblack.png (v2, now clean); v1 kept as qa/N8_v1_drift_down025_newblack.png
- qa/qa_v2_metrics.json
