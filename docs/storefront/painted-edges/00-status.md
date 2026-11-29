# Painted edges storefront (/business-cards/painted-edges) · 00-status

Updated 2026-10-18 ~07:15 UTC by Cowork (Austin chat, new 16-colour edge photos).

## Live
- **EDGE-COLORS-16** live since the 17 Oct 20:45 publish (verified on the live page 18 Oct: "16 Standard colors"). 16 painted colours (Flat 9 + Pearlescent 7), Pearl names → vendor "Metallic X" privately.

## In flight
- **EDGE-GALLERY-16** sent 18 Oct ~07:12 UTC (`umsg_01m56xj2bbfxma5cwg6wxcwsm7`, BUILD only, queued behind TYPE-SYSTEM-3, needs Austin publish). Austin's request:
  - Austin's two real photos of all 16 colours (tower of stacks + upright row, black slate) replace the old "six colour stacks" image: gallery slots 3–4, the "16 Standard colors" card (row) and JSON-LD.
  - Photos padded to 4:3 on a dark feathered matte (nothing cropped), WebP 1600/800: `painted-edges-16-colour-tower-*.webp`, `painted-edges-16-colour-row-*.webp`. Build script: Austin chat workspace (rebuild = place photo on #0E0B0B canvas, feather the seam).
  - Removed the "thickness 16/32/48" image (duplex look: white plies + green core; Standard is 32pt solid paint only) from the gallery and the thickness card.
  - New **White (no paint)** option: own "No paint" group in the picker, same price ladder, cart line "White (no paint)", production name "White (Not Painted)" (staff/vendor only). Kept out of the "16 colors" count, JSON-LD colour list and Buy Now feed.
  - Gallery order: hero coral, macro navy, tower, row, 32pt uncoated (light background, Austin OK), in-hand orange, Oppenheim.
- **Colour image options A/B/C** from 17 Oct (AI shoots) are superseded by Austin's real photos.

## Shared for later
- The painted-edge postcard / announcement card coming through the 4over catalogue import uses the same 16 colours + White and these two photos (`EDGE_PAINT_COLORS` + `EDGE_NO_PAINT` in `src/data/color-swatches.ts`).

## UX call: Axiom-style options (soft-touch, colour match, 3-day rush)
Recommendation (unchanged, 17 Oct): don't add them to the Standard buy box. Two lanes: **Standard** (16 colours + White, 32pt uncoated, from $165, 3–4 business days) and **Custom** (any Pantone, cotton, 48pt, ~3 weeks). One "Need it fast and exact?" line under the buy box → short rush form that lands as a quote; a priced third card only once the vendor router has 2+ rush sources (ladder = pricing rule, Austin-only).

## Next
1. Read the EDGE-GALLERY-16 result (screens at 390/1440, test pass); Austin publishes.
2. Austin to say if White should be priced lower than painted (default: same price).
3. Rush-form line (needs Austin's OK on copy and lane).
