# Peppermint taste profile (v1, 2026-09-29)

Distilled from Austin's seed board (`logo-design-seeds.zip`, 297 unique images after de-duplication; about a third is noise such as fashion ads, jersey ads and interiors, which is ignored). Austin chose not to annotate the seeds. This is Claude's reading of what the marks have in common. Use it to steer Lane A ideas and prompts, not as a style to copy.

## The eight levers

Every Lane A brief picks one or two levers per direction, and a round must cover at least three different levers so the options are really different.

| # | Lever | What it is | Seed examples | Prompt language that worked |
|---|---|---|---|---|
| L1 | Soft-brutal fused letterforms | Very heavy letters, rounded corners, counters squeezed to slots or dots, letters touching and fusing into one mass | OMA, SG, mora, Jotex | "ultra-heavy rounded letterforms fused into one solid mass, counters reduced to small slots, soft corners, 1970s supergraphic" |
| L2 | Letter as object | One letter becomes the product or tool (M as arches, O as a bun, D with an ear) | HOFT furniture, bakery letters, M-arches | "the letter O is drawn as a round bread roll; everything else is plain heavy type" |
| L3 | Linocut or cut-paper folk figure in a tile | One figure knocked out of a solid rounded square, cut-edge rhythm, stars and leaf shapes | deer tiles, Matisse cut-outs | "white figure cut out of a solid black rounded square, linocut, carved edges, no outlines" |
| L4 | Enclosed monoline | One even line drawing a subject inside an oval, arch or circle; the frame and the drawing share the line | W in oval, MAD circle, fish, T-smile | "single continuous even-weight line, the frame and the subject share the same line" |
| L5 | Retro swash script | Confident connected script with long swashes and ball terminals, sign-painter energy | The Six, fivestar | "1950s sign-painter script, thick-thin, one long underline swash, ball terminals" |
| L6 | Hand-drawn character systems and badges | Friendly characters, sticker badges, wobbly lettering, a set rather than one mark | DAYS, sticker sheets, Artemis | "hand-drawn character, thick even outline, flat fills, sticker badge" |
| L7 | Bold abstract glyph | A single heavy symbol that could be a letter, a tool or a sign (asterisk, squircle blocks, Z) | asterisk, squircle grids, Z | "one heavy geometric glyph built from 3-4 rounded blocks" — check it does not read as an existing sign |
| L8 | Pattern as brand | A repeat carries the identity; the logo can be small | chocolate wrappers, Marou, Ethics | AI draws one motif; `pp_pattern.py` builds the repeat |

## Palette

- Grounds: cream, off-white, kraft, or one deep colour (forest, navy, oxblood, black).
- Accents: one or two flat saturated colours: tomato red, cobalt, forest green, mustard, pink.
- Black used as a colour. Duotone. Everything should feel printed: flat, opaque, no glow.
- Pick real colours with `pp_color.py` (Pantone, Chenhui foil and Colorplan/Gmund paper) and name them in the report.

## Anti-taste (reject on sight)

- Gold luxury serif wordmarks with thin hairlines (the "boutique hotel" default).
- Gradients, glows, 3D bevels, shading, drop shadows.
- Clip-art icons (scales of justice, generic tooth, generic leaf, globe).
- Thin corporate geometric sans set in wide caps.
- Anything in the `pp_type.OVERUSED` faces.

## What the levers changed (round 3 vs earlier rounds)

- Fennick & Ash (L1): from a flat geometric dovetail to fused, soft, heavy F&A. It has more character and passes foil at 24mm once same-foil gaps are merged.
- Good Dog Bakery (L2): from a mascot head to lettering where the O's are buns. It is warmer and more ownable, and passes letterpress at 45mm.
- Maison Oriel (L4): from spaced caps to one monoline arch-and-bottle. It needs 17mm or more in foil.
- Kestrel Rowing Club (L3): from a black silhouette to a linocut tile. It is letterpress-only at 30mm; too fine for foil, which suits the linocut look anyway.
- Halden (L7): rejected. It passed emboss but reads as a hashtag. L7 needs an explicit "must not read as #, +, X or any keyboard symbol" line and a visual check.

## Lessons

- The levers widen the range more reliably than adjectives do: naming a construction ("counters reduced to slots", "frame and subject share the line") gives distinct results; "unique, bold, modern" does not.
- L1 and L3 produce tight gaps by design. For same-colour foil, merge the gaps (`pp_fix --close-gaps`); for letterpress, check at the real size.
- L4 monolines need a size floor: report `pp_minsize` up front.
