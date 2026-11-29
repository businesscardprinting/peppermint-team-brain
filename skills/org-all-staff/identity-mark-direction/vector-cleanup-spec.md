# Vector Cleanup Spec

Auto-trace output is raw material, never artwork. This stage is where an
AI-generated mark becomes something that can be licensed, scaled,
separated, and stamped.

Budget real time here. A good trace still needs a manual node pass, and
skipping it is visible at large sizes and fatal at small ones.

---

## Step 1 — Prepare the raster

Before tracing:

- Confirm **pure black and pure white only.** Open the levels and clip
  any grey to one or the other. Grey pixels become extra vector shapes,
  and antialiasing becomes a fringe of slivers around every edge.
- Upscale to at least **3000px on the long edge** if it is smaller.
  Trace quality tracks input resolution directly.
- **Delete anything that is not the mark** — stray marks, signature-like
  artefacts, contact-sheet neighbours, framing.
- If the model returned a grid of variations, crop to one. Never trace a
  grid.

---

## Step 2 — Trace

Recraft or Vector Magic. Settings that matter:

- **Black and white / two-colour** mode, never full colour.
- **Curve fitting: smooth**, not detailed. Detailed mode chases
  antialiasing noise and produces hundreds of redundant nodes.
- **Despeckle on.** Removes isolated pixel clusters.
- **Corner threshold**: raise it for geometric marks so right angles stay
  right angles; lower it for organic marks so curves stay curves.
- Output **SVG**, not EPS, for easier inspection.

Trace twice at different settings and keep the better result. It costs
two minutes.

---

## Step 3 — The mandatory node pass

Non-negotiable. Auto-trace reliably produces:

- **Redundant nodes** — dozens where three would do. Simplify
  aggressively, then check the silhouette did not shift.
- **Near-duplicate stacked curves** — two paths a hair apart along the
  same edge. Delete one.
- **Non-symmetric halves** — the left and right of a "symmetric" mark
  will differ by a few units. Delete one half and mirror the other.
  Always. This single move is the largest visible quality gain
  available.
- **Corners rounded into curves** — restore them as actual corner nodes.
- **Curves broken into many short segments** — rebuild as one arc.
- **Open paths** — close every one. Foil masks and cut files require
  closed paths.
- **Overlapping shapes that should be one** — union them, so the mark is
  the minimum number of compound paths.

Then **rebuild what should be geometric as actual geometry.** If the
design called for a square module grid, snap to it. Circles become true
circles. Rectangles become true rectangles. Identical elements become
one element, duplicated. Repeated radii become one radius. A mark that
was constructed reads as constructed only if the final vector is
actually constructed — trace approximations of geometry always look
slightly wrong and nobody can say why.

---

## Step 4 — Enforce the production minimums

Measure, do not eyeball. At **final printed size**, check:

- Minimum stroke or mass width against the process minimum.
- Minimum negative gap or cut-out width against the same figure.
- Minimum enclosed counter area.
- No isolated element below the process minimum.

House figures live in the print QC skill's reference files. Do not
re-derive them from general knowledge. If a figure is unknown, say it is
unknown rather than guessing.

Where the mark fails, fix it in the **artwork**, by thickening masses
and opening gaps — not by scaling the mark up on the piece, which just
moves the problem.

---

## Step 5 — Build the deliverable set

- **Master**: one AI or SVG, single artboard, mark centred, all paths
  closed, no stray points, no clipping masks, no live effects, no
  embedded raster.
- **Solid one-colour version** — the master. Everything derives from it.
- **Reversed version** — verified separately, because reversed marks lose
  apparent weight and often need masses thickened.
- **Reduction-locked version** if the mark needs simplification below a
  certain size — fewer cut-outs, thicker masses.
- **Horizontal and stacked lockups** with the wordmark, built in real
  type, with the type outlined only in the production copy.
- **Clear-space rule** stated as a fraction of the mark's own height.
- **Minimum size** stated in mm, per process.

Naming and packaging follow the file-output standard.

---

## Step 6 — Hand off

Any piece that will be printed, stamped, cut, or embroidered goes to the
print QC skill before it is shown to a client or sent to a vendor. This
spec ends at a clean, correct vector. It does not certify manufacturability.

---

## Quick reject list

Do not ship a vector with any of these:

- open paths
- stray single points
- grey or near-black fills instead of pure black
- a "symmetric" mark whose halves are not mirrored copies
- more than roughly 3× the nodes a human would have drawn
- live effects, blends, gradients, or transparency
- embedded raster of any kind
- type that is not outlined, in the production copy
- overlapping duplicate paths along the same edge
- geometry that is nearly-but-not circular, square, or aligned
