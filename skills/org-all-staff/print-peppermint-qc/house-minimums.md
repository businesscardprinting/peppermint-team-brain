# House Minimums

Numbers Gate 2 checks against. Three provenances, marked per row:

- **ENCODED** — lives in our pipeline, sourced from `PRODUCTION-RULES-EXPORT.md`
- **AUSTIN** — supplied directly by Austin from production experience
- **EXTERNAL** — industry standard, filled because nothing was encoded. Provisional; correct these first when a real figure surfaces.

When a check uses an EXTERNAL number, say so in the report — a flag against a provisional threshold is a different conversation from a flag against a house rule.

---

## Foil

| Item | Value | Source |
|---|---|---|
| Minimum feature — Chenhui metallic (M-series) | 0.25pt rules · 5.5pt type | ENCODED |
| Minimum feature — Chenhui matte (MT) | 0.3pt rules · 6pt type | ENCODED |
| Minimum feature — Chenhui pigment | 0.35pt rules · 6.5pt type | ENCODED |
| Minimum feature — holographic | 0.6pt rules | ENCODED |
| **Practical design floor (use when the series is unknown)** | **0.5pt rules · 6pt type** | EXTERNAL `[CONFIRM — Austin]` |
| Minimum line weight, general physics | ~0.6mm | ENCODED — conflicts, see below |
| Foil-to-print registration | ±0.5mm | ENCODED |
| Foil-to-foil registration | ±0.25mm | ENCODED |
| Minimum gap between adjacent foil passes | 1mm | ENCODED |
| Foil bleed | extend 3mm / 0.125" into bleed when it reaches the edge | ENCODED |

> **⚠ UNRESOLVED CONFLICT.** The codebase carries four different foil minimums: ~0.6mm (≈1.7pt), 0.5pt *and* 1pt in the same file, 1pt elsewhere, and 0.25–0.6pt per series. That is a 7× spread on the most-used minimum we have.
> **Working rule until Austin rules:** check against the **per-series figure** when the foil is known (most specific, vendor-sourced), and against **0.5pt** when it isn't. Flag anything below the practical floor even if it clears the series minimum — a 0.25pt rule is *possible*, not *safe*.

## Impression — letterpress, emboss, deboss

| Item | Value | Source |
|---|---|---|
| Letterpress minimum type | 8pt | ENCODED |
| Emboss minimum type | 8pt | ENCODED |
| Emboss/deboss minimum stroke | ~1.5pt | ENCODED |
| Letterpress hairline floor | ≥0.4pt | ENCODED |
| Letterpress solid coverage | avoid solids over 2 in² | ENCODED |
| Emboss clean-caliper threshold | past ~16pt; thinner distorts | ENCODED |
| Minimum caliper to emboss at all | 12pt / ~0.3mm | EXTERNAL |
| Deboss show-through absorption | 32pt (0.8mm)+ — reverse stays flat | ENCODED |
| Emboss/deboss depth | 0.3–1.0mm | ENCODED |
| Letterpress bite depth | 0.2–0.6mm | ENCODED |
| Render correction | judge 10–15% shallower than instinct | ENCODED |

## Type

| Item | Value | Source |
|---|---|---|
| Minimum body type, general | 7pt absolute · 8pt recommended | ENCODED |
| **Minimum type, POSITIVE (dark on light)** | **6pt** | EXTERNAL |
| **Minimum type, REVERSED (light on dark)** | **7.5pt — reversed needs ~1.5pt more than positive** | EXTERNAL `[CONFIRM — Austin]` |
| Reversed type on uncoated | add another point — ink spread closes counters | EXTERNAL |
| Minimum type on inclusion-bearing stock | ~6pt, hairlines ~0.5pt | ENCODED |

> Reversed type fills in: ink spreads into the counters, and the thinner the stroke the faster it closes. A face that reads at 6pt positive can be illegible at 6pt reversed. Check case-by-case against stroke weight, not just point size.

## Rules and lines (non-foil)

| Item | Value | Source |
|---|---|---|
| **Minimum rule weight, offset/digital POSITIVE** | **0.25pt** | EXTERNAL |
| **Minimum rule weight, offset/digital REVERSED** | **0.5pt** | EXTERNAL |
| General hairline risk threshold | below 0.5pt | ENCODED |
| Fine-detail floor, specialist/inclusion stock | 0.5pt | ENCODED |

## Bleed, safety, trim

| Item | Value | Source |
|---|---|---|
| Bleed, paper products | 3mm / 0.125" all sides | ENCODED |
| Bleed, metal cards | 1mm | ENCODED |
| Safety margin, general | 3mm / 0.125" inside trim | ENCODED |
| Safety margin, metal cutouts | 2mm from outer edge | ENCODED |
| **Press registration tolerance, offset (non-foil)** | **±0.15mm** | EXTERNAL |
| **Press registration tolerance, digital** | **±0.25mm** | EXTERNAL |

## Corners and dies

| Item | Value | Source |
|---|---|---|
| **Metal, wood, NFC cards** | **3mm radius — house standard** | AUSTIN |
| **4over plastic** | **1/8" (3.2mm) or 1/4" (6.4mm) — customer choice** | AUSTIN |
| **Custom (China)** | **any radius; we choose for the customer and don't surface the option** | AUSTIN |
| Rounded-corner paper cards, standard | 1/4" | ENCODED |
| Corner radius range offered | 1/8" to 1/2" | ENCODED |
| Functional cards (earring / hang tag / loyalty) | 3mm | ENCODED |
| Minimum die / interior cut radius | ~0.05" | ENCODED |
| Closed-shape cutouts | require connector bridges | ENCODED |

> **Note:** 3mm and 1/8" are within 0.2mm of each other. Treat the house default as *≈3mm/⅛″*, with ¼″ as the deliberately-more-rounded option. Don't flag a 3mm-vs-⅛″ discrepancy as an error.

## Colour and ink

| Item | Value | Source |
|---|---|---|
| Tint floor | 8% | ENCODED |
| Rich black | large areas only — never under small type or hairlines | ENCODED |
| Continuous-tone print honesty | 15–25% duller / lower contrast than screen | ENCODED |
| CMYK on dark dyed-through stock | forbidden — effectively invisible | ENCODED |
| Light ink on dark stock | forbidden — foil or opaque screen instead | ENCODED |
| White ink on uncoated cotton | forbidden — blind deboss or foil instead | ENCODED |
| Process colour naming | curated `PPC-###` builds only, never free-typed CMYK | ENCODED |

## Substrate

| Item | Value | Source |
|---|---|---|
| Caliper tiers | 16pt · 32pt (default) · 48pt · 64pt by request only | ENCODED |
| Plastic thickness | 20pt ≈ 0.5mm · 30pt ≈ 0.76mm (credit-card) · 40pt ≈ 1.0mm | ENCODED |
| Plastic — impression | none: no letterpress, emboss, deboss, blind | ENCODED |
| Vellum thickness | ~0.1mm | ENCODED |
| Minimum caliper for edge paint | 32pt+ (48pt for a statement edge) | ENCODED |
| Edge treatment geometry | straight cuts only — not compatible with rounded corners or curved dies | ENCODED |
| Box wall thickness | rigid 2–3mm · folding carton 0.4–0.6mm · corrugated 3–4mm | ENCODED |

## Surface finish

| Item | Value | Source |
|---|---|---|
| Spot UV ground | coated or matte-laminated only — soaks in on uncoated | ENCODED |
| **Spot UV coating thickness** | **~15–25 microns** | EXTERNAL |
| Raised digital foil (Scodix) | gold, silver, holographic only — ONE colour per design | ENCODED |
| Thermography | not sold — the house product is raised spot UV | ENCODED |
| Laminate | film, not texture — smooth and uniform, never velvet or fabric | ENCODED |

## Images

| Item | Value | Source |
|---|---|---|
| Effective resolution at final size | 300 DPI minimum | ENCODED (customer copy; no runtime constant) |
| Line art / bitmap | 1200 DPI | EXTERNAL |

---

## Still open

`[CONFIRM — Austin]` items, in the order they matter:

1. **Foil minimum line weight** — which of the four encodings is real. Everything else is a rounding error next to this one.
2. **Hairline threshold** — 0.5pt (engineering) or 0.2pt (foil marketing copy). The marketing number should follow the engineering one, not the reverse.
3. **Reversed vs positive type minimums** — currently one blended figure exists; the split above is the industry convention, not measured on our presses.
