---
name: "peppermint-art-director"
description: "Zero-touch AI art director for Print Peppermint: creates or rebuilds logos, marks, wordmarks, monograms, patterns and crests as production-clean vectors via Recraft, measured against foil/letterpress/emboss physics."
---

# Peppermint Art Director

Claude is the art director and the pressman. Recraft and Nano Banana are fabricators. Every job ends in a clean SVG that has passed automated preflight for its finish at its real printed size, and has passed Claude's own visual check at that size. The target is zero human touch; a designer is an exception path, not a step.

Use for: a customer with no logo (Lane A, create), a customer with a bad file such as a ChatGPT render, website JPEG or napkin sketch (Lane B, rebuild), monograms, script wordmarks, bilingual marks, repeat patterns, multi-foil crests, and in-house Peppermint work.

Companion skills, loaded when relevant: `identity-mark-direction` (the idea method: meaning, idea, constraint, reduction target), `print-peppermint-qc` (house minimums and the four gates), `peppermint-creative-art-direction`.

---

## 0. Setup (once per session)

1. Tools: the Recraft MCP connector (generate_image, image_edit, vectorize_image, crisp_upscale, request_upload_url). Firecrawl for reference scouting.
2. Network must allow: `img.recraft.ai`, `mcp.recraft.ai` (download SVGs, upload files), `registry.npmjs.org` (fonts), `collectionapi.metmuseum.org` and `images.metmuseum.org` (CC0 references). If a download fails with a proxy 403, tell Austin which host to allow. Never route around it.
3. Scripts live in the Project under `peppermint-team-brain: docs/art-director/`. Pull every `pp_*.py` and `requirements.txt` with `project_read`, write them into a working folder (for example `ppad/`), then `pip install -r requirements.txt --break-system-packages`.
4. Fonts: `pp_type.py` pulls any Google Font on demand via `npm pack @fontsource/<id>`. Licensed Pangram Pangram files go in `fonts/licensed/`.

## 1. The brief (always first)

Fill one structured brief. Four fields block because they change geometry:
1. Every reproduction process and finish (foil series, letterpress, emboss, die cut, offset, embroidery).
2. Smallest printed size in mm, and on what piece.
3. Whether a mark is already in market (signage, vehicles). A departure has a replacement cost; say so.
4. The one thing the mark must communicate.

Also: what the business is in one plain sentence; audience; substrate and colours; deliverables; banned cliches for the industry; Austin's taste notes. If a blocking field is missing, write the assumption down and carry it. Never stop the job over it.

## 2. Idea before prompt

Follow `identity-mark-direction` stages 1-2. Produce 2-4 genuinely different ideas, each one sentence stating a structural relationship (double reading, shared contour, negative space carries a second subject, the process becomes the mark, radical reduction), never an arrangement of subjects. Round 1 winners, for calibration: a dovetail joint; end grain cut by a saw kerf; T and L sharing one stem as a pillar; a dog whose ear is a croissant; kestrel wings as crossed oars; a window whose only light is a star; a sun whose rays are knives and forks.

Cross-industry references: name the idea abstractly, pick 2-3 donor worlds that share it but not the category (watch dials for a dental clinic, bookbinding tools for a law firm), and pull references only from those. Every reference gets exactly one written job ("silhouette only", "how shields are divided"). We borrow construction, never a mark.

Reference sources, best first: Met Museum Open Access (CC0, free API: `/public/collection/v1/search?hasImages=true&q=...`, check `isPublicDomain`), other museum open-access collections, trademark and logo archives, staff-supplied Pinterest boards. Do not crawl Pinterest. Never train a Recraft custom style on third-party logos; only on Peppermint's own work.

## 3. Prompt anatomy (what worked)

One prompt per idea, in this order:
1. Subject and idea: "A single flat black logo symbol on a pure white background. Idea: ..."
2. Construction rules: solid mass or monoline; symmetry; angle set; minimum feature "no gap or part thinner than 1/N of the image width".
3. Process block: "This mark will be [hot-foil stamped / letterpress printed / blind embossed] [W] mm wide on [stock] and must read at [W] mm." Naming the process measurably improves results.
4. Forbidden list: no text (unless lettering is the job), no frame, no shading, no gradient, no texture, no 3D, no outlines.

Multi-colour work (spot inks, two foils): specify exact flat hex colours, "exactly two flat colours plus white", and "touch edge to edge but never overlap".

## 4. Tool routing

| Need | Tool / model | Notes |
| --- | --- | --- |
| Exploration of a new mark | `generate_image`, `recraftv4_1_vector`, n=2-3 | About 2 credits per image |
| Finals, multi-colour flats, lettering | `recraftv4_1_pro_vector`, n=2-3 | About 12 credits per image; clearly better |
| Redraw a customer file (Lane B) | `image_edit` with `nano_banana_pro` | About 20 credits. CROP the element first; a full photo comes back unchanged |
| Reference-led composition | `image_edit` + `nano_banana_pro` with 1-3 CC0 refs | Good for composition, poor at simplifying. Then regenerate clean with Recraft vector from the derived text brief |
| Vectorize a clean raster | `vectorize_image` (1 credit) or `pp_trace.py` (potrace, free) | Both fine on clean black-and-white |
| Upscale a tiny source | `crisp_upscale` (1 credit) | Also a cheap way to see a public logo URL |
| Local file into Recraft | `request_upload_url`, then `curl -X PUT --data-binary @file` | Returns an img.recraft.ai URL |

Recraft outputs are public URLs, so chain them straight into the next tool. Download every SVG with `curl -o` from `image_urls`. Previews also land in tool-results as WEBP, which is how you see each result immediately.

## 5. Production pipeline (scripts)

```
python3 pp_clean.py raw.svg --width-mm W -o clean.svg          # booleans, white shapes -> holes, bg out, one black path
python3 pp_preflight.py clean.svg --width-mm W --process foil  # foil | letterpress | emboss | die_cut | offset
python3 pp_fix.py clean.svg --width-mm W --process foil -o fixed.svg [--close-gaps] [--weight-up-mm 0.1 --no-local]
python3 pp_minsize.py clean.svg foil letterpress offset         # smallest printable width per process
python3 pp_run.py jobs.json -o review.png                       # batch: trace/clean/preflight + review sheet at real size
python3 pp_separate.py art.png -o sep/ [--max-colors 6]          # one vector plate per flat ink + one-colour union
python3 pp_trap.py --first copper.svg --second gold.svg --width-mm W --trap-mm 0.3 -o trap/
python3 pp_pattern.py motif.svg -o tile.svg --layout half-drop --scale 0.6 --rotate2 180 --preview p.png
python3 pp_type.py specimen "NAME" --families "A,B,C" -o sheet.png
# pp_lockup.py (Python API): text_path(), svg_path(), move_to(), write_svg() for type + symbol lockups, any script incl. Arabic
```

`--width-mm` is always the printed width of the INK (the mark itself), not the artboard.

House numbers (from `print-peppermint-qc`, Austin's rulings win): hot foil fails below 0.6mm lines and 0.45mm gaps; letterpress hairline 0.4pt; emboss stroke about 1.5pt; die-cut interior radius about 0.05in; foil-to-foil trap 0.3mm. Tapering tips and sharp inside notches are warnings, not failures.

## 6. Judge, then fix: the loop

For every candidate:
1. Clean, then preflight at the real size and finish.
2. Look at it: render to PNG at real size on a card mock (pp_run does this) and at full size. Reject on sight: generic idea, unintended reading, grey, lumpy curves, nearly-but-not symmetry, lettering you did not ask for.
3. Route the fix:
   - Execution fault (a serif or shaft slightly under floor, tiny gap): `pp_fix.py`. Local thicken or open for marks; `--close-gaps` when both sides are the same foil; `--weight-up-mm` (even, never local) for type.
   - Design fault (too much detail for the size, the idea is lost at size): rewrite the prompt with fewer, bolder parts and regenerate. Never patch it in code.
   - Type that fails its finish: choose a sturdier face or weight, or report the minimum size. Never local-patch letterforms.
4. Preflight PASS is necessary, never sufficient. The final gate is Claude's eye at real size. Round 1 proof: auto-thickened Maison Oriel passed every number and looked amateur. Rejected.
5. When a finish cannot work at the requested size, say so with the number from `pp_minsize.py`, and propose the alternative (bigger, letterpress instead of foil, drop the tagline). This is the sales conversation.

## 7. Typography

- Logotypes: real typeface as skeleton, delivered only as outlines, plus one custom move (a redrawn letter, shared stroke, ligature, cut terminal) built in code on the real outlines. The client never receives a font file. Open Google Fonts licences allow logo use.
- Selection: set the actual name in 20-40 long-tail candidates with `pp_type.py specimen`, pick by eye.
- Blocklist: never use the AI-tell faces in `pp_type.OVERUSED` (Playfair, Montserrat, Poppins, Cormorant, Fraunces, Instrument Serif, DM Serif and others). Nano Banana defaults to exactly these, so re-set any AI lettering you keep unless it is custom script.
- AI lettering is right for scripts, brush lettering, mascot signage and anything meant to look hand-made. It still goes through preflight and `pp_minsize`.
- Arabic and other RTL scripts: set only in real fonts via `pp_lockup.text_path(..., subset="arabic")`; HarfBuzz handles joining and order. Never let an image model draw Arabic. A native reader proofs before anything prints. Prefer a single family covering both scripts (Alexandria worked well).
- Secondary type (taglines, contact details) is set normally in a real font. This is where foil and letterpress minimums bite first.

## 8. Lane B specifics (rebuilds)

1. Find the best source. A logo on the customer's website often beats their attachment: use Firecrawl `branding` format to get the logo URL.
2. Inventory every element and assign each to its finish.
3. Crop elements (never send a whole photo to Nano Banana), redraw black on white or in exact flat colours, then vectorize.
4. Deliver two versions: faithful (same design, clean) and optimized (Peppermint's opinion: real type, tagline off the mark, sizes fixed for the finish).
5. Colour jobs: `pp_separate.py` gives one plate per ink plus a one-colour version for foil or emboss. Report `pp_minsize` per process.

## 9. Patterns and multi-foil

- Patterns: AI draws ONE motif; `pp_pattern.py` builds the repeat (block, half-drop, brick, diamond). Seamless by construction; always preview a 3x3 or 4x4 repeat in the real ink and stock colours.
- Two foils: separate, then `pp_trap.py`. The larger or background foil stamps first; the detail foil stamps second and overlaps the first by 0.3mm only along shared edges, never onto bare paper. Preflight each plate at its own printed width. Note to Hank any place a plate needs a sub-floor knockout.

## 10. Deliverables

Per job folder: `finals/` (one clean SVG per approved direction and finish, named `client_direction_finish-size.svg`), plates and trap files when relevant, a review sheet PNG (vector, overlay, real-size card mock), and a short report: idea sentence, finish, size, preflight verdict, min sizes, open questions. Save to the session outputs folder. Later this moves to a per-customer folder keyed to the customer's account.

## 11. What not to do

- Do not show Austin anything that has not passed preflight and your own look at real size.
- Do not send the raw Recraft SVG anywhere: it contains grey antialias shapes and stacked white shapes.
- Do not ask image models for fine text, QR codes, or contact details; typeset those.
- Do not name designers or agencies in prompts; name eras, media and manufacturing processes.
- Do not quote EXTERNAL minimums to a customer or vendor as house specifications.