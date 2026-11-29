# Print Peppermint House Spec v1

**Locked 30 Sep 2026 by Austin Terrill.** This is the single source for every minimum we publish or check against: the website guides, the FAQ, the file-requirements page, the Studio and quote prompts, the QC skill, the art-director scripts and designer training. If a number here changes, it changes here first and flows everywhere else. Nothing downstream may state a different figure.

> ## v2 (2026-10-08) supersedes every foil, letterpress and raised line/gap number below
> **Austin, 8 Oct 2026**, on our foil/letterpress production partner's answer: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results." The old 0.6 mm (1.7 pt) house number was wrong and far too thick; it made the redraw engine bloat and simplify customer art.
>
> | Element | Design target | Floor | Source |
> |---|---|---|---|
> | Hot foil (flat) positive lines, rules, outlines, strokes | **0.15 mm (0.43 pt / 0.006 in)** | **0.1 mm (0.28 pt / 0.004 in)** | Production partner, 8 Oct 2026 |
> | Letterpress positive lines | 0.15 mm (0.43 pt / 0.006 in) | 0.1 mm (0.28 pt / 0.004 in) | Production partner, 8 Oct 2026 |
> | Gaps, counters, knocked-out/reversed lines inside foil or letterpress | 0.25 mm (0.71 pt / 0.010 in) | 0.15 mm (0.43 pt / 0.006 in) | DRAFT, pending partner confirmation (asked 8 Oct) |
> | Raised foil / raised spot UV (Quick Ship US trade line) | 0.3 mm (0.85 pt / 0.012 in) | 0.17 mm (0.5 pt / 0.007 in) | Shipped precedent PP-2026-0048 (raised UV ≈0.17 mm, reordered); pending trade-printer spec |
> | Flat spot UV, emboss/deboss, type sizes (foil type 7 pt, reversed 10 pt), QR never in foil | UNCHANGED | | |
>
> - **Below the floor = PAY-ATTENTION flag + precedent check.** Never a block, never a customer warning on the number alone. Between floor and target = fine; no change needed.
> - Line minimums are guidelines; a shipped precedent wins; trust the vendor's plate and die makers (principle of 2026-10-06 kept).
> - Hairlines at or above 0.1 mm hold in foil. "Hairlines stay in ink" and "simplify fine detail for foil" are no longer defaults.
> - Before redrawing or simplifying any customer mark, follow `claude/policies/art-fidelity-and-distillation.md` (2026-10-08): preserve the signature element, change only what the press can't hold, show any visible change side by side.
> - Customer-safe wording (no vendors, countries or costs): "Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep gaps inside foil at about 0.25 mm (0.7 pt) so they don't fill in."

**The headline rule (v2): design foil and letterpress lines to 0.15 mm; 0.1 mm is the floor.** Lines, rules, outlines and ornament in foil or letterpress target 0.15 mm (0.43 pt) and may go down to 0.1 mm (0.28 pt). Gaps and counters inside foil target 0.25 mm (draft floor 0.15 mm). Raised foil and raised spot UV target 0.3 mm, floor 0.17 mm. Anything under a floor is flagged PAY-ATTENTION for a precedent check, not blocked. Type is governed by the type rows below (size floor plus a sturdy, low-contrast face). *(v1, 30 Sep, said 0.6 mm everywhere; retired 8 Oct.)*

Units: millimeters first. 1 pt (type or stroke) = 0.353 mm. 1 mm = 2.83 pt.

---

## 1. Every file

| Item | House spec |
|---|---|
| Bleed, paper and board | 3 mm (0.125 in) every side that touches the edge |
| Bleed, metal cards | 1 mm |
| Safety margin | 3 mm (0.125 in) inside trim, for all copy and anything that must not be clipped |
| Safety margin, metal cutouts | 2 mm from the outer edge |
| Cutting tolerance | ±0.8 mm (±0.03 in) across a stack |
| File format | PDF/X-4 preferred (keeps layers and spot channels); PDF/X-1a accepted; native AI accepted |
| Fonts | Outlined or fully embedded |
| Raster images | 300 ppi at final size |
| Bitmap / line-art rasters | 1200 ppi (vector strongly preferred) |
| Finish artwork | Vector only, 100% of one named spot swatch, on its own layer, set to overprint; one layer per operation |
| Color mode | CMYK for process; named Pantone spot swatches for spot ink; no RGB, no Lab |
| Pantone book | Uncoated (U) references for uncoated and cotton stock; Coated (C) for coated stock |

### Reserved swatch names (one per operation)

| Swatch name | Operation | Preview color |
|---|---|---|
| `FOIL-<COLOR>` (e.g. `FOIL-GOLD`) | Hot foil, one swatch per foil | any, clearly distinct |
| `EMBOSS` / `DEBOSS` | Blind or registered impression | any |
| `SPOT-UV` / `RAISED-UV` | Flat or raised clear coating | any |
| `WHITE` | Opaque white ink | any |
| `CUT` | Die or laser cut line, 0.25 pt stroke | 100% magenta |
| `CREASE` | Score / fold line | 100% cyan |
| `PERF` | Perforation (drawn solid; spacing noted) | C100 M60 |
| `KISS` | Kiss cut (stickers) | C60 M100 |
| `ENGRAVE` | Laser engrave (fills only) | M60 Y100 |

## 2. Hot foil stamping

| Item | House spec |
|---|---|
| **Line, rule, outline, fine detail** | **Target 0.15 mm (0.43 pt); floor 0.1 mm (0.28 pt)** (v2, 8 Oct) |
| **Gap, counter, knockout inside foil** | **Target 0.25 mm (0.71 pt); floor 0.15 mm (0.43 pt)** (draft, pending partner confirmation) |
| Type, positive foil | 7 pt minimum, 8 pt recommended; low-contrast faces |
| Type reversed out of solid foil | 10 pt minimum, medium or bold weight |
| High-contrast serifs (Didone, fine hairlines) | 12 pt minimum in foil |
| Foil-to-print registration | ±0.5 mm |
| Foil-to-foil registration | ±0.25 mm |
| Two foils that touch | Trap: second foil overlaps the first by 0.3 mm on shared edges only |
| Two foils that don't touch | 1 mm apart minimum |
| Foil next to printed ink | Foil lands on bare stock only. Knock the ink out under the foil, and design a deliberate gap of 1 mm rather than a butt join |
| Foil to trim | 3 mm inside trim, or bleed 3 mm past it. Never stop between 0 and 3 mm |
| Foil near a painted edge | Stop 3 mm short of trim; never bleed foil into a painted edge |
| QR codes, barcodes | Never foil. Always ink |
| Dark foil on dark stock | Reads as sheen, not contrast; don't rely on it for legibility |

## 3. Letterpress

| Item | House spec |
|---|---|
| Line, positive | Target 0.15 mm (0.43 pt); floor 0.1 mm (0.28 pt) (v2, 8 Oct) |
| Line or gap, reversed (paper showing through ink) | 0.3 mm minimum (unchanged) |
| Type, positive | 7 pt minimum |
| Type, reversed | 10 pt minimum, medium or bold weight |
| Solid ink areas | Keep under 13 cm² (2 in²) on cotton; larger floods mottle. Use a colored ply instead |
| Colors | One plate per color. Where two colors touch, trap 0.3 mm; otherwise keep 1 mm apart |
| Color-to-color registration | ±0.3 mm |
| Halftones and gradients | Avoid. If unavoidable: 85–100 lpi, no tints under 15% |
| Light ink on dark stock | Not offered (letterpress ink is translucent). Use foil |
| White ink on uncoated cotton | Not offered. Use foil or blind deboss |
| Blind letterpress (no ink) | Follows the emboss/deboss minimums (0.5 mm strokes, 1 mm gaps, 10 pt type); supply on the `DEBOSS` swatch |
| Impression depth | 0.2–0.6 mm |
| Deep impression without show-through | 32 pt (0.8 mm) duplex or heavier |

## 4. Emboss and deboss

| Item | House spec |
|---|---|
| Stroke | 0.5 mm (1.5 pt) minimum |
| Gap between raised or recessed elements | 1 mm minimum |
| Type | 10 pt minimum, medium or bold, no hairlines |
| Depth | 0.3–1.0 mm |
| Registration to print | ±0.5 mm (use a combination die when foil and emboss must align exactly) |
| Stock | Uncoated or cotton, 16 pt (0.4 mm) or heavier; 32 pt for deboss that must not show through |
| Not on | Soft-touch or silk laminate (won't seat cleanly) |
| Blind deboss on black uncoated | Nearly invisible; not recommended for contrast |
| Foil + emboss in register | One combination die. Foil art and emboss art are the same shape |
| Multi-level or sculpted | One layer per level (`EMBOSS-L1`, `EMBOSS-L2` / `DEBOSS-L1`…) plus a grayscale depth reference for sculpted (white high, black low) |
| Both sides of one sheet | Use duplex construction so the impressions don't telegraph through |

## 5. Spot UV and raised finishes

| Item | House spec |
|---|---|
| Flat spot UV line | 0.3 mm minimum |
| Flat spot UV gap | 0.5 mm minimum |
| Flat spot UV type | 8 pt minimum |
| Raised spot UV / raised foil lines **and** gaps | **Target 0.3 mm (0.85 pt); floor 0.17 mm (0.5 pt)** (v2, 8 Oct; precedent PP-2026-0048, pending trade-printer spec) |
| Raised spot UV / raised foil type | 8 pt minimum; 10 pt reversed |
| Registration to print | ±0.5 mm; don't draw UV outlines that depend on a tighter fit |
| Ground | Coated or laminated stock only. Spot UV soaks into uncoated and cotton |
| Raised foil colors | Gold, silver or holographic; one color per design |

## 6. CMYK (digital and offset)

| Item | House spec |
|---|---|
| Line, positive | 0.1 mm (0.25 pt) minimum |
| Line, reversed | 0.2 mm (0.5 pt) minimum |
| Type, positive | 6 pt minimum |
| Type, reversed | 8 pt minimum; 9 pt on uncoated stock |
| Total ink (TAC) | 300% maximum |
| Rich black | C60 M40 Y40 K100, only for areas at least 5 mm across. Never for type or fine lines (use K100) |
| Lightest tint | 8% |
| Registration, plate to plate | ±0.15 mm offset · ±0.25 mm digital |
| Dark dyed-through stock | No CMYK (it disappears). Use foil or white ink |

## 7. Die cutting (steel rule)

| Item | House spec |
|---|---|
| Cut line | `CUT` swatch, 0.25 pt stroke, overprint, own layer, one continuous closed path |
| Inside corner radius | 1.3 mm (0.05 in) minimum |
| Distance between two cuts, or cut to trim | 3 mm minimum |
| Bleed past a shaped cut | 3 mm, following the cut path |
| Safety inside a shaped cut | 3 mm |
| Closed cutouts (letters with counters) | Need connecting bridges, or the center falls out |
| Edge painting with shaped cuts | Not compatible: painted edges need straight cuts and square corners |

## 8. Laser cutting

| Item | House spec |
|---|---|
| Cut line | `CUT` swatch, 0.25 pt stroke, outer contours only |
| Bridge (tie) width | 1.0 mm minimum |
| **Long strip between two windows** (a strip of the face ply held only at its two ends, about 10 mm long or more, cut before lamination) | **Target 2.0 mm wide.** Under 2 mm it can tear, twist or sit off-centre over the layer behind on a volume run. Never widen it silently: show the customer "as you drew it" next to the widened version, recommend the widened one, and don't print until they pick. (Austin, 8 Oct 2026, on PP-2026-0781 Curtiss: the original ~1.2 mm strip "was going to be too thin and probably get ripped".) |
| Slot width | 0.8 mm minimum |
| Gap between cuts | 1.0 mm minimum |
| Frame from cut to card edge | 3 mm minimum |
| Reveal (engrave through to a core color) | lines 0.5 mm, gaps 0.4 mm |
| Multi-ply tolerance | ±0.5 mm: spread foil or color behind a window 0.5 mm; keep critical print 2 mm from cuts |
| State the intent | Every cut file says "window" (islands drop out) or "stencil" (bridged) in writing |

## 9. Edge painting and thickness

| Item | House spec |
|---|---|
| Caliper minimum | None. The trimmed stack is squeezed tight in a vise and its edges painted together as one continuous surface, so single-ply and even text-weight paper can be edge painted |
| What caliper changes | How broad and visible the line is on each card: 16 pt (0.4 mm) a fine hairline of color, 32 pt (0.8 mm) a clear line in the hand, 48 pt (1.2 mm) a band you notice across a table |
| Corners and shape | Square corners, straight cuts only |
| Foil or critical art near the edge | 3 mm from trim; nothing bleeds into a painted edge except background ink |
| Color | Specify a Pantone (U) reference; paint on cotton reads slightly deeper than the chip |
| Edge foil and gilding | Separate processes with their own requirements; checked case by case. The no-minimum rule above is for paint only |

## 10. Metal, plastic, wood

| Item | House spec |
|---|---|
| Card size | ISO 7810 ID-1, 85.6 × 53.98 mm |
| Corner radius | 3 mm |
| Bleed | 1 mm |
| Cutout safety | 2 mm from the outer edge |
| Plastic | No impression (no letterpress, emboss or deboss) |

---

### What changed from earlier numbers (for the sweep)

- **8 Oct 2026 (laser):** new row "long strip between two windows", target 2.0 mm, customer picks between their original and the widened strip (Austin, on PP-2026-0781). The 1.0 mm bridge minimum is unchanged for short ties.
- **v2, 8 Oct 2026:** foil and letterpress lines target 0.15 mm, floor 0.1 mm; gaps in foil target 0.25 mm, floor 0.15 mm (draft); raised target 0.3 mm, floor 0.17 mm. Below a floor = PAY-ATTENTION flag, never a block.
- *(v1, 30 Sep, superseded)* Foil line minimum was stated as 0.25 pt, 0.5 pt, 1 pt, 1.5 pt reversed and ~0.6 mm in different places. v1 made it 0.6 mm for lines and gaps.
- Foil type: 7 pt positive, 10 pt reversed (was 7 pt / 8 pt bold on the live foil guide).
- Emboss/deboss type raised from 8 pt to 10 pt (blind impression reads by shadow; 8 pt fails on cotton).
- Letterpress type lowered from 8 pt to 7 pt positive (letterpress holds finer detail than foil); reversed 10 pt.
- Art-director preflight foil floors: v1 raised them to 0.6 mm; v2 (8 Oct) sets them to 0.10 mm line / 0.15 mm gap, reported as PAY-ATTENTION flags.
- Edge painting has no caliper minimum (was stated as a 32 pt minimum, 48 pt feature). Caliper now describes how visible the painted line is (16 pt hairline, 32 pt clear line, 48 pt band), not whether painting is possible. Product-specific 32 pt specs stay where a product is genuinely sold on 32 pt stock. Edge foil and gilding are not covered by this change.
