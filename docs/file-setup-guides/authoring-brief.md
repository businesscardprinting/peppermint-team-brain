# Authoring brief — Print Peppermint "File Setup" guide cluster

You are writing guides for printpeppermint.com's new **File Setup** cluster (`/guides/file-setup/<slug>`). Print Peppermint is a specialty print studio (Berlin + US): hot foil, letterpress, emboss/deboss, die cutting, edge painting, spot UV, duplex/triplex thick cards, metal/plastic/wood cards, wedding suites, packaging. Audience: designers at every level — amateurs, in-house designers, agencies. Goal: the most useful, most citable file-prep reference on the web (SEO + AI answer engines), and fewer dirty files for our prepress team.

Work folder: `/home/claude/pp-guides/`. Read these first:
- `data/house-spec-v1.md` — **THE numbers.** Every minimum, tolerance, swatch name you state must come from here, verbatim. Do not invent or soften a number, do not quote a competitor's number as ours. If you need a figure that isn't in the spec, don't state a number — describe the principle, or put `[[CONFIRM: ...]]` in the text and list it in your notes file.
- `data/production-voice.md` — how Austin explains each technique (the physics + the honest constraint).
- The research notes at the bottom of this brief.

## Voice (non-negotiable)
- Studio voice, "we", authored by Austin Terrill. Direct, opinionated, technically fluent. Teach by physics and by touch: what the press physically does to the paper and why the rule exists. Lead with the verdict, then the why. Name the landmine before anything else.
- Concrete nouns over adjectives. No exclamation marks. No profanity. No marketing filler.
- BANNED: elevate, lasting impression, stand out, unlock, seamless, game-changer, delve, testament, embark, nestled, cutting-edge, state-of-the-art, next-level, unparalleled, "in today's", "in the world of", "look no further", "bring your vision to life", "one-stop shop". Avoid the mechanical triple-clause em-dash cadence. Run `python3 banned_phrases_check.py <file>` on your output and fix every hit.
- Never name vendors or suppliers (no Hank, 4over, Chenhui, Kurz, Scodix, Heidelberg…), never describe pricing methodology or margins, never mention AI tools. Don't claim owned presses or in-house machines ("we print on our Heidelberg"); describe the craft, not the factory. "We run", "we produce", "on press" are fine.
- Serve three levels at once: open each guide with a plain-language answer a beginner gets in 20 seconds; the body gives intermediates the rules; include "agency-level" detail (swatch names, overprint, PDF/X, trap direction, tolerance stack-ups) in clearly labelled sections so pros can skim to it.
- Answer-engine friendly: each H2 should be answerable on its own. Put the crisp rule in the first sentence under the heading. Use tables for anything numeric. Each guide gets 5–7 FAQ entries that are real searcher questions ("What is the minimum line weight for foil stamping?") with direct 2–4 sentence answers that repeat the number.
- Length: 1,800–3,200 words of body per guide. Depth over padding.
- Spelling: American throughout ("color", "gray", "center"). Units: millimeters first with points/inches in parentheses, e.g. "0.6 mm (1.7 pt)". Write "mm" with a space.

## Output format — TypeScript data, compiles first time
Write `out/<slug>.ts`:
```ts
import type { Guide } from "./guides";
export const <camelSlug>Guide: Guide = { ... };
```
`Guide` fields (required unless marked ?): slug, title, description (1-line dek), category (use "FILE SETUP"), heroImage ("/placeholder.svg"), metaTitle (≤ 65 chars incl. " | Print Peppermint"), metaDescription (140–160 chars), tags (string[]; include "file-setup"), relatedGuides (slugs), datePublished ("2026-09-30"), dateModified? , author ("Austin Terrill"), readingTime ("9 min"), faq? ({question, answer}[]), relatedProducts ({label, path}[]), content (GuideSection[]), ctaBlock? ({heading, primaryLabel, primaryUrl, primarySubtext?, secondaryButtons?: {label,url}[], tertiaryLinks?: {label,url}[]}).

`GuideSection` = `{ type, ... }` where type is one of:
- `"rich-paragraph"` — `text` supports `**bold**`, `*italic*`, `[label](/url)`.
- `"heading"` — `level: 2 | 3`, `text`, optional `badge` (small coral mono kicker, h2 only, e.g. "AGENCY LEVEL").
- `"table"` — `caption` (describes the data), `headers: string[]`, `rows: string[][]`, optional `note` (footnote, inline links ok). Cell text is plain (no markdown).
- `"rich-list"` — `items: string[]` (markdown inline ok), bulleted.
- `"list"` — `items`, `ordered?: true` for numbered steps (plain text).
- `"checklist"` — `items` (markdown inline ok) rendered with empty tick boxes. Use for preflight lists.
- `"callout"` — optional `badge` ("THE RULE", "LANDMINE", "WHY"), `text` (paragraphs split by "\n\n", inline markdown ok). Dark aside. Use 1–3 per guide.
- `"two-up"` — `columns: {label, text}[]` side-by-side panels (e.g. "DO" / "DON'T", "KNOCKOUT" / "OVERPRINT").
- `"figure"` — `figure: { key, alt, caption, ground?: "light" }`. key = your figure key (see below). Alt = literal description of the drawing. Caption starts "Fig. N — ".
There is NO faq block type and NO cta block type — use `faq` and `ctaBlock` fields.

Internal links (use these canonical paths only):
- New cluster: `/guides/file-setup` (hub), `/guides/file-setup/print-ready-files`, `/guides/file-setup/minimum-line-weight-and-type-size`, `/guides/file-setup/spot-color-and-pantone`, `/guides/file-setup/cmyk-rich-black-and-ink-limits`, `/guides/file-setup/letterpress-file-setup`, `/guides/file-setup/emboss-deboss-file-setup`, `/guides/file-setup/die-cut-file-setup`, `/guides/file-setup/edge-painting-design`, `/guides/file-setup/combining-print-finishes`
- Existing: `/guides/foil/foil-artwork-preparation`, `/guides/foil/foil-stamping`, `/guides/foil/best-paper-for-foil`, `/guides/foil/foil-combinations`, `/guides/foil/hot-foil-vs-digital-foil`, `/guides/letterpress/letterpress-printing`, `/guides/letterpress/best-papers-for-letterpress`, `/guides/embossed/embossing-vs-debossing`, `/guides/spot-uv/spot-uv-guide`, `/guides/thick/business-card-thickness`, `/guides/die-cut/laser-cut-file-setup-guide`, `/guides/sizes`, `/guides/sizes/business-cards`, `/guides/sizes/invitations-and-flat-cards`, `/guides/printing-methods/uv-printing`
- Pages: `/quote` (custom quote), `/samples`, `/paper` (paper library), `/business-cards`, `/wedding-invitations`, `/studio`, `/how-it-works/file-requirements`, `/how-it-works/proofing`
relatedGuides uses bare slugs (e.g. "letterpress-file-setup", "foil-artwork-preparation").

## Figures — the part that makes these guides worth linking to
3–5 original engineering diagrams per guide, authored by hand as SVG. They must teach something a paragraph can't: cross-sections of the press/paper, before/after at real scale, layer stacks, tolerance zones, correct vs wrong. No decoration, no stock-art, no icons for their own sake.

House figure style (match the existing site figures exactly):
- `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 H" width="100%" style="display:block;" font-family="Geist Mono, ui-monospace, monospace" font-size="11">` — width always 700, height as needed (220–460). No `<?xml` prolog, no metadata, no scripts, no external refs, no `<style>` blocks, no filters, no gradients except where physically meaningful (a foil sheen is NOT meaningful — use flat fills).
- Palette (fixed fills only): ink `#1C1A17`, secondary text `#7A756D`, rules/dimension lines `#B4AFA6`, paper/board `#F0ECE4`, white `#FFFFFF`, accent coral `#E8524A` (use for the thing to notice / the failing zone / the key line), foil gold `#B8923A` with lighter `#D9C08A` for foil areas, cotton fibre `#E4DDD0`, a dark stock `#2B2A28`, a spot ink blue `#2F4A7A` if a second ink is needed, pass green `#4F7A5A` sparingly for "OK".
- Labels in UPPERCASE mono with letter-spacing="1.5" for titles (fill #7A756D, top-left, like "FOIL · THE 0.6 MM RULE"), sentence-case 10–11px for annotations. Dimension lines with small ticks. Keep text ≥ 10px. Never let text overlap shapes or run off the viewBox (leave 16px margin). Right-hand annotation column pattern (like the site's anatomy figure) works well.
- Draw to scale when scale is the point (e.g. a line-weight ruler: state the magnification in the label, e.g. "SHOWN AT 20× · 1 mm = 20 px").
- Light ground only (no dark-ground figures).
- Save as `svg/<slug>-fig<N>-<short-desc>.svg`. Figure key = `fs-<short-desc>` (unique, kebab-case, prefix fs-).
- VERIFY every figure visually: `python3 -c "import cairosvg; cairosvg.svg2png(url='svg/X.svg', write_to='png/X.png', output_width=1400, background_color='white')"` then open the PNG with the Read tool and look at it. Fix overlaps, clipping, misalignment, wrong scale, anything that looks amateur. Iterate until it looks like a figure from a serious technical book. Geist Mono is installed for rendering.

## Deliverables per agent
1. `out/<slug>.ts` for each assigned guide.
2. SVGs in `svg/`, verified PNGs in `png/`.
3. `out/<slug>.notes.md`: figure key → filename map, word count, any `[[CONFIRM]]` items, and 2–3 hero photo ideas (a macro photograph of the finish/material the guide is about, described physically: stock, finish, light, angle — no text in the image).
Validate the TS parses: `npx -y esbuild out/<slug>.ts --format=esm --log-level=warning > /dev/null` (type-only import will be stripped; syntax errors surface).

## Research notes (sourced industry context — use for "why" and for noting where the industry disagrees; OUR numbers are the house spec)
- Competitor gap: nobody publishes a single per-process minimums matrix; numbers are scattered, dated and contradictory (letterpress minimum line quoted as 0.25 pt, 0.35 pt, 0.5 pt; foil line quoted from 0.25 pt to 0.5 mm). Nobody explains WHY rules exist. Our angle: explain the physics, give one number, say it's deliberately conservative so the file prints anywhere.
- Letterpress plates: photopolymer; inks are translucent (light ink on dark paper looks chalky; white/metallic need double hits). Ink gain in letterpress thickens positive strokes and closes reversed counters — hence reversed needs larger sizes. Halftones coarse (≈100–133 lpi max). Paper choice: cotton takes deep impression.
- Foil: heat + pressure through a metal die (magnesium, copper or brass); foil releases only where the die touches; gaps narrower than the foil can break cleanly "bridge" (fill in); fine lines break or fleck. Foil sits on top of the sheet; can't adhere over most inks. Registration between separate passes is mechanical.
- Pantone: C and U are the same ink formula; the difference is the paper — uncoated absorbs ink, dot/ink spreads, color reads flatter and darker/duller; always pick from the U guide for uncoated/cotton. Letterpress ink is translucent, so paper color shifts the printed color (blue ink on cream stock goes greener).
- CMYK: total area coverage limits — European ISO/FOGRA profiles ~300% for coated and uncoated; US GRACoL ~320% coated, ~280% uncoated. Rich black only for large areas; small type in rich black shows color fringes when plates misregister. PDF/X-1a flattens transparency and allows only CMYK/spot; PDF/X-4 keeps live transparency, layers, ICC. Bitmap line art 1200 ppi; photos 300 ppi.
- Die lines: industry uses a named spot swatch on its own layer, set to overprint, never a fill; names vary by shop (CutContour, Dieline, Artios_Cut) — the fix is to match the printer's name exactly; ours are in the house spec. Steel-rule dies bend a blade — very tight inside corners can't be formed, and cuts too close together tear the stock between them.
- Emboss/deboss: single-level dies (magnesium/copper), multi-level and sculpted (brass, hand-tooled). Emboss raises from behind (the back shows a recess); deboss presses in (the back may show a bump unless the stock is thick or duplexed). Combination die = foil and emboss in one pass, perfect register.
- Edge painting: needs thick stock (32 pt+); paint is applied to the stacked cut edges; the paint can wick slightly into faces on uncoated stock; rounded corners and shaped cuts can't be painted cleanly because the stack must be clamped flat and square.
- Bleed conventions differ: US/UK 0.125 in (3 mm); some German online printers use 1–2 mm. Ours: 3 mm.
- Sizes: US card 3.5 × 2 in (88.9 × 50.8 mm), EU 85 × 55 mm, ID-1 85.6 × 53.98 mm; A7 US invitation 5 × 7 in.
