# Studio realism audit · 26 Oct 2026

Trigger: Austin sent the Black Oak Truffle Co. render (cast-metal 3D truffles on a flat-foil card). "Anytime there are super 3D objects protruding off of the card, that's a big no-no … multi-level embossing … is pretty subtle … it wouldn't look like it's made out of metal like that." Also: "The layouts and the typography still look fairly generic."

## Source of the truffle render
- Visualizer session `1e3e8047-f71d-4827-9d81-e3f71a75d40e`, brain `curator`, published 24 Oct as inspiration cards "The Founder's Vision" (`9c711881…`) and "The Art Director's Push".
- The customer wrote: "Flat metallic gold hot foil stamping for the central truffle cluster and oak leaf wreath (no 3D sculpted embossing die)". The session was a refine of earlier 3D renders, so the hallucination compounded.
- The brain's `mockup_prompt` said "raking lighting highlights the indentation and metallic reflection of the gold foil". `final_copy` carried "Paper Stock & ThicknessMaterial" from the brief, and `word_check` passed it, so it printed on the card.
- Curator brain = `claude-haiku-4-5` (`studio_tuning_overrides.studio_curator`). Recipe = `curator_recipe` v2.1-caliper: has caliper rules, nothing about relief height.
- `_shared/depth-realism.ts` already has a good relief block for the V1 card/wedding prompts. Whether the Curator image call uses it is to be confirmed by STUDIO-REALISM-1.

## Method
123 public inspiration cards from the last 10 days (all source `v1`, Curator images). Four independent Sonnet vision reviewers, ~31 images each, rubric = rulebook v2 render guardrails + caliper override + Austin's relief rule + an art-director creative score. Rubric: realism + creative, JSON per image.

## Results
**41 fail (33%), 68 minor (55%), 14 clean (11%).**

| Pattern | Images |
|---|---|
| Cast metal / chrome / 3D objects off the surface | 16 (10,12,16,19,20,22,24 truffles; 50,70,72,75,86,93,110,112,117) |
| Edge too thick, extra plies, fused stacks | 29 |
| Foil on steel | 3 (50, 76, 112) |
| Gilded edge on rounded corners | 5 (16–18, 20, 22) |
| Foil / decorative QR | 11 |
| Spec words printed ("Paper Stock & ThicknessMaterial", "Cormorant Garamond", "Montserrat & Pinyon Script", "blind emboss underlay", "NEGATIVE RELIEF", "Mark only") | 7 |
| Finishes added/dropped vs spec (blind rendered with ink+foil, letterpress metallic as foil, silver spec as gold) | ~30 |
| Garbled or invented copy ("Ahmad", 555 numbers, "Daiel Trulli", "HONYSUCKLE") | ~20 |

Creative: 19 of 123 scored 4+/5. Brain output shows why: almost every `composition` is "mark centred and dominant, name small and centred below", and concepts in one session share a type direction ("a classical serif with moderate contrast, set small and slightly tracked wide"), which breaks the recipe's own rule. Strongest images: oversized tonal deboss wordmark (73/74), giant monogram (29), lowercase title vs tiny tracked credit (77), scallop die-cut (4/5), gestural brush mark (83), half-black/half-white lid (116), tonal blackletter (111).

Failed image numbers: 10,12,16,17,19,20,22,24,27,32,36,45,50,58,60,66,70,72,73,75,76,82,86,87,89,90,93,101,102,104,106,108,110,112,114,115,116,117,118,120,122. Card ids are in STUDIO-REALISM-1 §3b (hidden from the wall in that job, reversible).

## Fix
- Rule: `claude/agent-ops/override-2026-10-26-relief-truth.md`.
- Build: STUDIO-REALISM-1 (`claude/studio-v3/lovable-prompt-STUDIO-REALISM-1.md`). Covers relief truth in code, deterministic spec fixer, vision check + one reroll + gallery hold, hiding the 41, braver layout/type rules, Curator brain to Sonnet 4.6.
- Couldn't patch `curator_recipe` live from chat (the safety check blocks writes to shared config), so the recipe change rides in the Lovable migration.
