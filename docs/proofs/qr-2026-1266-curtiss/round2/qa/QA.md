# PP-2026-0781 Curtiss CC window: independent prepress QA (17 Oct 2026)

I checked these files cold, using my own code (qa/qa_check.py, qa2.py, qa_n8.py, qa_n8b.py). I did not use the _rep.json numbers. 40 px/mm, so the pixel tolerance is ±0.025 mm.

How I measured:
- **Thin features.** "Area below X" means area that disappears when the shape is opened with an X-diameter disk. Corner rounding is excluded: only loss more than X/2 away from the surviving shape counts.
- **"Vanish"** is the number of whole knockouts that disappear under that disk.
- **Silhouette.** I shifted the window 0.5 mm in 8 directions and walked the cut contour against the gold layer.
  - "Edge black" is the % of the outline that lands on black.
  - "Notches" are black runs under 0.5 mm along the outline.
  - "Max run" is the longest black stretch on the outline.

## Summary table

| Cand. | Verdict | Key numbers | One line |
|---|---|---|---|
| **H2b** sculpted AI leaf lite | **PASS** (flag: look depends on the die) | Black 10.7% (9.3–10.2% when the cut shifts, so it dips under 10%). Knockouts: 0 mm² below 0.15 mm; 63% of knockout area below the 0.25 target; 34 knockouts vanish at 0.25. Foil: 0 below 0.10/0.15. 1 foil component, 0 islands, 0 specks. Edge black 4.4% nominal, 6.4–8.9% shifted; 27–40 notches; max run 1.38 mm. | Closest to the mockup, but only because the sculpted die carries the crinkle. The knockouts are even, short dashes that read like **stitching**. |
| **H2** sculpted AI leaf | **PASS** (same flags) | Black 15.7%. Knockouts: 0 below 0.15; 50% below 0.25; 36 vanish at 0.25. Foil clean. 1 foil component, 0 specks. Edge black 7.8% nominal, 9.2–12.9% shifted; 44–53 notches; max run 1.73 mm. | Same die texture as H2b with about 50% more dashes. Busier, and the lower spurs look eaten. Second-closest. |
| **N5** AI leaf | **PASS** (flags) | Black 21.9%. Knockouts: 0 below 0.15; 37% below 0.25; 28 vanish. Foil clean. 7 components, smallest island **0.089 mm²** (right at the 0.08 floor). Edge black 10.2% nominal, 12.5–16.7% shifted (the 0.4 mm edge fade doesn't survive a 0.5 mm shift); 51–65 notches; max run 2.05 mm. | Best crease *network* of the flat options, but it's heavy black on flat gold. Reads as crackle or "worms" at the spurs, not leaf. |
| **N3** crinkled leaf | **PASS** on rules / **FLAG** on look | Black 20.1%. Knockouts: 0 below 0.15; 26% below 0.25; 11 vanish. Foil clean. 19 components, min 0.10 mm². Edge black 16.7% nominal, 17–20% shifted (no edge protection at all); 64–78 notches; max run 2.12 mm. | Long swooping scratches plus fragments. Reads as **brushed or scratched brass**, which is a different idea from crumpled leaf. |
| **N8** two-gold leaf | **FAIL** | Union black 20.9%. **0.31 mm² of knockout below the 0.15 floor** (19 knockouts vanish at 0.15). **22 black specks under 0.08 mm²**, 11 of them 1-px pinholes, mostly on foil2 edges. **Trap:** median 0.30 mm but **p5 0.09 mm**; 23% of seam length is under 0.25 mm and 39% under 0.29 mm. **0.25 mm drift:** 0.50–1.15 mm² of new black per direction in 32–45 bits, largest 0.39 mm² (details below). Edge black 16.5% nominal; 59–76 notches; max run 2.35 mm. | The trap does not hold and the plate has pinholes. Visually the brighter foil2 rectangles read as **patchwork tiles or gilder's squares**, a different motif from the mockup. |
| **N7** distressed gilding | **FAIL** for metallic ink / **FLAG** as foil | Black 21.6%. Knockouts: 0 below 0.15, but **11% of knockout area below 0.25 and 14 knockouts vanish at 0.25**, so it fails the ink ≥ 0.25 rule. No ink plate file was supplied, only a render, so the ink variant itself is unverified; its own rep says p5 0.11, which also fails. Edge black 19.2% nominal; **73–102 notches, the most of any candidate**; max run 2.55 mm. | Chipped, spattered blobs with a few round ~0.8 mm holes that read as **defects**. Distressed paint is a different idea from crinkled leaf. |
| **N4** strand board | **FAIL** on look (rules pass) | Black 26.5%. Knockouts: 0 below 0.15; 37% below 0.25. Foil clean but **62 separate foil pieces**, the most fragmented. Edge black 19.2% nominal → **25.8–26.0% on ±x shifts (worst)**; 95–108 notches; **max run 2.98 mm (worst)**, where a strand edge runs along the cut. | Reads as **circuit-board traces or OSB**, a different idea entirely. It's the most ragged CC outline of the set. |

Every single-plate candidate is clean at the hard floors: nothing below 0.15 mm in the knockouts, nothing below 0.10 or 0.15 mm in the foil, no foil islands under 0.08 mm², no specks. All of them miss the 0.25 mm knockout *target*: 26–63% of knockout area is drawn at roughly 0.20–0.24 mm.

## Silhouette (±0.5 mm window cut)

- **No candidate has an edge keep-out as wide as the 0.5 mm cut tolerance.** Even centred, every design already puts knockouts on the CC outline: 27 notches (H2b) up to 108 (N4).
  - N5's 0.4 mm edge fade and N3/N4's "suppressed edges" are both defeated by a 0.5 mm shift.
  - Short notches read as creases running off the edge, which is acceptable for leaf.
- **The real outline-eaters are long black runs along the cut** (≥ 0.75 mm, max run in brackets):
  - H2b: 1–3 runs (1.38 mm)
  - H2: 2–5 (1.73)
  - N7: 3–5 (2.55)
  - N5: 2–10 (2.05)
  - N8: 5–10 (2.35)
  - N3: 3–12 (2.12)
  - N4: 3–11 (2.98)
- **Fix for whichever we ship:** a solid-gold band of ≥ 0.6 mm either side of the nominal cut line. Creases can still run *into* it, but none should run *along* it.

## N8 two-foil detail

- **Trap misses.** Measured against the 179M underlay with its creases closed, the overlap at gold-to-gold seams is p1 0.035, p5 0.09, p10 0.15 and median 0.30 mm. Only 52% of the foil2 area has any 179M under it. 26 seam pixels are pure butt joins.
- **Drift at 0.25 mm:**
  - **New black:** 0.50–1.15 mm² per direction, 70–85% of it on the seams. The worst is a downward drift: a **2.1 × 0.4 mm black bar (0.39 mm²) at the top of the right C** (x≈16.9, y≈6.7 mm). There the top edge of a foil2 square sits right on a 179M crease with no underlay.
  - **Knockouts close up:** at the same time 0.6–1.2 mm² of knockout fills in. Creases inside foil2 squares are cut through both plates, so drift narrows them, and **0.55–0.62 mm² of knockout falls below 0.15 mm** (p5 width 0.05 mm).
- **Foil2 slivers:** the foil2 die itself has no area below 0.10 mm. About 0.16 mm² of the *visible* foil2 is under 0.15 mm wide, and about 0.18 mm² of the foil2-only area is under 0.10 mm.
- **Pinholes:** 22 black specks under 0.08 mm², 20 of them touching foil2 edges. This is a cleanup bug (each plate was opened separately and the union never got re-checked).
- **Rule conflict:** the production rules in memory say both "two foil colours can be adjacent but cannot overlap or stack" and "hot foils CAN overlap, ~0.3 mm trap". Hank needs to confirm that a 0.3 mm gold-on-gold overlap is acceptable before any two-foil route goes ahead.
- Drift map: qa/N8_drift_down025_newblack.png (red = new black, cyan = pinholes).

## Look vs the mockup (at true size, 26 mm ≈ 300 px)

The mockup has **almost no black paper showing**. Its crinkle is a closed network of fine polygonal cells (~1 mm), shown as *tonal* shadow lines in a raised, warm orange-bronze leaf with a bevelled wall.
- No knockout pattern alone will get there. The flat candidates (N3/N4/N5/N7/N8) are 20–27% hard black and read as a graphic pattern laid on gold.
- Only the sculpted die (H2/H2b) carries the actual crinkle.
- All the renders are also cooler and more brassy or olive than the mockup. Foil choice should go warmer and redder (antique / bronze-gold).

**Ranked by closeness to the mockup:**
1. **H2b.** Mostly gold, with the die texture doing the work. Closest in feel. The dashes read as stitching and should be redrawn as a few connected crease segments that follow the die's cell edges.
2. **H2.** The same, but the dashes get busy, especially in the lower spurs.
3. **N5.** The right crease topology (a connected network), but too much black and flat gold between the creases.
4. **N3.** Scratched or brushed brass rather than crumpled leaf.
5. **N8.** Two shades is a good instinct, but the hard-edged bright rectangles read as tiles. It also fails on the trap and the pinholes.
6. **N7.** Distressed paint or spatter, with round holes that look like defects.
7. **N4.** Circuit board or OSB, a different idea. Its outline is also the worst under a shift.

## Shortlist

1. **H2b, with fixes.** Redraw the knockouts as connected crease segments, not dashes. Add a ≥ 0.6 mm solid band along the cut. Nudge black to about 12–15% so it holds 10%+ when the cut shifts.
   - **Caveat:** the whole look rests on the sculpted multi-level die holding ~0.8 mm crinkle on uncoated stock, *and* on that relief surviving the triplex lamination. Gluing and pressing tends to flatten relief. If the texture flattens, H2b is the plainest card in the set: flat gold with 10% dashes. Get a die proof or strike-off from Hank before promising this look to Andre.
2. **H2.** Fallback if Andre wants more visible black. Same die caveat.
3. **N5.** The flat-foil fallback (no sculpted die), with the same edge band. Push the 0.089 mm² island up past 0.1 mm².

Not recommended: N8 (fails), N7 (fails the ink rule, reads as distressed), N4 and N3 (different ideas).

Files:
- Comparison sheet: qa/compare_true_size.png
- Mockup vs H2b zoom: qa/zoom_mockup_vs_H2b.png
- Metrics: qa/qa_metrics.json, qa/qa_metrics2.json
