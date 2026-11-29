# Consult Brain — 00-status

**Initiative:** take Austin's consultation knowledge, voice and plays from every recorded call and build them into the agent team. Estimating, quoting and the creative consultant come first; live chat, Studio and the FAQs follow.
**Owner:** Cowork (Claude). Started 2026-10-06.
**Extends:** `claude/estimating-dept/finish-curation.md` (FC). Chapters cite FC rule numbers rather than repeating them.

## Sources mined
- 51 calls from Jun–Oct 2026:
  - 21 Gemini Meet notes from the zip (12 substantive, 9 empty stubs);
  - Drive Meet notes;
  - 8 Wispr Flow phone and Google Voice calls.
- 1,147 extracted insight lines, then 5 chapter syntheses written by 5 parallel agents.
[line removed: personal]
- **Phase 2, not yet mined:**
  - the 2020 Zendesk live-chat transcripts (Drive folder `1IjOnlAV3R22Z_KvwEMM6pw1VZAAIbhuT`);
  - the 2022 Easterncliff consultation mp3.

## Chapters (this folder)
| File | What | Rows |
|---|---|---|
| A-materials.md | Paper, thickness ladder, laminates, edges, die-cut, packaging, metal/NFC | 93 |
| B-color-marks.md | Ink on dark stock, Pantone C/U, foil families and codes, letterpress, emboss/deboss, UV, combos | 116 |
| C-design.md | Taste (one star, restraint, pizza layers), AI-art rebuild checklist, file prep, type floors, wedding suites | 109 |
| D-commercial.md | Setup economics, sets and quantity ladder, build-down, timing and rush, proofs and samples, guarantee, order flow | 120 |
| E-voice.md | Personality, lexicon, 31 metaphors, consult arc, 35 plays, 21 objections, hard lessons, chat adaptation, team coaching | 101 |
| 00-questions-for-austin.md | 16 decisions with defaults (deadline Fri Oct 9) | — |
| (backup) | All 539 rows live in `curation_knowledge` (source prefix above). The JSON backup was removed from the project on 6 Oct to stay under its size cap. | — |
| lovable-prompt-CONSULT-1.md | Build prompt for wiring the brain into agents | — |

## Shipped (2026-10-06)
- **539 rows loaded into `curation_knowledge`** (450 active, 89 draft).
  - Source prefix: `consult-brain-2026-10-06/<chapter>`.
  - Rollback: `delete from curation_knowledge where source like 'consult-brain-2026-10-06%'`.
  - Firewall-scrubbed: vendor and cost detail appears only in internal_note.
  - Softened on load: "unlimited proof rounds" became "we revise until it's right"; the make-good row that mentions Austin's cell is now internal-only; the sea-freight row is internal-only.
- **16 questions for Austin** went to Needs you (admin_notifications `43d6ea50`, due Fri Oct 9).
- **CONSULT-1 sent to Lovable** (`umsg_01m4833jnaexb8zmnwct86zhsc`, queued, build only). It asks for four things:
  - a relevance RPC to replace "load all rows";
  - the `austin-consult-voice` card for live chat, Studio, quote autopilot, orders agent and Learn drawer;
  - a draft review queue;
  - about 40 FAQ drafts that staff approve before they go live.
  - An empty stub went out first by mistake (`umsg_01m4832jmpf52r23az3rdfd40m`); the full message tells Lovable to ignore it.

## Pending
- **11:55 UTC check:** Lovable queued CONSULT-1 but hasn't started it. It sits behind CURATE-1, FILEPREV-1 and QUOTE-COACH-1; the spec is saved word for word at `.lovable/queue/CONSULT-1.md` (commit `8d6f6cc9`, 2.4 credits). The DB has no RPC and no voice-card table yet.
- CONSULT-1 build report, then Austin publishes.
- Promote or retire the 89 draft rows in /admin/knowledge/curation.
- Austin's answers to the 16 questions go into standing-overrides, then update the rows they touch. If he's silent, the defaults apply on Oct 9.
- Phase 2: Zendesk 2020 chats.

## Next step
Check the CONSULT-1 report. After Oct 9, fold the answers (or the defaults) into standing-overrides and update the affected rows.
