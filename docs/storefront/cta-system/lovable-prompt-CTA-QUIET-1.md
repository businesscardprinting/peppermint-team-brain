# CTA-QUIET-1 · Quiet arrow-chip pill: clean rest state, honest hover

**Status:** sent 1 Nov 04:53 UTC (Cowork, Austin chat on his screen recording of "Get a custom quote"), message `main:user#00000000012606#usr:DJA7WGL5`. BUILD only, not published. Rule record: `claude/agent-ops/override-2026-11-01-quiet-pill-button.md`.

## Diagnosis (Cowork, from Austin's 8.7s recording, light theme, cream section)
- At rest a faint pill a shade lighter than the page cream is visible: a half-rendered "ghost" state.
- Hover: warm-gray pill, slight growth, arrow ↗ → →. The pill grows past the coral chip on the right, so the chip isn't flush.
- The cursor stays the default arrow (no pointer).
- This is not the solid ink `go` pill (no ink fill in light mode), so it's a quiet/secondary arrow-chip variant or a page override. Lovable has to identify which.

## Prompt (as sent)
See the Lovable message above. Summary: transparent at rest; warm-gray hover on fine pointers (dark = lifted warm surface); press state everywhere; focus ring at rest; `cursor: pointer`; chip anchored flush right in every state; shared variant fixed site-wide; solid go/buy/ai untouched; contract tests; before/after screenshots at 1440 + 390 in both themes; list every page using the variant.
