# Override 2026-10-17 ~20:30 UTC (Austin, Cowork, Studio refine chat): **card edges are drawn at true caliper; duplex = two layers; stacks show the gaps**

"A 32-point card is physically measured as 0.76 mm… [duplex] should just be one layer of black and one layer of white, or one layer of gold. Each layer is about 0.4 mm… When they do it, it looks like a big solid block that's almost 1/2 inch… if you show a stack… show the separation… a little slit, a gap in between each card."

Applies to every render prompt and every render we send or publish: the Studio, the Curator, the wedding and boxes lanes, quote renders (Higgsfield NB Pro), case-study and inspiration images.

1. **True caliper.**
   - 16pt ≈ 0.4 mm, 32pt = 0.76 mm (exactly one credit card), 48pt ≈ 1.2 mm, 64pt ≈ 1.6 mm.
   - A US card's edge is under 1% of its long side and about 1/67 of the short side at 32pt.
   - Never a slab, block or band.
2. **Plies.**
   - Duplex = exactly 2 layers, about 0.4 mm each, with one seam.
   - Triplex (A-core-A, e.g. white-black-white) = exactly 3 layers.
   - Single ply shows no seam.
   - Never more stripes than plies.
3. **Stacks** are allowed, but every card is visibly separated: a hairline gap and shadow between cards, a slight offset or fan, at most 5 cards. Never a fused block.
4. **Staging:** don't stand a card on its own edge. Lean it back on a hidden support or lay it at a low angle. The plinth and house light stay.
5. **QA:** a render with a fat edge, extra layers or a fused stack fails QA. Re-render it, or don't send it.

Code: CALIPER-1 (Lovable `umsg_01m55sa357f25tv8mxc2sj8q05`, 17 Oct, build only). Curator shots were fixed in `studio_tuning_overrides.curator_recipe` v2.1-caliper (backup `curator_recipe_backup_20261017`). Audit and evidence: `claude/studio-v3/caliper-1-2026-10-17.md`.
