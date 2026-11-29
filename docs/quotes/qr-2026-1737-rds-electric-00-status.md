# QR-2026-1737 · Stephen Sheak @ RDS Electric · status

Updated 2 Nov 2026 ~14:20 UTC (Cowork, after Austin's call with Stephen).

## Where it stands
- **Austin owns the thread.** Nothing goes to Stephen until Austin has reviewed it personally ("Don't send it to him yet"). The quote is unchanged; its existing options include a hot-foil premium at $745+.
- **Review page (private artifact):** "RDS Electric Proof Review", https://claude.ai/artifact/Wg18Wwqrigw1NLKkR6DnAq. It has the three options with exact renders, mood shots, plates, QR and checks.
- **Print package:** sent to Austin in chat (RDS_print_package.zip). Working files are in the Cowork scratchpad and will be lost when the session ends. If Austin approves, re-attach them to the quote via `agent_upload_ticket`.

## What Stephen wants (from the call)
- Keep his GPT design as close as possible: gradients, hotspots, black leather, copper and blue, the back icons.
- The QR matters most: his vCard.
- Raised effects aren't a priority and foil isn't a dealbreaker. Black edges preferred, white OK.
- 18 or 20pt is fine.
- Wants to close midweek. Reads email 8–9 pm ET. Waiting on the sample pack.
- Target close $200–400 now. Next order: buy the source files and go fancier (painted edges, etc.).

## Options teed up (prices use the Quick Ship rule)
1. **Cold foil (4over Akuafoil) + front spot UV, 16pt.**
   - 500 $375–380 · 1,000 $560 · 2,500 $840 (cost $124.76 / $191.30 / $295.27).
   - Only available as hang tag 16PT-HTAKFOSPUVFR-2X3.5 with "No Drill Hole"; colorspec 5/5; spot UV front only. Confirm trim and the no-hole run before promising a date.
2. **18pt silk + flat spot UV both sides.**
   - 500 $170 · 1,000 $185 · 2,500 $400.
   - Budget alternative, 16pt matte + spot UV: 500 $105 · 1,000 $120.
3. **20pt soft touch + raised spot UV.**
   - 100 $165 · 250 $220 · 500 $280.
   - The raised plate stops 1/8 in inside trim. Honeycomb walls are 0.30 mm, so drop them from the raised plate if the vendor flags it.
4. **Painted edges (custom shop, about 3 weeks):** not quoted, since he's in a hurry. Pitch it for the next order.
- **Axiom Print:** no single CMYK + spot UV + painted-edge product; it would be a custom estimate, and prices are behind a login.

## Decisions waiting on Austin (review page, top)
1. Send all three options, leading with Option 1 at 500 (my pick).
2. Show $375 for Option 1 at 500 (the number he heard, art rebuild absorbed), or $380 plus an art line.
3. Keep the thin outer copper strips on the front as printed copper (my pick), or add them to the foil plate.

## Files built
- **Art:** front/back NB 4K rebuild, 3.625×2.125 in at 1,446 ppi. Real type on the tagline, phone, location, license, services and bottom strip. Honeycomb redrawn as a hex lattice (1.58 mm pitch, 0.30 mm walls).
- **QR:** vCard from his tested QR data, segno ECC Q, 0.70 in, logo centre. Decodes down to 15% scale.
- **Plates (vector SVG + PDF, 100% K = finish):** cold foil, flat spot UV (foil ∪ honeycomb) and raised UV (clipped 3/16 in from the file edge). They match the raster masks at 99.8%.
  - Beams are fitted straight polygons. Front: band fit at ±45°. Back: row-tracked edge fit at about 60–70°.
  - Letters and icons are traced; the divider is a fitted line.
- **Print PDFs:** CMYK (ghostscript default_cmyk.icc), lossless Flate, no /Decode, max ink 297%.
- **Renders:** exact local composites per option (sendable after Austin's OK). The NB mood shots retyped text (ADDITIORS, REWDGELS, 588, DAVE, Liz, wrong license) and must never be sent.

## Known nits
- A few small bites on the R/D/S foil edges where the shading is deepest (about 10 min by hand).
- A faint old copper line on the back's lower-left beam.

## Next step
Austin reviews the page and picks. Then:
- set the quote options (quote.set_options) with the exact renders;
- re-attach the files to the quote;
- Austin sends, or approves a send, in his voice, around 8–9 pm ET.
