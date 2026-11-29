# Studio taste loop + test bench: status

*Updated 11 Oct 2026 07:05 UTC. Protocol: `00-protocol.md`. Rubric: `../test-bench/rubric.md`.*

## ⏸ PAUSED by Austin (11 Oct 2026 ~07:00 UTC)
- Austin: "If it's only testing version 3, we need to pause this until we finish development on V3."
- It only tests V3: it drives `/studio?k=<gus_preview_key>` (the test door, photo-first V3 engine). Customers have been on V1 since 5 Oct 11:17 UTC (`studio_tuning_overrides.studio_brain = {engine: v1}`). The scheduled-task prompt's "photo-first for every customer" line is out of date.
- Scheduled task "Peppermint Studio taste loop + test bench" `trig_01QKxohDhFZRgFpCsxYg9JDR` is **disabled** (schedule kept: 08:46, 12:46, 16:46, 20:46 Berlin). Resume only on Austin's word: `update_trigger enabled=true`. Before resuming, fix the prompt's live-engine line.
- Rule: `claude/agent-ops/override-2026-10-11-studio-v3-bench-paused.md`.

## R26 (partial, 11 Oct 06:47–07:00 UTC, stopped mid-run; not graded, no Lovable prompt)
Live `/version.json` `mv32rcl3` (likely carries RETRY-CHAIN-1). Briefs: wedding, jewelbox, hangtag. Raw evidence for V3 development:
- **Jewelbox `9a916fa1`** "Pressed Powder": first photo ~70 s after concept (hero 06:50:02), flat 06:50:52. macro_finish cancelled at 149 s; three_quarter **passed word check at 06:54:54, then the worker died (`follower_dead`) before `render.final`**, finished work lost. 3 finals on page at 641 s.
- **Hangtag `86585e78`** "Moss Stitch": attempt 1 failed WORD_CHECK (duplicate "Moss & Loom"); redraw handed off in 4 s and passed, first photo 06:50:58 (~135 s after concept). macro_finish died (`follower_dead`) and was redriven; 3 finals at 697 s.
- **Wedding `298e2604`** "Day Into Night": **no photo in 9 min (customer saw "Redrawing now…")**. Attempt 1 failed WORD_CHECK (duplicate "funk, soul and disco"); attempt 2 died at ~30 s of developing three times (06:51:01, 06:52:32, 06:56:52; `render.cancelled` / `follower_dead` / `redrive` 1→2). Copy also regressed: `copy.manifest` added back "funk soul and disco by the" (the brief fragment), and `log.identity_guard` turned "evening party 8 till 2 at kater blau" into "YOUR NAME", then withheld it, so Kater Blau may be missing.
- Pattern across all 3: image calls die around 30–150 s and get cancelled/redriven (`follower_dead`). RETRY-CHAIN-1 cut idle gaps (redraws start within 2–4 s), but the workers themselves die.
- Local only (not uploaded): page screenshots and text in the session workspace.

## Earlier
- R25 results `claude/studio-v3/test-bench/results-2026-10-10-1915.md` (0/2/1, avg 3.03); prompt RETRY-CHAIN-1 `claude/studio-v3/taste-loop/fix-2026-10-10-retry-chain.md` (built 19:38 10 Oct).
- R24 results `claude/studio-v3/test-bench/results-2026-10-10-1510.md`; older rounds and prompts in Drive folder `1-hS6gxYIXfplSTiuaIPArJoVs91CVpfn`.
- Taste Bench grades: 0 (26 rounds).

## Open fix candidates (for V3 development, not for the paused loop)
1. Render workers die mid-image (`follower_dead`, cancelled at 30–150 s), incl. after a passed word check (R26, 3/3 sessions).
2. Wedding copy: "…by the" fragment back in the manifest; identity guard replaces the party line with "YOUR NAME" (R26 `298e2604`).
3. Ideas generic (name centred on the object), idea/uniqueness/wow at 2.0 for rounds.
4. Word check misses broken glyphs ("Bran)dt", R25 `b502a770`).
5. Magnetic flap box construction (A-frame lid, R25 `05293051`).
6. Pricing (Austin only): candle-box ladder inverted.
