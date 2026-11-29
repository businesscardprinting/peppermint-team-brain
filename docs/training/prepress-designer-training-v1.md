# Prepress and Proof Designer Training Manual

**Version 1 · For Aurora and Everton · Internal**

Read this once, then keep it as a reference. Every number comes from House Spec v1, locked by Austin Terrill on 30 Sep 2026, with the v2 line weights of 8 Oct 2026 (section 2). If another document shows a different number, use this one and tell Austin.

---

## 1. Your job

Every file that reaches production must be right the first time. You are the last person who sees a file before metal dies are made. A wrong file means a new die and a new run.

The public guides are what customers read. This manual is how we check. Find each mistake, fix what you can, and tell the customer what changed and what you need. Work in four gates, in order: content, technical, craft, package. If you do not know, ask Austin.

---

## 2. The one rule to memorize: 0.15 mm target, 0.1 mm floor

**What changed 8 Oct 2026.** Tom caught that our redraws were thickening and simplifying customers' marks (the Chad Montgomery wave was the clearest case). Austin asked our foil and letterpress partner, who answered: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results." Austin retired the old 0.6 mm (1.7 pt) house number the same day: it was wrong and far too thick. Thank you, Tom.

**Foil and letterpress lines: design to 0.15 mm (0.43 pt / 0.006 in). The floor is 0.1 mm (0.28 pt / 0.004 in).**

| Element | Design target | Floor |
|---|---|---|
| Hot foil lines, rules, outlines, strokes | 0.15 mm (0.43 pt) | 0.1 mm (0.28 pt) |
| Letterpress positive lines | 0.15 mm (0.43 pt) | 0.1 mm (0.28 pt) |
| Gaps, counters, knockouts inside foil | 0.25 mm (0.71 pt) | 0.15 mm (0.43 pt), draft until the partner confirms |
| Raised foil, raised spot UV | 0.3 mm (0.85 pt) | 0.17 mm (0.5 pt), from a shipped job |

- Between the floor and the target: fine. Build it as drawn.
- Below the floor: mark it **PAY-ATTENTION** on the Production Key and check for a precedent. It is never a block, and never a customer warning on the number alone.
- Hairlines at 0.1 mm or more hold in foil. Do not move them to ink and do not simplify fine detail by default.
- Before redrawing or simplifying any customer mark, follow `claude/policies/art-fidelity-and-distillation.md` (2026-10-08): preserve the signature element, change only what the press can't hold, show any visible change side by side.
- Line minimums are guidelines. A shipped precedent wins, and we trust the vendor's plate and die makers.

Foil is pressed onto paper with heat and a metal die. Below the floor a line can break up and a gap can close. Type has its own rows in the tables.

Units: 1 pt = 0.353 mm. 1 mm = 2.83 pt.

**How to measure in Illustrator**

1. Set units to millimeters (Preferences > Units). Measure at final printed size. A logo scaled to 30% prints strokes at 30%.
2. Live stroke: read the weight in the Stroke panel.
3. Outlined shape: switch to Outline view (Cmd/Ctrl + Y). Use the Measure tool. The distance shows in the Info panel. Measure at the narrowest point.
4. Check at 800%, snapping to anchor points, then at 100% to see how it reads.
5. Measure gaps too: counters, spaces between lines, space around a foil flood.

**Offset test,** on a copy you delete before export. Offset the foil layer by -0.05 mm (Object > Path > Offset Path). Anything that vanishes is under the 0.1 mm floor. Offset a fresh copy by +0.075 mm. Any gap that closes is under the 0.15 mm gap floor. Flag those parts; don't redraw them unless the art-fidelity policy says to.

Read: [Minimum line weight and type size](https://www.printpeppermint.com/guides/file-setup/minimum-line-weight-and-type-size)

---

## 3. The four gates

Rules for every gate:

1. Every item ends as **PASS**, **FLAG** or **N/A** (with a reason). Never write "looks fine."
2. A FLAG is fixed, or Austin overrides it in writing.
3. Never invent a spec. If a number is not here, ask.
4. Say what you could not check. "I only had a JPEG, so I could not check bleed" is a good report.
5. Revisions get all four gates again.

### Gate 1: Content

Read every word. Compare it to the customer's supplied text. Copy that reads well can still be wrong.

Check against the source, character by character: names, phone numbers (say each digit aloud), emails, URLs including the ending, addresses, social handles. Scan every QR code and read where it goes. Then check:

- **Spelling,** including small text such as job titles and "Suite."
- **Consistency.** Does the day match the date, the area code the city, the email domain the website?
- **Completeness.** A missing line is as bad as a wrong one. **Placeholders:** "lorem," "Your Name Here," "[phone removed]."
- **Another customer's details.** This has happened: a reused template put a different customer's phone number on a new card. It is a legal risk, not only a typo. Every name, number and logo must belong to this order.

Note the string, the source, and PASS or the correction.

### Gate 2: Technical

Check against the tables in section 4.

- [ ] CMYK or named Pantone swatches, no RGB. One name per spot color. U for uncoated and cotton, C for coated.
- [ ] Bleed and safety correct. Artboard is trim size.
- [ ] Line, gap and type minimums met. Reversed type meets the higher number.
- [ ] Small type K100. Rich black only in areas 5 mm or wider. TAC 300% or less.
- [ ] Fonts outlined or embedded. Rasters 300 ppi; bitmap line art 1200 ppi.
- [ ] Finish art is vector, 100% of one named swatch, own layer, overprint.
- [ ] Every operation on the order is in the file, and the reverse. Every finish works on the chosen stock.

Read: [Print-ready files](https://www.printpeppermint.com/guides/file-setup/print-ready-files)

### Gate 3: Craft

Gates 1 and 2 are facts. Gate 3 is judgement. Ask one question and answer it in one sentence: **"What is the idea here?"**

Good answers are specific: "The slots in the wordmark become the real cut." If you cannot name the idea, the piece is an arrangement, not a design. That is a 3 at best.

Score 1 to 5. **4 is the minimum to ship.** A 3 must name the one change that would make it a 4. "Nice, clean" is not a result. "Score 3. The foil border competes with the name. Remove the inner rule and it is a 4" is. Look at hierarchy, empty space, alignment, ornament, and whether the finish shows the idea. **When you are unsure, ask Austin.**

### Gate 4: Package

Only a file with no open FLAG is packaged.

- **File name:** client, piece, trim size, sides, version. Example: `hollis-studio_business-card_85x55_front-back_v3.pdf`. Never "final." Raise the version with every change.
- **Format:** one PDF, PDF/X-4 preferred (keeps layers and spot channels). Bleed on, no crop marks. Front on page 1, back on page 2. One PDF per suite piece.
- **Layers:** one per operation, named after its swatch: `ART`, `FOIL-GOLD`, `DEBOSS`, `SPOT-UV`, `CUT`, `CREASE`.
- **Spec line:** one line for the build, for example *Front: letterpress PMS 7545 U + FOIL-GOLD; Back: blind DEBOSS; 32 pt duplex; edge painted PMS 7545 U.* Every swatch in the file appears in the line, and every finish in the line has a layer.
- **QC note:** one line per gate (PASS, FLAG, N/A), each FLAG and who decided, the Gate 3 score and idea, your name, the date.

---

## 4. House spec tables

### 4.1 Every file

| Item | Spec |
|---|---|
| Bleed | 3 mm (0.125 in) paper and board; 1 mm metal cards |
| Safety | 3 mm (0.125 in) inside trim; 2 mm from the edge for metal cutouts |
| Cutting tolerance | ±0.8 mm (±0.03 in) across a stack |
| Format | PDF/X-4 preferred; PDF/X-1a accepted; native AI accepted |
| Fonts | Outlined or fully embedded |
| Raster | 300 ppi at final size; bitmap line art 1200 ppi (vector preferred) |
| Finish art | Vector, 100% of one named swatch, own layer, overprint |
| Color | CMYK for process; named Pantone swatches for spot |
| Pantone book | U for uncoated and cotton; C for coated |

### 4.2 Reserved swatch names

| Swatch | Use |
|---|---|
| `FOIL-<COLOR>` | Hot foil, one per foil (e.g. `FOIL-GOLD`) |
| `EMBOSS` / `DEBOSS` | Impression. Multi-level: `EMBOSS-L1`, `EMBOSS-L2` |
| `SPOT-UV` / `RAISED-UV` | Flat or raised clear coating |
| `WHITE` | Opaque white ink |
| `CUT` | Die or laser cut, 0.25 pt stroke, 100% magenta |
| `CREASE` | Fold or score, 100% cyan |
| `PERF` | Perforation, C100 M60 |
| `KISS` | Kiss cut, C60 M100 |
| `ENGRAVE` | Laser engrave, fills only, M60 Y100 |

### 4.3 Minimums by process

| Process | Line | Gap or reversed line | Type | Reversed type | Registration |
|---|---|---|---|---|---|
| Hot foil | **target 0.15 mm (0.43 pt), floor 0.1 mm (0.28 pt)** | **target 0.25 mm, floor 0.15 mm (draft)** | 7 pt (8 pt better; 12 pt for Didone or hairline faces) | 10 pt, medium or bold | ±0.5 mm to print; ±0.25 mm foil to foil |
| Raised foil, raised UV | **target 0.3 mm, floor 0.17 mm (0.5 pt)** | **target 0.3 mm, floor 0.17 mm** | 8 pt | 10 pt | ±0.5 mm |
| Letterpress | target 0.15 mm (0.43 pt), floor 0.1 mm (0.28 pt) | 0.3 mm | 7 pt | 10 pt, medium or bold | ±0.3 mm color to color |
| Emboss, deboss, blind letterpress | 0.5 mm (1.5 pt) | 1 mm | 10 pt, medium or bold | n/a | ±0.5 mm to print |
| Flat spot UV | 0.3 mm | 0.5 mm | 8 pt | n/a | ±0.5 mm |
| CMYK | 0.1 mm (0.25 pt) | 0.2 mm (0.5 pt) | 6 pt | 8 pt (9 pt uncoated) | n/a |

### 4.4 Other locked numbers

| Process | Rule |
|---|---|
| Foil | Trap 0.3 mm on shared edges only; separate foils 1 mm apart. Bare stock only: knock ink out, design a 1 mm gap. 3 mm inside trim or bleed 3 mm, never between. 3 mm short of a painted edge |
| Foil, emboss, UV | QR codes and barcodes: never, always ink. Raised foil: gold, silver or holographic, one color per design |
| Letterpress | Solids under 13 cm² (2 in²) on cotton. Touching colors: trap 0.3 mm, otherwise 1 mm apart. Halftones: avoid, or 85–100 lpi with no tints under 15%. Depth 0.2–0.6 mm; no show-through needs 32 pt (0.8 mm) duplex or heavier |
| Emboss, deboss | Depth 0.3–1.0 mm. Uncoated or cotton, 16 pt (0.4 mm) or heavier |
| Spot UV | Coated or laminated stock only |
| CMYK | TAC 300%. Lightest tint 8%. Rich black C60 M40 Y40 K100, areas 5 mm or wider only |
| Die cut | `CUT` 0.25 pt, overprint, own layer, one closed path. Inside radius 1.3 mm (0.05 in). Cut to cut, or cut to trim: 3 mm. Bleed and safety follow the cut, 3 mm. Closed shapes need bridges |
| Laser cut | Bridge 1.0 mm, slot 0.8 mm, gap 1.0 mm, frame 3 mm (minimums). Reveal: lines 0.5 mm, gaps 0.4 mm. Multi-ply ±0.5 mm |
| Edge paint | No caliper minimum: the stack is squeezed in a vise and painted as one surface, so single-ply and text weight can be painted. Caliper sets visibility: 16 pt hairline, 32 pt (0.8 mm) clear line, 48 pt (1.2 mm) band. Square corners, straight cuts. Pantone U reference; paint on cotton reads slightly deeper than the chip |
| Metal, plastic, wood | ID-1, 85.6 × 53.98 mm. Corner radius 3 mm. Bleed 1 mm. Cutout safety 2 mm. Plastic takes no letterpress, emboss or deboss |

---

## 5. Process preflight checklists

Use every list that matches the order. Full numbers are in section 4.

### Foil

Read: [Foil artwork preparation](https://www.printpeppermint.com/guides/foil/foil-artwork-preparation)

- [ ] Lines 0.15 mm target, 0.1 mm floor; gaps 0.25 mm target, 0.15 mm floor. Anything below a floor is flagged PAY-ATTENTION, not redrawn. Type is 7 pt or more (reversed 10 pt, Didone 12 pt).
- [ ] Vector, 100% of one `FOIL-<COLOR>` swatch per foil, own layer, overprint.
- [ ] Bare stock only. Ink knocked out under the foil, with a 1 mm gap.
- [ ] Touching foils trapped 0.3 mm; separate foils 1 mm apart.
- [ ] 3 mm inside trim, or bleeds 3 mm. 3 mm short of a painted edge.
- [ ] No QR code or barcode in foil. Dark foil on dark stock is sheen only.
- [ ] Raised foil and flat foil never share a pass. Foil and emboss in register use one combination die.
- [ ] Edge foil on cotton is a case-by-case production check. Ask Austin.

### Letterpress

Read: [Letterpress file setup](https://www.printpeppermint.com/guides/file-setup/letterpress-file-setup)

- [ ] One plate per color, solid Pantone U. Lines 0.15 mm target, 0.1 mm floor; reversed 0.3 mm. Type 7 pt; reversed 10 pt.
- [ ] Solids on cotton under 13 cm². Large field: use a colored ply.
- [ ] Trap 0.3 mm where colors touch; otherwise 1 mm apart.
- [ ] No light ink on dark stock. No white ink on cotton. Offer foil.
- [ ] Never under foil. Knock it out.

### Emboss and deboss

Read: [Emboss and deboss file setup](https://www.printpeppermint.com/guides/file-setup/emboss-deboss-file-setup)

- [ ] Strokes 0.5 mm or more, gaps 1 mm or more, type 10 pt or more, medium or bold.
- [ ] Stock uncoated or cotton, 16 pt or heavier. Never soft-touch or silk.
- [ ] Blind deboss on black uncoated is nearly invisible. Add foil or use a lighter ply.
- [ ] Deboss on the front and letterpress on the back of one sheet telegraph through. Use duplex (32 pt if it must not show).

### Spot UV and raised finishes

Read: [Combining print finishes](https://www.printpeppermint.com/guides/file-setup/combining-print-finishes)

- [ ] Coated or laminated stock only. Never uncoated or cotton.
- [ ] Flat: lines 0.3 mm, gaps 0.5 mm, type 8 pt. Raised: lines and gaps 0.3 mm target, 0.17 mm floor (flag below).
- [ ] Raised UV on soft-touch is fine. It bonds.

### CMYK

Read: [CMYK, rich black and ink limits](https://www.printpeppermint.com/guides/file-setup/cmyk-rich-black-and-ink-limits) and [Spot color and Pantone](https://www.printpeppermint.com/guides/file-setup/spot-color-and-pantone)

- [ ] No RGB or Lab, including placed images. TAC 300% or less. Tints 8% or more.
- [ ] Small type K100. Rich black only in areas 5 mm or wider.
- [ ] Lines 0.1 mm (reversed 0.2 mm). Type 6 pt (reversed 8 pt, 9 pt uncoated).
- [ ] Not on dark dyed-through stock. Use foil or white ink.

### Die cut

Read: [Die-cut file setup](https://www.printpeppermint.com/guides/file-setup/die-cut-file-setup)

- [ ] One closed path, `CUT`, 0.25 pt, overprint, own layer.
- [ ] Inside radius 1.3 mm or more. Cuts 3 mm from each other and from trim.
- [ ] Bleed and safety follow the cut, 3 mm. Closed letters have bridges.
- [ ] Creases on `CREASE`, perfs `PERF`, kiss cuts `KISS`. The die moves ±0.8 mm, so do not trace it. No edge painting.
- [ ] 5 × 7 in is over the standard die-cut maximum. It needs a custom oversized quote. Ask Austin.

### Laser cut

Read: [Laser cut file setup](https://www.printpeppermint.com/guides/die-cut/laser-cut-file-setup-guide)

- [ ] `CUT`, 0.25 pt, outer contours only. Bridge 1.0 mm, slot 0.8 mm, gap 1.0 mm, frame 3 mm (all minimums).
- [ ] Reveal: lines 0.5 mm, gaps 0.4 mm. Behind a window, spread color 0.5 mm; keep print 2 mm from cuts.
- [ ] The file says "window" or "stencil" in writing.

### Edge painting

Read: [Designing for painted edges](https://www.printpeppermint.com/guides/file-setup/edge-painting-design)

- [ ] Any caliper can be painted; there is no minimum. Check the caliper gives the line the customer expects: 16 pt a hairline, 32 pt a clear line, 48 pt a band. Never tell a customer 32 pt is required. Square corners, straight cuts only.
- [ ] Foil and critical art 3 mm from trim. Pantone U reference in the spec line.
- [ ] Dark stock: the edge is foiled, not painted. Edge foil on cotton: ask Austin.

### Metal, plastic and wood

Read: [Print-ready files](https://www.printpeppermint.com/guides/file-setup/print-ready-files)

- [ ] ID-1, 85.6 × 53.98 mm. Corner radius 3 mm. Bleed 1 mm. Cutouts 2 mm from the edge.
- [ ] Plastic: no letterpress, emboss or deboss. Wood: no numbers here. Ask Austin.

**Order of work:** print, foil, emboss or deboss, spot UV, die cut, edge paint.

---

## 6. The 15 files you will see most

### 1. RGB logo

Convert to CMYK for process. For spot ink, rebuild the color as a named Pantone swatch (U for uncoated and cotton). For foil, use one `FOIL-<COLOR>` swatch. Check placed images too. Tell the customer screen colors print duller.

### 2. Low-resolution JPEG or PNG logo

Check effective ppi at final size (300 ppi raster, 1200 ppi bitmap line art). Do not just enlarge. Rebuild it as vector: trace, clean by hand, compare with the original at 100%. If you cannot rebuild it honestly, ask the customer for a vector file. Finish art must be vector.

### 3. AI render supplied as final art

A ChatGPT or other AI image is a picture, not a print file. Text may be wrong or mirrored, gradients flatten in foil, and QR codes do not work. Rebuild it as vector with real fonts, on the correct layers. Run Gate 1 on every word and regenerate the QR from the URL. Never ship the render.

### 4. Rich black on small text

Four plates can drift and small type turns fuzzy. Change small type and fine lines to K100. Keep C60 M40 Y40 K100 for areas 5 mm or wider. Check TAC stays at 300% or less.

### 5. Strokes not outlined

Live strokes can change weight when scaled or exported. On finish layers use Object > Path > Outline Stroke, then measure again. Leave `CUT` and `CREASE` as strokes.

### 6. Fonts missing

Ask the customer for the font, or find the exact one. Do not swap silently. If you must substitute, pick the closest match, recheck line breaks, and say so in the proof note. Outline text when final. If you cannot get it, ask Austin.

### 7. Foil built from CMYK, a gradient or rich black

A foil die is one flat shape. Rebuild as vector, 100% of one `FOIL-<COLOR>` swatch, own layer, overprint. A gradient becomes one solid tone. Tell the customer. If the gradient was the whole idea, ask Austin.

### 8. Foil lines under the floor (0.1 mm)

Measure as in section 2. Lines between 0.1 and 0.15 mm are fine: leave them. Under 0.1 mm, or gaps under 0.15 mm: flag PAY-ATTENTION on the Production Key and check for a precedent first. If something really must change, follow the art-fidelity policy: change only that line or gap, keep the mark's character, and show the before and after side by side on the proof. Type: change the weight or size to meet the type rows.

### 9. QR code in foil

Scanners need flat, high-contrast modules. Move it to ink, keep foil at least 1 mm away, and scan it with your phone. Tell the customer in the proof note.

### 10. Missing bleed

Extend backgrounds and images 3 mm past trim on every edge side (1 mm for metal cards). Foil at the edge bleeds 3 mm. If a border would be cut off, do not stretch it. Ask the customer.

### 11. Artboard is the bleed size

A 3.5 × 2 in card built at 3.75 × 2.25 in makes every measurement start from the wrong edge. Reset the artboard to trim, center the art, then set 3 mm bleed in Document Setup.

### 12. Die line drawn as a fill, or in the art layer

Redraw it as one closed path, 0.25 pt stroke, on `CUT` (100% magenta), overprint, own layer. Remove fills. Check the 1.3 mm inside radius, 3 mm spacing, and bridges.

### 13. Two spot names for one color

`PANTONE 2955 U` and `PMS 2955` are two plates to the press. Keep one name and replace the other in the Swatches panel. Check Separations Preview: plates must match the inks ordered. Confirm U or C against the stock.

### 14. White ink on uncoated cotton

White ink on uncoated cotton is not offered. Offer white pigment foil or a blind deboss. This changes the method, so tell Austin before you write to the customer.

### 15. Spot UV on cotton

Spot UV soaks into cotton and does not cure. Steer to foil or blind deboss for the same shape. Flag it to Austin first, then send the proof note.

---

## 7. How to write a proof note

Rules:

- Use "we." No exclamation marks or marketing words.
- One problem per paragraph: the problem, then the fix.
- Use the real number: "0.08 mm," not "too thin."
- Say what we did, or what we need. End with the next step.
- Short sentences, plain words. Do not blame. Say what the press needs.
- No suppliers, prices or margins.
- If a change alters the design, the method or the price, get Austin's approval first.

**Thin foil lines**

> The fine border on the front is 0.3 mm, which foil holds well, so we kept it exactly as you drew it. Foil holds lines down to 0.1 mm; we design to 0.15 mm or thicker for the crispest strike.

**A gap that may fill in**

> Inside the monogram, the space between the two outer rings is 0.12 mm. Gaps inside foil that narrow can fill in when the foil is pressed. We opened just that gap to 0.25 mm and left everything else as drawn. The before and after are side by side on the proof. Please approve, or tell us if you prefer the original.

**QR code in foil**

> The QR code was set in foil. Scanners cannot read foil, so we moved it to black ink at the same size and position. Please scan it from the proof and confirm it goes to the right page.

**Spot UV on cotton (send after Austin agrees)**

> Spot UV will not work on this cotton paper. The coating soaks into the fibers and does not cure. We suggest foil or a blind deboss on the same shape. Tell us which you prefer and we will update the proof.

**Text we could not confirm**

> The phone number on the file is [phone removed]. Your email gives [phone removed]. We did not change it. Please tell us which one is right.

---

## 8. When to stop and ask Austin

Stop before you go on if:

- The fix changes the price or the production method.
- A finish cannot work on the chosen stock.
- The design fails Gate 3.
- You have any doubt about text the customer approved.
- The file has a legal mark or another brand's logo.
- A customer will not accept a fix that meets a minimum, or you need a number that is not in this manual.
- A logo is too poor to rebuild.
- The customer asks for spot UV or white ink on cotton.
- A 5 × 7 in die cut is ordered. It needs a custom oversized quote.
- Edge foil on cotton is requested.
- You want to override a FLAG. Only Austin does this, in writing.

---

## 9. Glossary

**Bleed.** Art that runs past trim, so a cutting shift leaves no white edge.

**Trim.** The finished size after cutting. The artboard equals trim.

**Safety.** The margin inside trim where copy must stay.

**Knockout.** A hole in the layer beneath. Nothing prints there.

**Overprint.** An object prints over what is below instead of cutting a hole.

**Trap.** A small overlap where two colors or foils meet, so a shift shows no gap.

**Registration.** How exactly one pass lines up with another.

**Caliper and type point.** Caliper is paper thickness. One caliper point is 0.001 in, so a 32 pt card is 0.8 mm thick. A type point is 1/72 in and sizes letters. They are different.

**C and U.** Pantone Coated and Uncoated books. The same ink looks different on each.

**Duplex and triplex.** Two or three plies bonded into one thick card. Each ply can carry its own finish.

**Combination die.** One die that does foil and emboss in one strike, so they align exactly.

**Kiss cut and through cut.** A kiss cut cuts the top layer only, as on a sticker. A through cut goes all the way.

**Crease.** A scored line where the card folds.

**Bridge.** A small connector that keeps an inner piece in place, so the center of an "O" does not fall out.

**TAC.** Total area coverage: all ink percentages added at one spot.

**Rich black.** Black built from four inks: C60 M40 Y40 K100. Never for type or fine lines. Use K100 there.

---

## 10. Before you upload the proof

- [ ] Every name, number, email, URL and address matches the customer's text. QR scans.
- [ ] No placeholders, no other customer's details, no other brand's mark.
- [ ] Artboard is trim size. Bleed and safety are correct.
- [ ] Color is CMYK or a named Pantone swatch, one name per spot color. Fonts outlined or embedded.
- [ ] Every finish is vector, 100% of one reserved swatch, own layer.
- [ ] Foil lines 0.1 mm or more and gaps 0.15 mm or more, or flagged PAY-ATTENTION. Other processes meet their minimums.
- [ ] Every finish works on the stock. File and order list the same operations.
- [ ] You can state the idea in one sentence. Score is 4 or more.
- [ ] File name and version are right. Spec line matches the layers.
- [ ] The proof note is short: what we changed, what we need.
- [ ] No open FLAG, unless Austin approved it.
