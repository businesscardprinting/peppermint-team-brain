# House Spec: status

**Canon:** `claude/house-spec/house-spec-v1.md` (v2 block on top, 8 Oct 2026). Site and edge functions: `src/data/house-spec.ts` + `supabase/functions/_shared/house-spec.ts` (parity + consistency tests).

## 12 Oct 2026 (Austin chat: "make sure prepress and the plate engine aren't still on 0.6 mm")
- **Shipped / verified v2:** house spec, rulebook v2, training manual, pp_preflight.py (FLAG at 0.10 mm line / 0.15 mm gap), house-spec.ts both copies, live minimum-line-weight guide, DB feasibility rules R04 / PR2-FOIL-02 / PR2-RAISED-01, active curation_knowledge, memory. New fact recorded: a 0.1 mm line strikes at ~0.15 mm (`claude/agent-ops/override-2026-10-12-foil-line-floor-reconfirmed.md`).
- **Pending:** Austin re-uploads 6 patched skills (QC, art director, finish curation, brand voice, creative art direction, identity mark direction). Studio V3 type library erosion test. Lovable sweep of hard-coded minimums (after FILES-HOTFIX-1).
- **Next step:** after the re-upload, grep the skills mount for `0.6 ?mm|1.7 ?pt` to confirm zero hits.
