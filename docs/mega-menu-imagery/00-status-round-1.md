# Mega menu imagery, round 1 (2026-10-03)

Status: **awaiting Austin's review. Nothing sent to Lovable.** Review board: https://claude.ai/artifact/KrDGj7CSnZ4VYPQpyJxGgA

## Brief (Austin)
Products / Finishes / Materials mega-menu thumbnails look AI-generic (the Work panel looks real because it shows real work). Rebuild in Higgsfield seeded from our own real projects: heavily influenced, but with new brand and colour. Review images before any Lovable send, to save coding credits.

## Approach
- Seeds: public `portfolio_images` (643 rows, Supabase `ai-visualizer/portfolio/…webp`), imported into Higgsfield with `media_import_url`.
- Format: 21:9 at 2K (menu tiles are about 2.29:1).
- Base prompt (on every image): medium format, 90mm, f/8, everything sharp; matte charcoal slate plinth; 5500K neutral key from upper left, "never cream, never amber"; a natural off-square set arrangement; real paper physics. Forbidden list: glow, beams, haze, amber cast, wax seals, dried flowers, ribbons, hands, garbled type, real-brand logos.
- What stops it reading as AI: identifiable objects (a stationery set, a suite, a retail kit, foil rolls, an ink drawdown, a press sheet) in place of texture macros; deep focus; neutral white balance.
- Model results: GPT Image 2.5 (high) had the best readable type (wedding). Nano Banana Pro (Higgsfield reports it as `nano_banana_2`) was the most photographic for objects and packaging.

## Picks (Higgsfield job IDs)
| Slot | Model | Job |
|---|---|---|
| Cards & Stationery | NBP | b94e3412-7b0b-4466-9745-16bf2f742174 |
| Wedding & Events | GPT 2.5 | a4fd133a-5e1a-4488-8dee-4b2af81ebc88 |
| Packaging & Retail | NBP | 4b323c1b-f64d-4ce4-8a84-0b50b2a4a8d2 |
| Foil stamping | NBP | ddde20e1-f92d-4d98-bc78-135eafeecb92 |
| Emboss & Letterpress | NBP | d25bc53d-1f56-4bea-8715-40bf76476579 |
| Edges & Thickness | NBP | 68c7f62c-4a58-4729-9ce5-7388d413fa60 |
| Die Cut & Coating | GPT 2.5 | 653b2be1-3981-4923-91cc-9af4a32a0ecc |
| Paper | NBP | 2155d36e-b06d-44ac-892f-16ed0e7ff1c5 |
| Foil library | NBP | 050904bc-5567-48ee-b19f-04af8b856435 |
| Spot Ink | NBP | d7871fe2-922d-479f-81ce-6e457a68605f |
| Curated CMYK | NBP | e88445a6-0fe0-4544-af23-0027c2abf916 |
| Packaging Substrates | NBP | f7e07877-f1c7-4edf-8639-de92e2c30b6b |

**Alternates:**
- cards 5c1fa4f3-e2ad-4c34-b343-dffb6282ce70
- pack 8e951264-f962-4909-993f-853ebc32a98a and 25e98028-fb54-4a6d-8c34-6a7272dbbc50
- foil a5a42adf-1e23-4a4a-b150-c8302d63cabc
- edges c409b7e5-98d0-43dd-bc4b-281e05a09039
- die cut 95629591-c62f-41fd-ae3d-1d8c93be3e57

**Rejected:**
- wedding NBP a367a2c2: garbled copy.
- First foil (0b11f4b1), edges (ce3509ae) and die cut (38a99fe1): toy-like, or physically wrong (a single blue core line per stack).

## Seeds used
- **Cards:** portfolio rows 607 (thermography letterhead), 36 (two-colour letterpress), 37 (red-core triplex).
- **Wedding:** 283 (terracotta villa suite), 600 (poppy-liner envelope), 236 (founder suite; no names carried over).
- **Pack:** 2 (Levain belly band), 451 (arch hang tags), 431 (kraft sticker roll).
- **Finishes and materials:** 35, 72, 43, 61, 38, 37, 39, 45, 46, 168, 68, 36, 31, 16.

## Open items
- **The menu label "Spot UV on uncoated" is not makeable.** Change it to "Clear foil on uncoated" or "Spot UV on soft touch" in the Lovable send.
- **The CMYK press-sheet photo is a little stock-like.** It could be re-rolled with one of our own case-study images printed on the sheet.
- **Spend:** 32 generations, about 50 Higgsfield credits.

## Next
After approval:
1. Export each image at 1600px and 830px as webp.
2. Send one Lovable prompt, BUILD with no publish, to swap the 12 assets. Set width and height on each image, and fix the label.
