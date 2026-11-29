# STAFF-ASSIST-7 · Inspect + pin mark-up: the feedback loop on canvas tiles

BUILD only, do not publish. Sent inside the 06:00–12:00 UTC window (21 Oct). Depends on STAFF-ASSIST-6 (commit `efaa07f5`: `CanvasBoard.tsx`, `CanvasGallery.tsx`, `staff_canvas_items`, `canvas.functions.ts`). If those are missing, stop and tell me.

## Why
Austin (owner) asked: what's the most effective way for the team (Bailey, Francis, Tom, Aurora) to look at proofs and print-ready files the assistant makes, and give feedback so it can refine them? The canvas board from STAFF-ASSIST-6 is the right home. What's missing is the close look and the feedback itself. Today "Revise" is a free-text box with no position, and every revision lands as a loose tile. Staff need to point at the problem ("this line, 2 mm higher"), see V1 → V2 → V3, and confirm each note was fixed.

## 1. Chat stays light
In the chat panel, every visual result shows as a small thumbnail card (max ~160 px tall) with two buttons, **Open on canvas** and **Inspect**. Never render a full-size image or PDF inside the chat bubble. If that's already the behaviour, leave it.

## 2. Inspect view (one tile, full screen)
- Opens from a chat card, a tile's button, or a double-click on a tile. Esc or ✕ closes it and returns to the board.
- Zoom: **Fit**, **Real size** (existing), **100% pixels**, 200%, 400%. Pinch or Ctrl+scroll also zooms; drag pans.
- **Loupe**: hold `L` (or a toolbar toggle on touch) to get a 3× circular magnifier under the cursor. It's for proofreading small type and hairlines.
- Front/back toggle when the tile has sides.
- Overlay toggles reuse the existing ones: trim, bleed, safe, low-ppi amber.
- **PDFs (print-ready files):** render pages with pdf.js on demand at a sharp resolution for the current zoom. Add a **Plates** list for spot separations found in the file (spot colour names, optional-content layers): foil, spot UV, white, emboss/deboss, die/cut line. Each plate can be shown alone (black on white) or tinted over the art (foil = warm metallic tint, UV = glossy grey, white = checkerboard, die line = magenta stroke). If no plates are detected, show "Plates: none detected". Don't guess.
- ← / → step through versions (see 4).

## 3. Pins (point at the problem)
- In Inspect, a **Pin** mode (toolbar toggle, `P`) lets staff click anywhere on the artwork to drop a numbered pin and type a note. On touch, tap while Pin mode is on.
- Store pins as normalised x/y (0–1 inside the trim box, so they survive zoom and real size), page/side, note, author, created_at and status (`open` / `resolved`), tied to the tile **version**.
- Pins show as small numbered dots on the canvas tile too. Authors can edit or delete their own pins; anyone on staff can resolve.
- Pins are team-visible on the record's board (same RLS as `staff_canvas_items`, staff only).

## 4. Revise from pins → new version, not a new loose tile
- A **Revise with N notes** button sends the open pins to the existing revise path: `revise_layout` for layouts and `edit_image` for rasters. Each pin is numbered, with its position in mm from the trim's top-left, a small crop around the pin, and any extra free text. Keep today's caps, Go rule (≥25¢) and ledger.
- The result becomes **the next version of the same tile** (V1, V2, V3…). Add `parent_item_id` + `version` to `staff_canvas_items` if not present, additive only.
- On the new version, the previous pins show as an **"Addressed?" checklist**. The reviewer ticks each one resolved or keeps it open (open ones carry forward).
- **Compare with previous** opens the existing compare slider with V(n-1) automatically.
- The tile shows a version chip (`V3`) and a version strip in Inspect. Old versions are kept; Archive only hides them.

## 5. Quick verdict per version
A 👍 / 👎 on each version in Inspect, with 👎 opening short reason chips (Wrong layout, Type error, Colour off, Low resolution, Not print-ready, Other). If `feedback_events` exists, write there with source `staff_canvas` and the tile + version ids. If it doesn't exist, store the verdict on the canvas item. No new AI calls.

## 6. Mobile
Inspect is full screen on phones, with pinch zoom and pan, and Pin mode works by tap. The version strip scrolls horizontally. The chat stays one tap away (existing **Chat** button).

## Data (additive only)
- New table `staff_canvas_pins` (id, canvas_item_id → staff_canvas_items, side/page, x, y numeric, note text, author_id, status, resolved_by, resolved_at, created_at), with RLS matching `staff_canvas_items`.
- `staff_canvas_items`: add nullable `parent_item_id`, `version int default 1`, and verdict fields only if `feedback_events` isn't used.

## Firewall + don't touch
- All of this is internal admin only. Nothing here appears in the customer portal or emails. The Review Desk stays the only path to a customer proof, and `proof.upload` is never called.
- Don't touch: customer portal, pricing, Stripe, the Anthropic relay (`image-provider-status`, 4b), page-aware chips (STAFF-ASSIST-5 is on hold), publish.
- New code uses `Shell`/`FormMeasure` for widths and `chunkedIn()` for any `.in()` list.

## Tests + smoke
- Tests: pin create/edit/resolve, normalised coords round-trip at Fit and Real size, revise payload includes numbered pins with mm positions, version ordering + "Compare with previous", plate list renders "none detected" for a PDF without spots, mobile Inspect layout.
- Smoke on the QR-1477 board: open Inspect on the front layout, drop 2 pins, Revise with 2 notes, V2 appears on the same tile, Compare with previous opens, tick one pin resolved and leave one open. Then open a print-ready PDF from PP-0862 in Inspect and report what the Plates list shows. Report the AI cost (expect ≤40¢).
- Update the "Assistant canvas" section in `docs/team-training-admin.md` and `src/data/training/admin.md` (3–5 plain lines for staff).

Run the full `bun run build` (all prebuild guards + vite build) and fix until it exits 0. Reply with: commit, files, migration, tests, smoke results, AI cost, and a one-line rollback.
