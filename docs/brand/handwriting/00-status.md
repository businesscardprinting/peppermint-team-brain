# Peppermint Hand (Austin's handwriting): status

Owner: Austin. Started 2026-10-09 (cloud session, "handwriting font + brand guide" chat).

## Why
Austin: a person's handwriting is their "social DNA" (where and when they were schooled, habits, taste). He wants to test weaving his own hand into the site, and maybe a real font from it. Framed as an experiment, not a decision.

## What shipped (9 Oct)
- **Test page (artifact):** https://claude.ai/artifact/AqJePDn5jqXS4SDBLGTdUY ("Peppermint Hand"). 18 words + 2 hooked arrows traced from IMG_7521–7540, placed as margin notes on a spec sheet, a proof check and a paper-library tile, with a show/hide switch. Also: five usage rules, a reading of the hand (no graphology claims), the font route and a tool comparison.
- **Traced words:** single-path SVGs (`fill=currentColor`): typography, deboss, pms, raised-uv, soft-touch, all-4-edges, black-cotton, pulp-board, material, tangible, envelope-vs-sleeve, folded-half-sleeve, remove-edge-foil, foil, ivory-pigment-foil, black-soft-touch, arrow-1, arrow-2 (+ a few rejects). Sent to Austin as `peppermint-hand-words-svg.zip`. Ink isolation keys on blue ballpoint vs paper/orange highlighter; intruding strokes from neighbouring words are dropped.
- **Font pipeline (tested end to end on simulated, warped, shaded phone photos):**
  - `make_template.py` + `charset.py` → `peppermint-hand-template.pdf` (2 Letter pages, ArUco corner markers, light-red guides that drop out). Page 1: A–Z, 0–9, punctuation. Page 2: a–z, then a second a–z ("2nd"), plus arrow, turn arrow, tick, cross, star, heart.
  - `scan_to_font.py out_dir photo1 photo2` → detects page by marker ids, flattens perspective, traces each cell (potracer), writes `PeppermintHand-Regular.otf` (CFF) + `.woff2`. Cap line = 700 units, x-height 417, baseline from the template. `calt` swaps the second of a double letter to the `.alt` glyph (verified with HarfBuzz: Peppermint → P e p p.alt …); `salt` exposes all alternates.
  - Scripts saved next to this doc. Needs: opencv-contrib (aruco), potracer, fonttools[woff], scipy, reportlab.

## Recommendation given
Use traced real words as margin notes (two per screen max, never coral, never on checkout/forms, never for anything a customer must act on). A handwriting font is for scale uses (agent-written proof notes, packing slips, quality-promise card), not headlines. Agency-grade version = commission a type designer.

## Pending
1. Austin fills in the template with the same blue ballpoint and sends 2 photos → build the font, then a specimen + a proof-note mock using it.
2. Austin's verdict on the test page (keep, tweak, or drop).
3. If kept: a small Lovable job adding a `HandNote` component (inline SVG, `--pen` token, reduced-motion safe) and 3–5 placements. Not sent; check ACTIVE-BOARD first.
4. Optional: capture a real signature ("Austin") for email/quote sign-offs.

## Next step
Wait for the filled template photos.
