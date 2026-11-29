# Vector Engine ("Plate Room"): status

Plan: `claude/kickoff/vector-engine-kickoff.md`. Updated 2026-10-08.

## 2026-10-08: House Spec v2 + art fidelity (Austin, after Tom's catch on PP-2026-0726 Chad Montgomery)
- **Why:** the engine redrew Chad's breaking wave (spray strands ~0.3 mm) into a bold blob because the house foil minimum was 0.6 mm, and kept the AI's decorative diagonals. Our foil/letterpress partner says **0.1 mm floor, 0.15 mm+ best**. Tom flagged the same lost character on 0745, 0749, 0769, 0504, 0773 (Review Desk downs that nothing learned from).
- **Shipped (project + DB + tasks):**
  - Policy `claude/policies/art-fidelity-and-distillation.md` (character note → smallest-fix ladder → faithful trace, no "simplify/bolder" prompts on signature elements → fidelity check silent/visible/redesign → AI noise only in "Our take" → four-judge pass → plate-seeded render on proof v1). Standing-overrides top block 2026-10-08 ~16:00; austin-decisions entry.
  - House Spec v2 in 17 project docs (house-spec, rulebook v2, PREPRESS-LAW v1.2, both `pp_preflight.py` now FLAG at 0.10/0.15, training manual + Tom/Aurora cards, finish-curation, consult-brain A/B, Gus prompt, Chad case-study draft marked re-check). `curation_knowledge` 2054c370 + 53be10d0 retired, new active `69b15e8e`; feedback_events `2acf4dda`, `7bce8834`, `5ae35c77` (Tom's WhatsApp critiques captured).
  - Scheduled tasks: Plate Room worker reads the fidelity policy first + anti-example query + fidelity/judges in build_notes; Orders Autopilot (fidelity bullet, stale 3e/3f removed, inbox 275c16f2); Quote Autopilot (Art Read noise candidates; §H.5 simplify only for our own designs); expired Designer listener → **Rule Smith** daily 07:47 Berlin (clusters staff feedback → draft rules → one Needs-you).
  - Skill proposals shown to Austin: peppermint-art-director, print-peppermint-qc, peppermint-finish-curation.
  - PP-2026-0726: Hank told to hold the FRONT_1 die + asked 4 follow-ups (gaps, cotton/thick stock, min foil type, letterpress reversed) — production message `a267cf9e`; internal note `b0fcbd88`; Tom owns v02.
- **Lovable:** HOUSE-SPEC-2 ran partway (commit 24cd80f1: constants, AI prompts, DB rule rows). Credits ran out ~13:30 UTC and were back by 16:35. **FEEDBACK-LOOP-1 built** (`dbd3457f`): fidelity chips, multi-file fixes, original-vs-plate toggle, "Feedback on AI" button (F), Rules to promote card, `get_redraw_anti_examples()`, nightly `cluster_staff_feedback()` 02:10 UTC already live in the DB (drafts only; kept running). **HOUSE-SPEC-2b, 2c, 2d sent ~16:37 UTC** (code side; guides + FAQ; products, libraries, llms + residual audit). PUBLISH-GREEN-1 (another chat) made the build green, so publishing now is safe; public copy shows mixed 0.6 / 0.15 until 2c/2d land.
- **PP-2026-0726 at 16:35 UTC:** no reply from Hank yet on `a267cf9e`; no FRONT_1 v02 from Tom yet. Orders Autopilot pings Tom via Taskmaster if nothing by Fri 9 Oct 16:00 UTC (inbox 275c16f2).
- **Next:** read the 2b/2c/2d reports (tests green, residual list), then publish; Hank's 4 answers → confirm the gap/type numbers (draft until then); Tom's 0726 v02 → Chad side-by-side; wire an IoU fidelity score into the true-up kit (regression set 0726/0745/0749/0769/0504/0773). Rule Smith runs on an expensive model (Opus); switch to a cheaper one if Austin agrees.

## 2026-10-07: lessons from PP-2026-0765 + the true-up kit
- **What went wrong:** v02 plates were auto-traced from a 288 ppi chrome logo and traced small type. Result: grungy edges, slivers, octagonal rings, letters touching. It passed the old Pressman because the checks looked at overlap/safety, not edge quality or glyph gaps.
- **Now the rule** (`claude/agent-ops/override-2026-10-07-file-clinic-and-clean-vectors.md`): type is typeset (font-fitted), never traced; raster marks = Nano Banana Pro flat redraw → per-letter registration onto approved positions → geometric true-up; simple geometry drawn exactly; new Pressman gates (glyph gaps ≥ 0.12 mm, circles, slivers, 400% look).
- **Code:** `claude/vector-engine/trueup-kit-v1.md` (true-up with line merging/demotion, sharp-corner recovery, tangent easing; Schneider bezier fit; font fitting with HarfBuzz; K100 reportlab export with font-resource strip; Pressman checks). Worked example: `claude/proofs/pp-2026-0765-between-tracks/build0765_v03.py`.
- **File Clinic** (team/vendor flag → Claude chat → regeneration, all versions kept): `claude/file-clinic/00-status.md`. The **Plate Room worker** scheduled task (`trig_01UDsqfz4CGCXgjzcotQqgs3`) is the interim regeneration engine until the Railway service exists.

## Decisions (Claude, as technical lead; Austin delegated: "You need to decide")
- **Timing:** start P0 now. P0 and P1 never touch Lovable, so the paused queue and the publish backlog don't block them. P2 (wiring into the site) waits until the current backlog is published (VAT-1/1b, TRADE-1/1b, BN-2b) and OPS-2 is live.
- **Code:** a private GitHub repo `plate-room` on the Peppermint GitHub account (login `businesscardprinting`).
- **Hosting:** Railway, Hobby plan ($5/month, about $5–10 at our volume). It deploys automatically on every push and runs a Docker container, so Ghostscript and the Python libraries work. This replaces the Modal suggestion from 2026-10-02 because Railway needs the least ongoing care. Cloud Run is the fallback if idle cost ever matters.
- **Why now:** proofs are the Orders Autopilot's bottleneck, the scripts already exist, and every proof built in chat burns tokens that a service call would not.

## Blocked on Austin (about 15 minutes, one time)
1. Create the empty private repo `plate-room` and give this Claude session access. This session can only reach repos it has been connected to; it can't create repos.
2. Create a Railway account (sign in with GitHub), choose Hobby and add a card.
3. Keys (Recraft API; later Vectorizer.AI) go into Railway's Variables screen, never into chat.

## Next
- P0: Dockerfile, FastAPI app, the `pp_*.py` package + the true-up kit, `/health`, tests and a README. Done when Railway is green and `/health` answers over HTTPS.
- P1: rebuild / lockup / preflight / separate / export endpoints plus the golden tests (0759 RB cube, 0765 wordmark + contact block as goldens). Add the fidelity IoU score + the 0726/0745/0749/0769/0504/0773 regression set.
- P2: the File Clinic's regeneration calls the service instead of the Cowork worker.
