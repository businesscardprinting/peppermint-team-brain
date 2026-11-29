# TYPE-SYSTEM-3: keep the current fonts live; ship only the new wordmark and Peppermint Hand

## Decision (Austin, 18 Oct)
The custom Peppermint fonts (Press, Grotesk, Spec) need more refinement before they go public. For now:
- **The live site keeps its current fonts**: PP Kyoto, PP Air and PP Air Mono, with today's tracking, colours and accent styling. Everything typographic goes back to exactly how it was before TYPE-SYSTEM-1 (including the accent italic colour), on the storefront, admin and Studio chrome.
- **The new vector wordmark does go live**, with the coral swirl as the i-dot.
- **Peppermint Hand** (Austin's handwriting) is added, but used sparingly. Details are in Part 3.

Austin needs to publish other changes soon, so this must leave the build in a safe, publishable state. Build only. Do not publish. This job is code only: no database.

This message runs after TYPE-SYSTEM-2. Keep the TYPE-SYSTEM-2 font and token work in the repo, but only behind the preview switch.

## Part 1: fonts back to the current set
1. Default `TYPE_SYSTEM` to `'legacy'`. The `?type=peppermint` preview override stays, so Austin can keep reviewing the custom fonts on the preview. Keep all the Peppermint font files and the peppermint-mode CSS.
2. In legacy mode, do not preload or load Press, Grotesk or Spec at all. No preload links, and no @font-face that the page triggers. The custom fonts should load only when `?type=peppermint` is on.
3. Legacy mode must look identical to the site before TYPE-SYSTEM-1: fonts, letter-spacing, line heights, weights, and the accent italic colour.
   - Check this against the last published version on the homepage, a product page, cart/checkout and one admin page.

## Part 2: the wordmark, always on
1. Decouple the logo from `TYPE_SYSTEM`. Add a separate constant, `LOGO = 'wordmark' | 'legacy'`, defaulting to `'wordmark'`. The new wordmark then shows in **both** type modes. Rolling back the logo is a one-line change; keep the old logo assets.
2. Use the attached `peppermint-wordmark.svg` as an inline vector SVG. It must never be live text, a font or an `<img>` of a raster.
   - It is two flat paths: the letters with `fill="currentColor"`, and the swirl with `fill="#FF4F5E"`.
   - No `<g>`, no `transform`. Set `overflow="visible"`.
   - If TYPE-SYSTEM-2 already put these exact paths in `PeppermintWordmarkNew.tsx`, just confirm that. Otherwise replace them.
3. Places: header, footer, mobile menu, admin shell, and auth/login pages.
4. The nav is back in PP Air, so recheck the vertical alignment. The wordmark's letter x-height should line up with the nav text, and the swirl rises above it on purpose.
   - Size: about 150–170px wide on desktop and about 120px on mobile.
5. Verify in the DOM, in legacy mode, that the coral path's bounding box sits at about x 1000–1054 and y −17 to 29 in viewBox units. That is directly above the "i". Include a cropped screenshot of the header at 1280 and 390 in your report.
6. Favicon, app icons and the Open Studio swirl stay as they are.

## Part 3: Peppermint Hand, only where a handwritten note belongs
`PeppermintHand-Regular.woff2` is already in `/public/fonts/peppermint/` from TYPE-SYSTEM-1.
1. Keep the `font-hand` utility. Load the Hand font in both type modes, but lazily: `font-display: swap`, no preload, and it downloads only on pages that use it.
2. Use it only where the copy is genuinely a personal, handwritten-style note from the studio. Aim for **3 to 5 places, not more.** Good candidates:
   - a short signature or margin note in the About / founder story;
   - a small "thank you" line on the order-confirmation or thank-you page;
   - one hand-annotated note on the homepage or a case study, like a note pencilled on a proof ("real foil, not a render"), if there is a natural spot.
3. Never use it for:
   - body copy, headings, nav, buttons, prices, form labels or legal text;
   - anything in the admin, emails, PDFs, or the Studio canvas or print output.
4. Size: at least 20px. Use the text colour or the coral accent, and a slight rotation (−1° to −2°) is fine.
5. Keep each note short: one line, at most two. Write the words in our voice, and don't invent claims.
6. In your report, list exactly where you used it, with screenshots, so Austin can veto any of them.

## Report
- Legacy is now the default, and the custom fonts don't load unless `?type=peppermint`. Give the font payload on first load in legacy mode.
- Header screenshots (1280, 390) showing the coral swirl over the "i".
- The Peppermint Hand placements, with screenshots.
- Anything that differs from the last published version besides the wordmark and the Hand notes.
- Whether the build is safe for Austin to publish now.

**Trust line.** If the theme is built differently from the above, take the closest fit and tell me. Build only. Do not publish.
