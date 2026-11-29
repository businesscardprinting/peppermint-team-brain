# Override 2026-10-15 ~19:10 UTC · Austin: Nano Banana Pro 4K before every trace and every proof

Austin (Cowork, Tom's Vectorizer.ai sample): "For the nanobanana Pro 4K result, please wire that in ... for the 2D proofs that we send clients and for the print-ready outputs. ... having it redrawn, even if it's not 100% one-to-one, is at least going to be crisp and clear."
Fold one dated block into the top of standing-overrides.md. DB: curation_knowledge 21a7e66b (updated), agent_inbox_notes to orders-autopilot, quote-autopilot, plate-room, all.

## Rule
1. Never trace or proof from a customer raster at native size. Every customer raster (logo, lettering, mark, art) is first redrawn by **Nano Banana Pro at 4K**, then traced, then plated, and the 2D proof is drawn from the cleaned vectors.
2. Method = `claude/prepress/pp_upscale.py`: `prep` (white-pad to an NB Pro aspect so it can't reframe) → NB Pro 4K (Higgsfield `nano_banana_pro`, resolution `4k`, NB_PROMPT, 4 credits; later Ops Bus `files.nbp_upscale`, PREPRESS-NBP-1) → `register` (crop the pad, align onto the source so plates keep their positions; needs reg IoU ≥ 0.90) → trace.
3. **Read-back:** every word, number, @handle, URL and email in the cleaned file must match the source. NB Pro sometimes changes small characters. A changed character never ships: typeset that line (matched or licensed font) or use the plain route for it.
4. Fallback "plain 6x" (`pp_upscale.py plain`, free code) only when NB Pro is down or over cap, reg IoU < 0.90, or a region failed read-back.
5. Unchanged: lettering is typeset with a matched or licensed font when one fits; customer finished vectors are separated, not redrawn; vectors we draw get the designer check (10 Oct rule).
6. Log "UPSCALE: NBP4K (aspect, reg IoU)" or "UPSCALE: A 6x (reason)" in build_notes / the internal note.

## Evidence (bench test 15 Oct, Tom's "Norric" sample, client file simulated at 186 x 74 px, error if printed 50 mm wide)
| Route | mean edge error | worst 1% | max | nodes |
|---|---|---|---|---|
| Trace at native size (= our agent's notched output) | 0.041 mm | 0.24 mm | 1.0 mm | 208 |
| Plain 6x upscale, then trace | 0.010 mm | 0.09 mm | 0.50 mm | 618 |
| NB Pro 4K, unpadded (reframed itself) | 0.04–0.06 mm | 0.18–0.46 mm | | 450 |
| **NB Pro 4K padded + registered, then trace** | **0.013 mm** | **0.09 mm** | **0.16 mm** | **330** |
On a blurry source, NB Pro restored thin serifs the plain route lost (p99 0.22 vs 1.16 mm).

## Cost
Higgsfield 4 credits per 4K image; platform route (Gemini direct, own key) ~ $0.24 per image, ~45 images/week ≈ $1.5/day, ~$45/month. Cap 60/day in PREPRESS-NBP-1.

## Also decided this session
- Recraft MCP returns HTTP 429 on every call since ~17:40 UTC 15 Oct (account has 949 credits; our agents made only 2 Recraft calls in 2 days). It is no longer on the critical path: NB Pro + potrace (pp_trace.py --upscale 1) is the default trace.
- Housekeeper parking (Austin: "clean some of the archive"): 12 never-built / never-sent Lovable prompts stubbed 15 Oct ~19:00 UTC, full texts in peppermint-brain docs/ at commit d05c4c36 (QUOTE-COACH-1, FILEPREV-1, CONSULT-1, ENGINE-01, OPP-1, COORD-1, CONSULT-1 portal recaps, AGENT-DESK-2/3, RQ-1, REPRINT-1, INSP-G2c). Housekeeper item 2 (NFC/metal listener log split) still open.
