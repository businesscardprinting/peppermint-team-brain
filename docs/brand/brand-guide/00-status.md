# Peppermint brand guide: status

Owner: Austin. Started 2026-10-09 (cloud session, same chat as Peppermint Hand).

## The ask
An extensive brand guide for every medium (print + digital) at the level of Pentagram or the SF studios that work for Anthropic/OpenAI. Firm up colour in CMYK, RGB/hex and Pantone. Not a template or "Creative Market" output.

## Sources found
- **Pavlo Visuals logo PDF, 9 Mar 2025** ("PP_Rebrand_09-03-25", Drive `1q41AostIwKzFuRrGMtKaLkS6RcHng4sZ`, 44 slides, 1920×1080). 7 mark options; chosen = option 2 (the swirl/pinwheel), wordmark Oldschool Grotesk Medium. Typeface options shown: Oldschool Grotesk, TT Norms Pro, Viksjø, Blanche. Colours in the file: coral **#FF6666** (RGB 1/.4/.4), off-black **#151515**, white. It is a logo-options deck, not a guide: no clear space, minimum sizes, Pantone or CMYK.
- **Live site (9 Oct, Firecrawl branding scrape):** headings Fraunces, body Instrument Sans (DM Mono / M PLUS Rounded in the stack per the 5 Oct decision), paper **#F9F8F5**, ink **#12110C**, muted **#6B6357**, a gold **#CDA160** read as primary, 10 px radius, pill secondary buttons.
- **`claude/brand/pp_brand.py`** (logo lifted from the live header): coral **hsl(354 100% 65%) = #FF4D5E**.
- **IG Spec Sheet No. 01:** coral painted edge matched to **PMS 178 C**.
- **Typography DECIDED (Austin, 10 Oct 2026):** PP Kyoto Light headlines, Kyoto Light Italic accent, PP Air Regular body, Air Medium buttons/nav, Air Mono labels/numbers (Kyoto Regular for title-step headings). Logo stays Oldschool Grotesk (serif headlines contrast it). Sent to Lovable as TYPE-2 (`umsg_01m4jrm8zbeq4t8aggykqxr4g9`, fonts in repo commit `f3b3b88`); live after Austin publishes. Chapter 4 uses this; the bench (`claude/studio-v3/pantry/pangram-type-trials-2026-10-06.md`) is closed.

## Finding: three corals in use
| Source | Value | ΔE2000 vs Living Coral screen value |
|---|---|---|
| Living Coral 16-1546 TCX (commonly published screen value, not confirmed on pantone.com) | #FF6F61 | 0 |
| Pavlo 2025 PDF | #FF6666 | 3.7 |
| Site / pp_brand | #FF4D5E | 7.7 (visible) |
Plus PMS 178 C on edge paint. 16-1546 is a TCX textile colour, not an offset ink (house rule: convert to the nearest solid C/U and confirm by eye).
Contrast: every coral fails as text on the paper colour (2.6–3.1:1) and white-on-coral fails AA (2.7–3.2:1); black ink on coral passes (5.8–6.9:1). The guide needs a deeper "coral ink" for links/text and should set type in ink on coral surfaces.

## Proposed method for the coral (print-first)
1. Pull 4–6 candidate chips from the physical Formula Guide, C and U (include 178 C), and draw them down on the house stocks (cotton, Colorplan, coated silk).
2. Austin picks the coral's "personality" on paper, not on screen.
3. Measure the winner (spectro or Pantone Connect Lab) → one Lab target.
4. From Lab: CMYK build per profile (GRACoL 2013 / FOGRA51 coated, CRPC3 / FOGRA52 uncoated), checked against the nearest **Curated CMYK** card Austin owns; sRGB hex; a Display-P3 value for wide-gamut screens; a deeper text-safe coral.
5. Record it all in one place (tokens file + pp_brand.py) so site, proofs and print pull the same numbers.

## Proposed guide outline
1. Brand idea and voice (positioning, "Very particular printing", links to voice docs)
2. Logo: mark + wordmark, lockups, clear space, minimum sizes (mm and px), colourways, don'ts, and production versions (foil, deboss, letterpress, one-colour, knockout), favicon/app icon
3. Colour: coral (spot C/U, CMYK per stock, RGB, P3, text-safe), paper and ink neutrals, foils and edge paint as brand materials
4. Typography: Kyoto + Air (TYPE-2), scale, web + print settings; handwriting as an accent layer (see `claude/brand/handwriting/00-status.md`)
5. Materials palette: the house card (LP-48) and named papers/foils as brand assets, which no software brand can have
6. Photography plates (`claude/brand/te-style-juice/photo-plates.md`; TE style juice is ON HOLD, so reuse only what Austin has approved)
7. Grid, iconography, motion, UI tokens
8. Applications: cards, stationery, proofs, packaging, insert cards, email, social, site
9. Governance: file names, one source of truth (tokens + pp_brand.py), who approves changes

## Pending (Austin)
1. Go/no-go on the coral drawdown (needs the physical Pantone books and house stocks).
2. Format: build the guide as a living Design System artifact (recommended) and a PDF export for printers.
3. ~~Typography pick~~ done 10 Oct (Kyoto + Air). Follow-ups: quote PDF and email templates still use Fraunces/Instrument Sans; confirm the Pangram licence covers web use at our pageview tier.

## Next step
On Austin's go: build chapters 2–3 first (logo + colour), since every other chapter depends on them.
