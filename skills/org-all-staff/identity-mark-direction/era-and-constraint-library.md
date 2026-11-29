# Era and Constraint Library

Use these instead of naming agencies or designers. An era or a manufacturing
process constrains geometry; a designer's name only requests a mood, and the
model answers with an average.

Pick ONE era and ONE to THREE construction constraints. Do not stack eras —
"Art Deco meets Japanese mon meets Swiss" produces nothing.

---

## Eras and media

Each entry lists what it actually constrains, what it is good for, and where
it fails. The constraint column is what you paste into the prompt.

### Steel-plate engraving, c. 1890–1930
**Constrains:** uniform hairlines, parallel line shading, no solid mass, tight
registration, everything drawn as line.
**Good for:** finance, spirits, apothecary, heritage, anything wanting gravitas.
**Fails at:** small sizes and foil — hairlines plug or drop out. Do not pair
with foil stamping under 25mm.

### Art Deco / setback moderne, c. 1925–1939
**Constrains:** stepped ziggurat forms, 30/60/90 angles, strict vertical
module, bilateral symmetry, solid mass with thin accent rules, radiating fans.
**Good for:** hospitality, salons, theatres, civic pride, American downtown.
**Fails at:** organic subjects — animals and plants fight the geometry unless
you commit to full stylisation.

### Bauhaus / early modern trademark, c. 1920–1935
**Constrains:** circle-square-triangle primitives only, compass-and-ruler
construction, no ornament, flat mass.
**Good for:** industrial, technical, deliberately unsentimental brands.
**Fails at:** warmth, luxury, anything needing to feel handmade.

### Japanese mon / kamon, c. 1600 onward
**Constrains:** single solid mass inside an implied circle, radial or bilateral
symmetry, extreme reduction, designed to be stamped in one impression,
negative space as structural as positive.
**Good for:** anything stamped, foiled, embossed, or debossed — the form was
literally engineered for a single hit. Reads at 6mm natively.
**Fails at:** narrative or scenic content. One subject only, no exceptions.

### Swiss / International, c. 1950–1970
**Constrains:** grid, Helvetica-adjacent neutrality, optical rather than
mathematical alignment, no decoration, mass over line.
**Good for:** systems, institutions, wayfinding.
**Fails at:** personality and craft signalling. Reads corporate.

### American mid-century commercial mark, c. 1955–1972
**Constrains:** friendly geometric reduction, thick even strokes, generous
counters, confident single gesture.
**Good for:** consumer services, pets, food, family businesses.
**Fails at:** ultra-premium positioning.

### Hallmark / assay punch, 18th–19th c.
**Constrains:** shape must survive being struck into metal — chunky masses,
no fine interior detail, contained within a simple silhouette, absolute
symmetry.
**Good for:** jewellery, leather, small-batch makers, anything wanting
authority in 4mm.
**Fails at:** any subject needing more than three internal shapes.

### Livestock brand / maker's stamp, 19th c. American
**Constrains:** one continuous stroke of unvarying weight, no interior detail,
no enclosed counters smaller than the stroke width, must read burnt into hide.
**Good for:** ranch, western, workwear, spirits, deliberate roughness.
**Fails at:** refinement and detail.

### Heraldic escutcheon / bookplate, 16th–19th c.
**Constrains:** shield or cartouche containment, divided fields, charges placed
by rule, strict symmetry.
**Good for:** clubs, schools, kennels, estates.
**Fails at:** modernity, and it is the most overused luxury default in AI
output — use only with an unusual charge or a genuinely reduced treatment.

### Botanical / scientific plate, 18th–19th c.
**Constrains:** observed accuracy, uniform outline with sparse stipple,
specimen isolated and centred.
**Good for:** apothecary, florist, tea, natural products.
**Fails at:** reduction. Detail is the point, so small sizes are out.

### Woodblock / letterpress cut, c. 1450–1900
**Constrains:** chunky positive forms, ink-trap corners, slight irregularity,
no hairline below stroke minimum, designed for relief printing.
**Good for:** print shops, bakeries, breweries, anything artisanal.
**Fails at:** precision-luxury positioning.

### Neon and sign-painting, c. 1930–1960
**Constrains:** single continuous tube path, uniform width, no dead ends,
minimum bend radius.
**Good for:** bars, diners, motels, nightlife.
**Fails at:** anything needing to work in one flat colour on paper — the
charm is in the medium, which you lose immediately.

### Rubber stamp / office cancel, 20th c.
**Constrains:** heavy weight, broken and eroded edges, contained in a
rectangle or circle, no fine detail.
**Good for:** deliberately utilitarian, archival, bureaucratic-chic brands.
**Fails at:** luxury. Reads ironic.

---

## Construction constraints

Combine one to three with your era. These are the sentences that actually
change the output.

**Stroke and mass**
- One single stroke weight throughout, no exceptions, at 1/90th of image width.
- Solid mass only, no outlines or strokes anywhere.
- Line only, no solid fills anywhere.
- Every negative gap at least as wide as the stroke.

**Geometry**
- Built on a square module grid; every width, height and gap a whole number of modules.
- Angles restricted to 0, 45 and 90 degrees only.
- Angles restricted to 0, 30, 60 and 90 degrees only.
- Every curve is an arc of one single repeated radius.
- Every corner radius identical throughout.
- Constructed with compass and straightedge only — circles, squares, triangles, arcs.

**Symmetry**
- Bilateral symmetry about the vertical axis, exact.
- Radial symmetry, four-fold or five-fold.
- Deliberately asymmetric with optically balanced mass — no mirroring.

**Containment**
- Fits an implied circle, touching it at no more than three points.
- Fills a square edge to edge.
- Contained in a simple silhouette with no elements breaking the outline.
- No containing frame of any kind.

**Reduction**
- Reads clearly at 6mm / 8mm / 12mm tall.
- Survives being embroidered at 25mm — no detail under 1mm.
- Survives a single foil hit — no isolated element under 0.5mm.
- Legible as a solid black silhouette with all interior detail removed.

**Continuity**
- Drawn as one single unbroken continuous path.
- Every path closed; no open ends anywhere.
- Two subjects share one contour.

---

## Pairings that work

Tested combinations, as starting points:

- **Foil-stamped small format** — Japanese mon + solid mass only + reads at 6mm.
- **Ranch / workwear** — livestock brand + one continuous unbroken path + no counter narrower than the stroke.
- **Downtown hospitality** — Art Deco setback + square module grid + bilateral symmetry.
- **Kennel or club with real heritage** — hallmark punch + contained silhouette + reads at 8mm. Escutcheon only if the charge is genuinely unusual.
- **Technical or industrial** — Bauhaus + compass and straightedge + one repeated arc radius.
- **Artisanal food and drink** — woodblock cut + chunky positive forms + ink-trap corners.

## Pairings to avoid

- Steel engraving + foil under 25mm. Hairlines will not release.
- Botanical plate + any reduction target under 20mm.
- Escutcheon + luxury + gold. This is the generic AI default; you will get it whether you ask or not.
- Neon + single-colour print. The medium is the idea and print discards it.
- Any two eras at once.
