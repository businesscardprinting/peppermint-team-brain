# Standing override · 2026-10-09, REWRITTEN 2026-10-15 · Clean-file duty (was "finished vector = separate only")

**Source:** Austin, 15 Oct 2026 (PP-2026-0676, Don @ The Lit Band, Tom's catch). Replaces the 9 Oct "never redraw finished vector" rule, which Austin withdrew: "It's not so important that you make a rigid rule… that we don't ever redraw customer files, because that's not true."

## The goal (this beats every rule below)
The cleanest, most accurate, most creative, production-ready file for what the customer needs and intends, by whatever gets us there: agent, human designer, or both. "That's the reason we are vectorizing raster artwork to begin with."

## The rules
1. **Judge quality, not file type.** A PDF/AI/SVG is not "finished" until its geometry is read: curves vs straight segments, edge wobble, raster inside marks, text as live font vs traced. Auto-traced polygons (no curves, stair-step edges) are raster art in disguise.
2. **No accidental artifacts reach a plate.** Jagged edges, trace wobble, specks, broken counters, faceted type: repaired before foil, die-cut, emboss, UV or any mask is built. They survive only as a stated creative choice (distressed, hand-cut, grunge) written in the ART READ line.
3. **Repair ladder, cheapest that reaches the goal:** separate only (true clean vectors) → auto-smooth (fine trace noise) → reset type in its real typeface (licensed or Google Fonts; never download commercial fonts) → human or agent redraw of marks (character kept) → full redesign as "Our take" (customer's yes). Design baton rules: `design-baton` policy, Drive 1aQjcLNez96a15MnqUyQ1H8GB6XMqI-PX.
4. **Ask once for source files, never wait.** In the order-confirmation (or first art) message: "If you have the original vector (AI, EPS, SVG, PDF), send it; if not, no problem, we'll rebuild it." Start proof v1 from what we have (2026-10-10 rule 8afd05b1).
5. **Respect real designer work.** True vectors from a designer: separate, outline, bleed, size; fix only what the press can't hold (art-fidelity policy). Their style is not noise.
6. **Photos and CMYK art get the same care:** colour casts (green/orange skin), flat contrast, RGB-only files are corrected within reason per `claude/prepress/image-prep/image-prep-sop-v0.md` (Faithful by default). A deliberate desaturated look is a creative choice; keep it.
7. **We charge for the expertise.** Rebuild and cleanup are part of the value (pricing casebook rule 14 +0.3× on real rebuilds; C-02 vectorizing). Prices are Austin's; agents don't invent new fees.
8. **Editing plates in code:** keep every content stream and recolour operators; never drop a stream (RRPP-2026-0543 lesson).

## What doesn't change
PROOF-TEXT-1 word-by-word read on every proof and plate. Customers see rasters only. Vectors we draw get a designer check (fbcbe31a).

DB canon: curation_knowledge (source `cowork-austin-2026-10-15/clean-file-duty`).
