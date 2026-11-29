# Peppermint Type System: status (round 5, 18 Oct 2026)

Earlier rounds: Drive "brand__type-system__00-status (round 2, 2026-10-16).md" (1-_Ok4oSiMA2p0co34HXWhO3ovjWlQ9dV). Verdicts: `claude/agent-ops/override-2026-10-18-type-system.md`.

## Current decision (Austin, 18 Oct ~07:00)
- **Custom fonts are on hold for the live site.** They are not refined enough to release.
  - The live site keeps PP Kyoto, PP Air and PP Air Mono exactly as before.
  - The custom fonts remain in the repo behind `?type=peppermint`, for preview only.
- **Going live:**
  - the new vector wordmark, with the coral swirl i-dot, as a flat inline SVG on its own `LOGO` constant;
  - Peppermint Hand, in 3 handwritten-note spots.
- **Done:** TYPE-SYSTEM-3, commit aa204c81.
  - Lovable says it is safe to publish.
  - Cowork browser check ~07:35: the default is legacy, no Press/Grotesk/Spec load, the swirl sits over the i, and the wordmark is 160px.
  - **Ready for Austin's publish.**

## One mark at a time (Austin, 18 Oct ~10:30) · LOGO-SINGLE-MARK-1
- Austin saw the asterisk icon in front of the new wordmark in the Studio header ("showing the icon twice"). Rule: the new wordmark always shows alone; the icon alone stands in only where the wordmark is hidden (small screens). Rule file: `claude/agent-ops/override-2026-10-18-logo-single-mark.md`.
- Fixed by direct GitHub push, commit `b49319f` (no Lovable credits):
  - `StudioLockup`: wordmark | Studio at ≥1280px, asterisk | Studio below. Covers /studio, the Studio focus header and the admin Studio session card.
  - `ProofAnatomy` proof mock (/proofing-approval, /file-requirements): new wordmark alone instead of the old swirl + old wordmark.
- Full code audit: no other place puts the icon next to the new wordmark at any size.
- Still on the old raster lockup: emails and the production-plan PDF (phase 2).

## Shipped (work done)
- Mockup v0.3: https://claude.ai/artifact/BiLR2RhtRb9L6SvXnXwmzZ
- **Fonts v0.4**, 18 Oct, built by `fontlab/respace.py` on the v0.3 traced masters. Configs in `fontlab/cfg4/`; output in `fonts4/` and `web4/`.
  - v0.3 was off against Inter in four ways:
    - Grotesk stems were 0.23 × x-height (Inter: 0.16).
    - The n–n gap was 0.26 of the counter (Inter: 0.59).
    - Kerning was 99% negative.
    - Press sidebearings were about 5 units, and figures were 15% taller than the capitals.
  - v0.4 fixes:
    - thickness-aware thinning, with the vertical metrics restored;
    - optical respacing;
    - about 300 classic kerning pairs per face;
    - figures at cap height;
    - lighter capitals.
  - Results: Grotesk Regular stems 0.163 and Medium 0.198, both matching Inter.
  - Proofs: scratchpad `audit/`.
  - Austin's view: better, but still "not perfectly clean and refined", so the fonts are held back.
- **Glyphs package**, 18 Oct: `peppermint-type-v0.4-glyphs.zip`, sent to Austin in chat. Scratchpad `glyphs_pkg/`; converter `otf2ufo.py`.
  - Contents: all 8 styles as `.glyphs`, `.ufo` and `.otf`, plus a README for the designer.
  - Carries over: outlines, metrics, kerning as flat pairs, and the tnum/calt features.
  - The outlines carry about 4–5× the nodes of a hand-drawn font (Grotesk "a" is about 115 segments; Inter "a" is about 23).
  - The styles are not interpolation-compatible.
  - Recommendation: the designer redraws over these as a background layer rather than editing nodes.
- Hand v0.3: 98 KB, not hinted. It was built from business notebook pages only; the private pages were not sent anywhere.
- Wordmark v3 on the real logo vectors, flattened 18 Oct, because Lovable had dropped the `<g transform>`.
  - File: scratchpad `wordmark/peppermint-wordmark-flat.svg`.
- Lovable jobs:
  - TYPE-SYSTEM-1: commit a22c4265.
  - TYPE-SYSTEM-2: commit f6842a82.
  - TYPE-SYSTEM-3: commit aa204c81.
    - Legacy is the default and `LOGO = 'wordmark'`.
    - `HandNote` is used in 3 spots: the homepage founder signature, the About signature, and the payment-success thank-you line.
    - The hero gold #C9A46B is restored.
    - Font payload: about 225 KB for the PP fonts, plus 98 KB of Hand on pages with a note.
  - LOGO-SINGLE-MARK-1: commit b49319f (direct push).
- Swirl study: https://claude.ai/artifact/3TT7ZurgpcMNgmYS41Q8UE
  - Recommendation: keep A as the mark, C (the candy disc) for favicon and app icons, E (the seal) for packaging.
  - Default if Austin is silent: no change.
- Card fan study: https://claude.ai/artifact/HbGQgynZdBrQ1es2DiQy7i
  - Pick: the 7-card fan as a house seal; the swirl stays the mark.

## Pending
- **Austin:** publish (TYPE-SYSTEM-3 + LOGO-SINGLE-MARK-1 go out together). His other pending builds go out in the same publish.
- **Austin:** keep or veto each of the 3 Hand notes.
- **Admin shell wordmark:** not checked by Lovable (it can't sign in as staff). Check it after the publish.
- **Hand file size:** subset the Hand font to the characters it uses (target under 30 KB).
- **Austin:** swirl verdict and card fan verdict.
- **Font refinement** to the quality bar in the override. The Glyphs package is ready for it.
  - Priority styles: Press Light, Press Regular, Grotesk Regular and Grotesk Medium.
  - Options: an in-house designer, or brief an outside type studio.
- **Phase 2:** swap the old raster lockup in emails and the production-plan PDF for the new wordmark.

## Next
1. After the publish, check the live header (including the admin shell), the Studio header at 1440 / 1024 / 390 px, and the three Hand notes.
2. Subset the Hand font.
3. Write a type-designer brief, if Austin wants one.
4. Candy-disc icon set once the swirl verdict is in.
