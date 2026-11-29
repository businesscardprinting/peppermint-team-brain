# Override · 18 Oct 2026 · Logo: one mark at a time (LOGO-SINGLE-MARK-1)

**Austin (18 Oct):** the new wordmark already has the swirl as the i-dot, so the swirl/asterisk icon must never sit next to it. "We don't need to show the icon twice."

## Rule
- Where the new wordmark shows, it shows **alone**. No asterisk/swirl icon in front of it, at any screen size.
- Where space is too tight for the wordmark (e.g. the Studio header below 1280px), the **icon alone** stands in for it. That behaviour stays.
- The icon on its own is fine as a glyph or avatar: the "Open Studio" button, the Studio assistant monogram, the chat launcher, the admin "Team" and vendor-portal headers (no wordmark there).
- Legacy `LOGO = 'legacy'` keeps the old icon + old wordmark lockup (the old wordmark has no swirl).

## Where this is enforced (site repo, commit b49319f)
- `src/components/studio/StudioLockup.tsx`: wordmark only at xl+, asterisk only below xl. Covers the Studio header, the Studio focus header and the admin Studio session card.
- `src/components/proofing/ProofAnatomy.tsx`: the proof mock on /proofing-approval and /file-requirements now uses the new wordmark alone.

## Still on the old raster lockup (not a double, phase 2 of the type system)
- Email headers and the production-plan PDF use `pp-logo-2025-dark(-2).png` (old icon + old wordmark). Swap to the new wordmark when emails/PDFs are rebranded.
