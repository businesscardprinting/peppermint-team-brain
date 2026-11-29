---
name: identity-mark-direction
description: Idea-first art direction for generating identity marks and logos with AI image models (GPT Image 2, Nano Banana Pro, Midjourney, Recraft), then vectorizing them into production artwork. Use whenever a new brand needs a mark and the input is either a name/idea alone or a seed reference image (a client's existing logo, an AI render, a competitor's card, a sketch). Trigger phrases include "logo prompt for," "design a mark for," "build a logo," "prompt nano/GPT Image for a logo," "vectorize this logo," "clean up this mark," "we need an identity for," "here's their current logo, make it better," or any request that will end in an AI-generated logo. Opens with a mandatory intake round, treats the reproduction process as a design input that decides mass versus line, enforces idea-before-prompt discipline, forbids agency and designer name-dropping in favour of era and construction constraints, requires a reduction target, blocks the generic AI luxury default, and hands off to vector cleanup and print QC.
---

# Identity Mark Direction

A six-stage process that takes a brand from name-or-seed-image to production vector mark. The order is the method. Stage 3 is the only stage that touches an image model, and reaching it early is the single most common way this goes wrong.

```
0 INTAKE      ask, before anything     intake-questions.md
1 MEANING     extract, in writing
2 IDEA        decide idea + constraint era-and-constraint-library.md
                                       process-constraints.md
3 PROMPT      write the spec           prompt-scaffold.md
4 JUDGE       at reduction size
5 VECTOR      trace + manual cleanup   vector-cleanup-spec.md
→ handoff to print-peppermint-qc
```

---

## The premise

AI image models are execution tools, not design tools. They will render whatever arrangement you describe, competently and forever, without ever asking what the mark means. So the design work happens in Stages 1 and 2, in words, before any prompt is written. The prompt is a spec handed to a fabricator.

Two consequences worth internalising:

**A prompt derived from a seed image reproduces that image's thinking.** If the seed is an AI render of a crowned dog over a skyline, prompting "crowned dog over skyline, but cleaner" yields a cleaner version of a bad idea. The seed is evidence of what the client wants to *mean*, not a layout to preserve.

**Naming agencies and designers does not import their judgement.** "In the style of Pentagram" or "designed by Paul Rand" pulls a diffuse statistical average of everything captioned that way — usually bold type on flat colour — which is rarely what the brief needs, and it is a *style* request when what you need is a *structure* request. Name an era, a medium, or a manufacturing process instead. Those constrain geometry. See `era-and-constraint-library.md`.

---

## STAGE 0 — Intake

**Mandatory. Always first. No exceptions, including when the request
arrives with a seed image and sounds complete.**

Use `intake-questions.md`. Ask as a single form — one round, everything
composed together, every question carrying your stated default so it can
be submitted as-is.

Four answers are blocking, because each one changes the geometry of the
mark and none can be recovered later without redrawing:

1. **Every reproduction process** it will be made by — this decides mass
   versus line, and it is the most consequential answer in the intake.
2. **The smallest size it must work at, in millimetres, and on what piece.**
3. **Whether the client already has a mark in market** — signage,
   vehicles, uniforms, storefront — because a departure then carries a
   replacement cost that must be surfaced before the client falls for one.
4. **The one thing the mark must communicate.** One.

If an answer is deferred, proceed — but **record it as a written
assumption** and carry it forward. A stated assumption gets corrected; a
silent one ships.

A seed image does not substitute for intake. It answers what the client
wants to *mean*, and none of the four blocking questions.

Output: the filled brief block from `intake-questions.md`.

---

## STAGE 1 — Extract the meaning

Before any visual decision. Produce, in writing:

- **What the business actually is**, in one plain sentence, no adjectives.
- **Who it is for**, and what that person is afraid of or wants to signal.
- **The one thing the mark must communicate.** One. If two survive, the second becomes a secondary asset, not a second subject in the same mark.
- **Equity check** — does the client already have a mark in market? On signage, a vehicle, an awning, a storefront window? If yes, reduction is a rebrand conversation with a cost attached, and that must be said out loud before showing departures.
- **Subject inventory from the seed or the brief.** List every subject present. If there are three or more, say so plainly: crowded marks are the ones that get redesigned in five years, and the reduction is the assignment.
- **The process brief**, restated from Stage 0 in construction terms: every process, the coarsest one in the set, the reduction target in millimetres, and therefore **mass or line**. See `process-constraints.md`.

Output: a short paragraph, a numbered subject inventory, and the process brief. No visuals yet.

---

## STAGE 2 — Decide the idea and the constraint

The design work. Two decisions, both stated in one sentence each.

### The idea

A structural relationship, not a depiction.

- Depiction: "a crowned dog with a skyline behind it." This is an arrangement. Three subjects stacked.
- Idea: "the crown's five points are the skyline's five towers." One subject, one double reading.

Test it with the forcing question: **what is the idea here?** If the answer describes what the mark contains rather than what it *does*, it is not yet an idea. Common structural moves that produce real ideas:

- **Double reading** — one shape reads as two things at once.
- **Shared contour** — two subjects drawn with one continuous line.
- **Negative space carries the second subject.**
- **The process becomes the mark** — the die cut, the fold, the stitch, the trim is part of the drawing.
- **Radical reduction** — the whole brand compressed into one irreducible glyph.

### The constraint

A construction rule the mark must obey. Constraint is what makes a mark feel inevitable rather than assembled, and it is what an image model can actually be held to. Pick one to three from `era-and-constraint-library.md`, or write your own in the same form:

- one stroke weight throughout, no exceptions
- built on a square module grid, all widths and gaps whole units
- angles restricted to a named set (0/45/90, or 0/30/60/90)
- bilateral symmetry about the vertical axis
- solid mass only, no outlines
- one repeated arc radius for every curve
- all corner radii identical

### The process constraint

From `process-constraints.md`, and it outranks aesthetic preference.

Do the reduction arithmetic before choosing mass or line:

```
stroke at final size  =  stated stroke fraction  ×  final mark width
```

A stroke at 1/90th of image width, on a mark printing 8mm wide, is
0.09mm. Compare that to the process floor — foil, letterpress, emboss
and embroidery all need substantially more than ink does. **If the
arithmetic fails, the mark is solid mass, and no wording change rescues
it.**

Where several processes apply: **construct for the coarsest, verify the
finest.** A mark built for embroidery survives offset; the reverse is
not true.

The authoritative minimums belong to print QC, not to this skill. Use
the working figures to design, and never quote them to a client or
vendor as house specifications.

### The reduction target

State the smallest size at which the mark must read, in millimetres, and where. "Reads at 8mm on a foil-stamped card." "Survives embroidery on a polo." This kills detail before it is born, and it is the number that decides most arguments later.

Output: idea sentence, constraint list, process constraint, reduction target. Still no visuals.

**Produce three to four directions, each a genuinely different idea** — not one idea in four styles. Give every direction an honest case, including the ones you would not pick. Label the commercial-safe one, the awarded-but-fragile one, and the cheapest-to-produce one, because those are three different clients' answers.

---

## STAGE 3 — Write the prompts

Only now. Use the scaffold and banned-token list in `prompt-scaffold.md` verbatim — it is ordered the way image models weight attention, and the negative list is there because each item is an observed failure, not a precaution.

Rules:

- **One prompt per idea.** Never blend two ideas into one prompt hoping the model picks.
- **Black on white, flat, 2D, always.** Colour, gold, metallic, gradient, bevel and emboss are rendering, not design, and they destroy vectorizability. The finish gets specified in production, not generated.
- **Never ask for lettering.** AI letterforms vectorize into wobbling stems and irregular sidebearings. Set the wordmark in real type. If the mark genuinely needs a custom letterform, that is hand-drawn work, and say so.
- **Two variants per idea when a seed image exists**: one with the seed attached, one clean. Seed-attached holds composition and likeness; clean gives better line quality, because a metallic seed bleeds shading into the output no matter how firmly you forbid it. Compare, and expect to want the composition of one and the line of the other.
- **Include the reduction target in the prompt.** Models respond to it.
- **Include the process block** from `process-constraints.md`, filled in. Naming the actual process improves output beyond the mechanical constraints — the models have absorbed real conventions about what stamped and engraved marks look like. Name it, then still specify the geometry; never rely on the name alone.

---

## STAGE 4 — Judge

Judge at the reduction target size, not at full size. Shrink every candidate to the millimetre figure from Stage 2 before forming any opinion. This reverses most first impressions and it is not optional.

Reject on sight, before any aesthetic discussion:

- grey pixels anywhere (means gradients survived)
- any stroke that tapers when it should be monoline
- gaps or open ends in paths
- detail below the stated minimum
- symmetry that is nearly-but-not
- a subject you did not ask for (a frame, a banner, a wreath, a swoosh)
- lettering, if you forbade lettering

Then score the survivors against the idea: does the double reading actually land, or do you only see it because you wrote it? Show it to someone cold and ask what they see. If they need to be told, the idea failed and the arrangement is what remains.

**A candidate that is 90% right with a broken line is usually cheaper than a candidate that is 70% right and perfectly clean.** Line is fixable in Stage 5. Idea is not.

---

## STAGE 5 — Vectorize and clean

Full spec in `vector-cleanup-spec.md`. Summary: raster to vector via Recraft or Vector Magic, then a mandatory manual node pass. Never ship a raw auto-trace — auto-trace produces hundreds of redundant nodes, near-duplicate curves, and non-symmetric halves that read as sloppy at large sizes and plug up at small ones. Then rebuild what should be geometric as actual geometry: circles as circles, rectangles as rectangles, symmetric halves as one mirrored path.

---

## Handoffs

- **Print production of any kind** — hand off to `print-peppermint-qc` before anything is shown, sent, or produced. This skill ends at a clean vector; that skill decides whether it can be made.
- **Copy, naming, voice** — not this skill's job.
- **Photography or illustration prompts** — not this skill. Different discipline, different anchors.

---

## Failure modes this skill exists to prevent

| Symptom | Cause | Stage that catches it |
|---|---|---|
| Mark looks like every other AI logo | No idea, no constraint | 2 |
| Three subjects fighting | Seed inventory never questioned | 1 |
| Beautiful at full size, mud at 8mm | No reduction target | 2, 4 |
| Vectorizes into 800 nodes of spaghetti | Gradients and shading in the render | 3 |
| Letterforms subtly wrong forever | Asked AI for type | 3 |
| Client rejects a better mark | Existing equity never surfaced | 0 |
| Hairline fails in foil after approval | Process treated as a downstream check | 0, 2 |
| Mark redrawn for embroidery later | Built for the finest process, not the coarsest | 2 |
| Whole set misses the brief | Intake skipped because the ask sounded complete | 0 |
| Fails on press | Skipped print QC | Handoff |
