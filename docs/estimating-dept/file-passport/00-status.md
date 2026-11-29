# FILE-PASSPORT-1 · status

**Updated:** 2026-10-09 ~05:45 UTC · Cowork (Austin chat)

## Ask (Austin, 9 Oct)
Spot customer art that is already finished, layered vector at intake, and send it straight to masks and separations. Spend no tokens, credits or time re-tracing or rebuilding vectors, except to build masks for spot inks, letterpress, emboss/deboss, spot UV and foil.

## How it works today (findings, 9 Oct)
- **Agents mostly make the right call.** About 15 Lane 1 "separate from their file" proofs went out this week. All 8 AI-vectorize runs this week were on raster sources; none re-traced a vector file.
- **But the call is re-made with tokens every run.** Every agent opens, rasterizes and eyeballs the files again, because nothing is stored:
  - `file_previews` has 0 rows;
  - there's no per-file grade;
  - ART-READ-1 (store the Art Read on quotes) was specced but never built.
- **Humans can't see it at intake.** The quote page doesn't say "this is a print-ready vector with 2 spots". Its only record is free-text agent notes.
- **Nothing enforces it.** A File Clinic / Plate Room ticket, or a vectorize command, can run on a vector-ready file without a reason.
- **The Plate Room is an LLM run even for pure separations.** No deterministic split-by-spot path exists.

## What we're building
FILE-PASSPORT-1 (sent ~05:40 UTC, `umsg_01m4fhkrgpey3b9ty6zv63b42z`). Prompt: `lovable-prompt-FILE-PASSPORT-1.md` in this folder.
- **Passport and grade on every customer file, in code (no LLM):** vector vs raster, fonts, image ppi, spot colours, layers, size and bleed, RGB, hairlines.
- **Art Read stored** on quotes and orders.
- **Chips** on quote and order pages.
- **Grades in agent context views.**
- **`separate_only` ticket kind**, the default for vector-ready art.
- **Ops Bus guard:** a retrace on vector-ready art needs `rebuild_reason`.
- **Pressman exact-path fidelity** on separate-only plates.
- **Backfill report**, including "vector-ready but traced anyway".

**Standing rule (live now, before the build):** `claude/agent-ops/override-2026-10-09-finished-vector-separate-only.md`.

## Pending
- [ ] Lovable build finishes; read the Part 0 + backfill report; log the result in the send log.
- [ ] Austin publishes.
- [ ] Board run folds the override into standing-overrides.md.
- [ ] Next step after it ships: a deterministic `separate_only` worker (server code splits a vector PDF by Separation/layer into named plates + outlines/bleed via pikepdf/mupdf; LLM only for judgement calls). This takes the hourly Plate Room run off tokens for Lane 1. Spec it once the passport data shows the volume.
