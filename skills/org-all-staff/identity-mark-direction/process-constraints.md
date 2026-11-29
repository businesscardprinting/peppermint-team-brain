# Process Constraints

The reproduction process is a **design input, not a downstream check.**

A mark drawn without knowing how it will be made is a mark that gets
redrawn. By the time print QC catches a hairline that will not release
in foil, the idea has been approved, the client is attached to it, and
the fix is a compromise instead of a decision. Deciding mass-versus-line
at Stage 1 costs nothing; discovering it at Gate 2 costs the mark.

Division of labour between this skill and print QC:

- **This skill** uses process to decide *how the mark is constructed* —
  mass or line, minimum feature size, gap widths, detail budget,
  symmetry tolerance.
- **Print QC** verifies *whether the finished file can be made* on the
  specific substrate, at the specific size, with the specific vendor,
  and owns the authoritative numbers.

Both need the process. Only one of them owns the specifications.

---

## Authority of the numbers

**The figures below are working design guidance, not house
specifications.** They exist so a prompt can be written before QC runs.

The authoritative minimums live in the print QC skill's reference files
(`house-minimums.md`, `PRODUCTION-RULES-EXPORT.md`). Where those files
give a figure, **that figure wins.** Where a substrate, foil, or vendor
is unusual, ask rather than assume — a confident wrong minimum is worse
than an admitted gap.

Never quote a number from this file to a client or a vendor as a house
specification.

---

## Process characteristics

For each process: what it does to fine detail, and what that means for
construction.

### Foil stamping
Heated die presses foil onto stock. Fine detail **fills in or fails to
release.** Uncoated and cotton stocks are more forgiving of pressure but
absorb detail; the softer the sheet, the more the image spreads.

- **Construction: solid mass.** Monoline marks are the classic foil
  failure.
- Interior detail as generous negative cut-outs, not lines.
- Isolated small elements are the first thing to fail — avoid entirely.
- Tight interior corners round off; do not rely on crisp inside corners.
- Large solid areas can look mottled on a textured stock. Break very
  large masses or accept the texture as character.
- Matte foils show detail loss more visibly than bright foils.

### Letterpress
Inked relief impression. Similar physics to foil, plus **ink squeeze**
spreading the image slightly outward.

- Solid mass preferred; light line is possible but spreads.
- Large solid areas are the hard case — they show mottling and
  over-inking. A mark that is mostly open works better than one that is
  mostly ink.
- Expect apparent weight gain. Draw slightly lighter than target.

### Emboss and deboss
Sculpted, no ink. Legibility comes from **shadow**, so the mark must
read purely as shape.

- Solid mass, generous.
- Detail is lost far faster than in any ink process.
- Fine interior cut-outs disappear entirely — remove them.
- Showthrough on the reverse side is a layout constraint, not a mark
  constraint, but flag it early.

### Offset and digital printing
Most forgiving. Fine line is viable.

- Either mass or line, subject to the reduction arithmetic.
- Reversed detail is the failure case — reversed marks lose apparent
  weight and need masses thickened and gaps opened.

### Screen printing
Mesh limits detail; ink spreads.

- Solid mass strongly preferred.
- Small counters and fine gaps close up.
- On fabric, worse again.

### Embroidery
Coarsest common process by a wide margin.

- Solid mass only, heavily simplified.
- Small detail is impossible, not merely risky.
- Usually needs a **dedicated reduction-locked version** with detail
  removed rather than scaled.

### Laser cut, die cut, vinyl
Geometry is exact but **material has structural limits.**

- Every path must be closed.
- Islands need holding — a cut-out that becomes a detached island falls
  out. Check every enclosed negative shape.
- Thin connecting bridges break in handling.
- Weeding vinyl by hand sets a practical floor on small detail.

### Etch and engrave
Fine detail is achievable; **contrast** is the constraint.

- Both mass and line are viable.
- Depth is uniform, so overlapping tonal effects do not exist.

---

## The reduction arithmetic

Do this before choosing mass or line. It is one line of maths and it
settles the argument.

```
stroke at final size  =  stated stroke fraction  ×  final mark width
```

A stroke specified at 1/90th of image width, on a mark printing 8mm
wide, is 0.09mm.

Compare that against the process floor. Indicative orders of magnitude
only — confirm against house minimums:

- ink processes tolerate the finest detail
- foil, letterpress and screen need substantially more
- emboss needs more again
- embroidery needs the most by a wide margin

If the arithmetic fails, **the answer is solid mass.** Reword nothing;
rebuild the construction. A stroke that is physically too thin cannot be
prompted into existing.

---

## Multi-process marks

Most identities hit several processes. Rule: **construct for the
coarsest process in the set, then verify the finest.**

A mark built for embroidery works in offset. A mark built for offset
does not survive embroidery. Building to the coarsest constraint is the
only order that avoids a second drawing.

Where the coarsest process would gut the idea, that is a legitimate
design decision to surface, not a problem to hide: either the idea
changes, or the client accepts a **simplified secondary version** for
that process, with the cost of maintaining two marks stated plainly.

---

## The prompt block

Once the process is known, this block goes into every prompt, filled in
from the brief. It sits inside the construction section of the scaffold.

```
This mark will be reproduced by [PROCESS], printing [SIZE]mm wide on
[SUBSTRATE]. Therefore:
- [SOLID BLACK MASS ONLY, no strokes or outlines anywhere
   | MONOLINE, single stroke weight throughout at 1/[N]th of image width]
- No positive element, negative cut-out, or gap narrower than
  1/[N]th of the image width.
- [Process-specific rule, e.g. interior detail as generous negative
   white space only, never as drawn lines]
- [Process-specific rule, e.g. no isolated detached elements]
- Must read clearly at [SIZE]mm with all detail intact.
```

Stating the process in the prompt does measurably improve output beyond
the mechanical constraints alone — the models have absorbed real
conventions about what stamped and engraved marks look like. Name the
process, then still specify the geometry. Do not rely on the name alone.
