# Case studies from the 7 Oct consults: status

Owner: Austin. Chat: Cowork, 7 Oct 2026 (15:00–16:20 UTC).

## What shipped
- **Both drafts are built in Lovable** (BUILD only, `publishedAt: null`, preview-only). Builds green, validator zero errors, not in `/case-studies`, sitemap or llms.txt.
  - **CS-UNK-1 · UNKANIVALI (Jeremy Taylor, QR-2026-1295)** — commit `a8972144`, 11 credits. `/case-studies/unkanivali-trading-cards-clear-holographic-foil?preview=1`. Story: steering the 33-card rare off holo board to CMYK on white + **Chenhui L8-012 Clear Holo Stipple** over the light elements, optional **L2-004** second stamp. 7 decisions, 2 swaps (incl. real L2-004 vs L8-012 chip photos), 6 FAQs, 5 s shimmer clip (rehosted 0.63 MB H.264, no audio).
    - Also added a `video` section kind to case studies (`types.ts`, `CaseStudyDetail.tsx`, `caseStudyValidation.ts` host check for video src/poster, new `case-study-video.test.ts`) and one line in `src/data/case-studies/AGENTS.md`.
  - **CS-TRED-1 · TRED Foot & Ankle (Dr. Joanna Ayoub, QR-2026-1201)** — commit `c6cc58c0`, 6.1 credits. `/case-studies/tred-foot-ankle-pms-7700-soft-touch-matte-gold?preview=1`. 9 decisions, 2 composite swaps, 6 FAQs, blurred grid of her real Studio concepts. `industrySlug: healthcare` (exists in the inspiration filter, no portfolio industry page).
- Both render blocks went into `renders-2026-09.ts` (no October file exists).
- Renders: Higgsfield `nano_banana_pro` 2k, 25 stills incl. retries + 1 Kling 3.0 pro clip.
- Quote Autopilot inbox notes: `2aa4bf68` (1295, Austin's route C) and `57a3df72` (1201, spec locked; don't re-ask build/sets).
- Send log: `claude/command-center/lovable-send-log-2026-10-07-case-studies.md`.

## Ids that did not resolve (tags dropped, prose and spec chips keep them)
- Foils **L8-012** and **L2-004** exist only in the swatch catalogue (`chenhui_l8-012`, `chenhui_l2-004`), not in the `/foil` registry the validator uses → UNKANIVALI `foilIds: []`, no foil in its Studio recipe.
- **PANTONE 7700 C** is not among the 162 inks → TRED `inkIds: []`.
- Finish tags not in FINISH_TAGS: `foil`, `foil-matte-gold`, `edge-foil`, `spot-color`, `soft-touch`, `rounded-corners` (`rounded-corner` singular exists, not added). Resolved: UNK `foil-holographic`, `raised-spot-uv`; TRED `foil-gold`, `blind-deboss`, `deboss`, `edge-paint`, `duplex`.
- No 48pt soft-touch paper row.

## Pending
1. **Austin reviews in staging** (preview needs a logged-in Lovable session; the public preview URL returns 401). Then per study:
   - Consent from each client before setting `publishedAt`.
   - UNKANIVALI: OK to show The Creator's portrait; thickness (32/48 vs his 35/55 holders) still open; route C not yet re-quoted. Real MP4 playback only checked with a WebM stand-in in Lovable's test browser; check on a real browser.
   - TRED: keep or cut "What we'd do better"; OK to show her Studio concepts (contacts blurred); keep `industrySlug: healthcare`?
2. Optional follow-up job: add L8-012 / L2-004 to the `/foil` registry and PMS 7700 C to the ink library, then re-tag both studies (small data job; not sent).

## Next step
Austin opens both preview links in the Lovable editor and says publish / change. On a yes and client consent, set `publishedAt` and publish.
