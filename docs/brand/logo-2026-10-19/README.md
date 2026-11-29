# Peppermint wordmark: cleaned masters (19 Oct 2026)

These clean up the approved wordmark (swirl as the i-dot, e–p connector, t flick). The design is the same.

## What changed
- **t flick:** now starts exactly on the t stem and leaves the crossbar on a smooth tangent. The micro-step, the corner kink and the slight sag right of the stem are gone. The tip is also smoothed. This is the only change you can see.
- **e–p connector:** squared to the exact thickness of the e's crossbar, and the 0.005-unit step on its lower edge is removed.
- **Swirl:** nested transforms are flattened into plain path coordinates. Its shape and asymmetry are unchanged.
- **File hygiene:** coordinates are rounded to 2 decimals (about 60% smaller files), the viewBox now starts at 0 0 with the same size as before, and a `<title>` is added for accessibility.

## Which file to use
| File | Use |
|---|---|
| `peppermint-wordmark.svg` | **Website / app.** The letters follow the surrounding text colour; the swirl stays coral. A drop-in replacement for the live SVG. |
| `peppermint-wordmark-1c.svg` | Web, one colour: everything follows the text colour. |
| `peppermint-wordmark-positive.svg` / `.pdf` | Black letters, coral swirl, on light backgrounds. |
| `peppermint-wordmark-reversed.svg` | White letters, coral swirl, on dark backgrounds. |
| `peppermint-wordmark-1c-black.svg` / `.pdf` | **Foil, deboss, emboss, letterpress, die-making**: any one-colour job. |
| `peppermint-wordmark-1c-white.svg` | One colour, reversed out. |

Colours are RGB (#000000 and coral #FF4F5E). CMYK and Pantone values for coral get assigned at prepress until the brand guide fixes them.

## Minimum size
Below about **120px wide** (roughly **25mm** in print), use the swirl on its own. At smaller sizes the swirl turns into a speck and the e–p connector fills in.
