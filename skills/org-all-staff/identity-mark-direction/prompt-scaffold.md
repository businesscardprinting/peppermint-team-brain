# Prompt Scaffold

Never write a logo prompt freehand. Fill this scaffold. The block order
matters — image models weight early tokens more heavily, so subject and
construction come before exclusions.

Fill every bracket. If a bracket cannot be filled, Stage 2 is not finished.

---

## The scaffold

```
Design a single flat 2D emblem, [SOLID BLACK SILHOUETTE | MONOLINE
OUTLINE DRAWING] on pure white. Construction reference: [ERA OR MEDIUM
from era-and-constraint-library.md] — [one clause on what that reference
constrains].

Subject: [ONE subject, described concretely]. [The idea sentence: the
structural relationship, stated as fact.] This double reading is the
entire idea. [Explicit denial of the subjects you are NOT including.]
One subject only.

NO lettering, words, numbers, banner, ribbon, wreath, shield, badge
frame, circle border, or background. Nothing but the mark.

This mark will be reproduced by [PROCESS], printing [SIZE]mm wide on
[SUBSTRATE]. Therefore:
- [SOLID BLACK MASS ONLY, no strokes or outlines anywhere
   | MONOLINE, single stroke weight throughout at 1/[N]th of image width]
- No positive element, negative cut-out, or gap narrower than
  1/[N]th of the image width.
- [Process-specific rule from process-constraints.md]

Construction, strictly:
- [CONSTRAINT 1 from the library]
- [CONSTRAINT 2]
- [CONSTRAINT 3]
- [Minimum feature size, as a fraction of image width]
- [Symmetry rule]
- [Containment and overall proportion]
- [Subject reduction: the fewest elements that still read, listed]

Forbidden: [BANNED TOKEN LIST — paste in full]

Must read clearly at [REDUCTION TARGET]mm tall with all detail intact.
Centred on white, generous even margin, orthographic front view,
high resolution, hard crisp edges.
```

---

The process block is not optional and not decorative. Filling it is what
makes the mass-versus-line decision explicit in the prompt itself rather
than implied by a stroke fraction nobody checked. Source it from
`process-constraints.md`, which also owns the multi-process rule:
construct for the coarsest process in the set, verify the finest.

---

## Solid mass vs monoline: choose correctly

This single decision determines whether the mark survives production, and
it is the most common fatal error.

**Choose SOLID MASS when:**
- the mark will be foil stamped, embossed, debossed, letterpressed, or
  hot-stamped
- it will be embroidered, etched, engraved, or cut from vinyl
- the reduction target is under 15mm
- it will ever appear as a favicon, app icon, or social avatar

**Choose MONOLINE only when:**
- the mark will only ever be reproduced in offset or digital ink
- the reduction target is 20mm or larger
- the stroke weight at final size stays above the process minimum

**Do the arithmetic before choosing.** A stroke specified at 1/90th of
image width, on a mark printing 8mm wide, is 0.09mm. Foil needs roughly
0.5mm to release. Ink needs roughly 0.1mm. Embroidery needs roughly
1mm. If the arithmetic fails, the answer is solid mass — no amount of
prompt-wording rescues a stroke that is physically too thin.

Corollary: interior detail on a solid-mass mark is cut as **negative
white space**, never drawn as lines. Negative gaps obey the same
minimum as strokes.

---

## Aspect ratio

State the intended proportion, and prefer near-square unless there is a
reason not to.

A wide lockup scales by its overall width, so the actual subject inside
it shrinks disproportionately. A crowned dog occupying 22% of a wide
image, scaled to fit a 0.32in tall crest, leaves a dog about 1.5mm
across — invisible, regardless of how well it was drawn.

If the mark needs a horizontal version, that is a **separate lockup
built later from the finished mark**, not a shape to generate up front.

---

## Banned token list

Paste in full into every prompt. Each entry is an observed failure, not
a precaution.

**Rendering artefacts that destroy vectorizability**
```
gradient, grey, greyscale, halftone, metallic, gold, silver, chrome,
foil effect, bevel, emboss, embossed, debossed, shadow, drop shadow,
glow, inner glow, highlight, specular, reflection, texture, paper
texture, grain, noise, hatching, cross-hatching, stipple, dither
```

**Drawing-quality failures**
```
sketch, sketchy, hand-drawn wobble, pencil, charcoal, brush stroke,
tapering stroke, variable stroke width, calligraphic, double outline,
offset outline, open path, broken path, stray line
```

**Unrequested subjects the models add anyway**
```
lettering, words, text, monogram, initials, banner, ribbon, scroll,
wreath, laurel, olive branch, shield, escutcheon, badge frame, circle
border, rosette, swoosh, sparkle, star burst, sunburst rays, paw print
(unless it is the subject), heart, bone (unless it is the subject)
```

**Presentation failures**
```
perspective, 3D, isometric, mockup, business card, letterhead, signage,
product shot, paper, desk, fabric, marble, watermark, signature,
copyright mark, border, frame, multiple variations, grid of options,
colour palette swatches
```

**Note on "multiple variations."** Models love returning a contact sheet
of four options in one image. This is useless — you cannot vectorize a
grid. Always forbid it explicitly.

---

## Seed-image handling

When a reference image is supplied, add this block immediately after the
subject block. Without it, the model copies the seed's rendering along
with its composition.

```
Reference usage: copy the SUBJECT and COMPOSITION only. Ignore the
reference's colour, metallic rendering, gradients, beveling, glow,
shadows, embossing, background, framing, lettering, and any card or
product shape entirely. Redraw from scratch in the construction
specified above.
```

Always run a **clean control** with no seed alongside the seed-attached
version. Observed pattern: the seed version holds composition and
likeness better; the clean version produces markedly better line and
mass quality, because a metallic seed bleeds shading into the output no
matter how firmly it is forbidden. You will usually want the composition
of one and the execution of the other, which tells you what to specify
more tightly on the next pass.

---

## Model-specific notes

**GPT Image 2** — follows long negative lists well. Responds to the
reduction target. Tends to add a containing frame if the mark feels
sparse; forbid frames twice if it persists.

**Nano Banana Pro** — strongest at clean solid-mass silhouettes and at
seed-referenced redraws. Tends to keep some shading from a metallic
seed; state the reference-usage block and the grey ban explicitly.

**Midjourney** — best line quality, worst instruction adherence. Expect
to fight added ornament and unrequested framing. Use `--no` for the
worst offenders in addition to the in-prompt list.

**Recraft** — can output vector directly, which sounds ideal and usually
is not: its vector output is often built from many overlapping shapes
that still need the full Stage 5 cleanup. Useful as a vectorizer, not
as the designer.

---

## Iteration discipline

- **One variable per revision.** Changing the idea and the construction
  in the same pass makes the result uninterpretable.
- **Do not iterate toward a fix that is structural.** If a monoline mark
  fails the reduction test, no wording change saves it — switch to solid
  mass and start the prompt again.
- **Stop at three passes per idea.** If an idea has not landed in three,
  the idea is either wrong for the model or wrong for the brief. Escalate
  to hand-drawing rather than prompting a fourth time.
- **Keep every reject.** The failure set is the argument you present to
  the client for why the chosen mark is chosen.
