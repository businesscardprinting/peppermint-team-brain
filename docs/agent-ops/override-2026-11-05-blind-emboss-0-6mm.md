# Override 2026-11-05 (Austin, Cowork): blind emboss minimum line = 0.6 mm (Hank)

"Hank said 0.6 mm for the blind emboss rule … update our docs, our rules, our prepress and our vector engine. Not in a way to be super anal; we still want some flexibility."

## The rule
| Item | Value |
|---|---|
| Blind emboss minimum raised line / rule | **0.6 mm** (≈ 1.7 pt, 0.024 in). Replaces the old 0.5 mm house number. |
| Gaps, counters, type | Unchanged for now: gap/counter 1.0 mm (more on deep embosses), type governed by the counter rule. See `claude/prepress/blind-emboss-tolerances-research-2026-11-04.md`. |
| Scope | Blind emboss on paper/cotton at Hank (brass or magnesium). It does NOT change the foil and letterpress minimum (0.1 mm, 0.15 mm+ best, 8 Oct override). Mirror or cast-coated board keeps the stricter research numbers (1.5 mm line, 2 mm gap). |

## Flexibility (how agents and prepress apply it)
- **≥ 0.6 mm: pass.**
- **0.5–0.6 mm: warning, not a block.** Thicken where it doesn't change the look; if thickening would change the character of the art, keep it, note it on the order and in the proof message ("a few fine lines may emboss softer").
- **Under 0.5 mm: fix.** Thicken to 0.6 mm, or move that detail to deboss, foil or letterpress, or drop it from the emboss plate. Tell the customer only what changes in the look.
- Short isolated strokes (e.g. a serif, a dot) are judged by eye, not flagged one by one.
- Hank's word on a specific job overrides the table.

## Where it applies
- `production-rules.md` (memory): updated 5 Nov.
- Prepress / Pressman line test, MASK-EDGE checks and the vector engine: Lovable job EMBOSS-RULE-1 (send log 5 Nov).
- Public guides (EN + DE emboss/deboss file setup): 0.5 mm → 0.6 mm in the same job.
- Supersedes the 0.5 mm line minimum and the research doc's 0.7 mm proposal for standard stock.
