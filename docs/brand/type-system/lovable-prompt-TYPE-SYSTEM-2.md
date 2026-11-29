# TYPE-SYSTEM-2: corrected font files, tracking tokens, and the swirl i-dot

## Context
Austin reviewed the TYPE-SYSTEM-1 preview. He found two problems:
1. The coral swirl is missing from the "i" in the header wordmark.
2. The text looks heavy and cramped, with letters running into each other.

Both were measured and the root causes found.
- **Body font.** The v0.3 files were too heavy: body Regular was as dark as a typical semibold. The letter spacing was about half of normal. On top of that, auto-kerning tightened about 1,400 pairs further.
- **Headings.** The serif headings were spaced almost letter-to-letter. The site then added Kyoto-era negative tracking (−0.025em) on top.
- **Wordmark.** The swirl path is in the SVG, but the `<g transform>` that positions it was dropped. The swirl was therefore drawn far outside the viewBox.

All of this is fixed in the attached files. This job is code only: no database. Build it, but **do not publish**; Austin publishes.

## Attached
- Seven corrected WOFF2 files (v0.4). Each one **replaces** the file of the same name in `/public/fonts/peppermint/`. Keep the same family names and weight ranges. PeppermintHand is unchanged.
  - PeppermintGrotesk-Regular
  - PeppermintGrotesk-Medium
  - PeppermintPress-Light
  - PeppermintPress-Regular
  - PeppermintPress-Heavy
  - PeppermintPress-Italic
  - PeppermintSpec-Mono
- `peppermint-wordmark.svg`. The swirl's position is now baked into its path, and the file contains no `transform` anywhere.
- `type-v04-proof.png`. The target look, on dark and light backgrounds.

## Part 1: fonts
1. Replace the seven files.
2. Bump the font URLs with a version query (for example `?v=4`) in the @font-face rules and the preload links, so that browsers and the CDN drop the old files.
3. Keep `font-display: swap`. Keep the preload on Press Light and Grotesk Regular only.

## Part 2: wordmark (the missing swirl)
1. Replace the paths in `PeppermintWordmarkNew.tsx` (and any other copy of the new wordmark) with the two paths from the attached SVG, exactly as given.
   - The letters path keeps `fill="currentColor"`.
   - The swirl path keeps `fill="#FF4F5E"`.
   - Keep the viewBox `227.4 -18.58 1000.60 186.28`.
2. Do not add a `<g>` wrapper or a `transform`.
3. Set `overflow="visible"` on the `<svg>` so the swirl's top is never clipped.
4. Verify in the DOM that the coral path's bounding box sits at roughly x 1000–1054 and y −17 to 29 in viewBox units. That position is above the "i".
5. Check the header, footer, mobile menu, admin shell and auth pages.

## Part 3: type tokens (peppermint mode only)
Scope every change under `html[data-type-system="peppermint"]`. Legacy mode must stay exactly as it is.

The current values were tuned for PP Kyoto. Our fonts now carry their own correct spacing, so most of the negative tracking comes out.

| Token or rule | Now | Set to |
|---|---|---|
| `h1, h2, h3` base letter-spacing | −0.025em | **−0.012em** |
| `--text-display-1--letter-spacing` | (current) | **−0.018em** |
| `--text-display-2--letter-spacing` | −0.025em | **−0.015em** |
| `--text-display-3--letter-spacing` | −0.02em | **−0.01em** |
| `--text-title--letter-spacing` (H3–H5, Press Regular, 18–30px) | −0.01em | **0** |
| Accent italic: `.font-serif`, `h1 > em`, `.accent-serif`, `.work-area h1 em`, etc. | −0.02em / −0.005em | **0** |
| Body, lead and caption (Grotesk) | normal | **normal** (no change) |
| Text at 13px and below in Grotesk (captions, helper text, table cells) | normal | **+0.005em** |
| `.admin-metric-value` | −0.01em | **0** |
| Uppercase Spec labels (`type-micro`, `type-kicker`) | as is | as is (0.08em is right) |

Line heights, peppermint mode only:

| Role | Line height |
|---|---|
| display-1 | **1.04** (if lower) |
| display-2 | **1.08** |
| display-3 | **1.12** |
| title | **1.25** |
| body | 1.6–1.65, unchanged |

Weights:
- **Accent italic.** Remove the `font-weight: 300 !important` from `.accent-serif` and the other italic-accent rules in peppermint mode, and use 400. The Italic file covers 100–900, so this is only about not forcing a value, but it keeps the rule honest.
- **Anything asking for 600 or 700 in Grotesk** (`font-semibold`, `font-bold`, h4–h6 at 600). This now resolves to Grotesk Medium (450–900), which is correct. Leave it; do not add synthetic bold. Add `font-synthesis: none` on `html[data-type-system="peppermint"]` so the browser never fakes a bold or italic.

## Part 4: check and report
At 390, 768 and 1280px, check:
- the homepage
- `/postcards-flyers/postcards`
- cart
- one admin order detail page

Report:
- a screenshot of the header showing the coral swirl over the "i";
- any overflow or wrapping caused by the slightly wider body text, fixed with tokens only;
- the total font payload on first load.

**Trust line.** If the theme is built differently from the above, take the closest fit and tell me. Build only. Do not publish.
