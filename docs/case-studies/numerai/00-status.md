# Numerai case study · 00-status

Owner: Austin. Lane: case studies. Opened 16 Oct 2026, Cowork (Austin chat).

## Facts (from the job records, not the old page)
- Proofs: `8434_Numerai - Proof v1.pdf` (2019, Drive `1W4jsPOc1kXflmoMtBQIM5EKTPmZpqpQX`) and `209232_Proof_v001.pdf` (2025, Drive `1b3IuBA_zpyIv-_kBKD6h7fRcBPb8gNLI`). Print files in Drive folder `Numerai_209232` › Print_ready (`FRONT_BlackFoil`, `FRONT_WhitePigmentMask`, `Back_whitePigmentFoil`).
- Build: 2 × 3.5 in, 32pt uncoated black. Front: white pigment foil hexagon, then semi-gloss black foil glyph pattern stamped across the whole front, over the paper and over the white (Austin). Back: white pigment foil contacts.
- The old page was wrong on three counts: "spot gloss" (slug + cluster + FAQ), "48pt", and a "debossed foil layer". None are in the proofs.

## Shipped (16 Oct)
- **Copy + slug live (SQL 05:43 UTC)** on `case_studies` id `f6d0d648-46cd-46f6-b5a4-a8bee5375073`: slug `numerai-black-foil-glyph-pattern`; title, summary, constraint line, both decisions, why-it-works, spec items, FAQ (incl. "Is the shine spot UV? No" and "Can you stamp foil on foil? Yes"), techniques (deboss removed), Studio recipe, keywords, SEO title/description, cluster `story:fintech-black-foil-pattern`. Display title kept ("A pattern you see only at an angle"; true for black foil on black).
  - Rollback: `case_studies_backup_20261016_numerai` holds the full old row (`update case_studies c set <cols> from case_studies_backup_20261016_numerai b where c.id=b.id`).
- **301 live (Cloudflare 05:43 UTC):** `pp_legacy_redirects` list `4048ec916a22441582687c37e815d86a`, items `6e7bcf1d489a4bb9951641875f5c6870` (no slash) and `edc8c67ec1fb4c879d28ae07e4b38a2c` (trailing slash) → new URL, query kept. Verified: old URL 301 → new, new URL 200. Rollback: DELETE those two item ids from the list.
- **New hero (NB Pro, 2 variants, 4 credits):** edit of the old hero with solid semi-gloss black glyphs over the white hexagon. Picked `6fd0f44f-10c0-48d1-a1db-9ee2cc9acdfd` (glyph shapes match the pattern outside); rejected `13dd93fd…` (invented flame-shaped glyphs). No real photo of a good run exists in Drive (only proofs and print files).
- **CS-NUMERAI-1 sent 05:46 UTC** (`umsg_01m51ktc47fwf9h2zkfh4stfjv`, queued behind REV-FIX-2 + REV-B1): rehost hero, update hero/og fields (live on save), purge old slug from code, app-level 301 backup incl. locale prefixes.
- Rule encoded: curation_knowledge `555ff0c4`, `7905b3a7`; feedback_events `20efacd2`; standing-overrides block via inbox `claude/command-center/inbox/2026-10-16-numerai-case-study-spec-fix.md`.

## Pending
- CS-NUMERAI-1 result: confirm new `hero_image` on the row and og:image on the live page. Until it runs, the page still shows the old (faded-glyph) hero.
- Austin publish: only for the code part (old-slug purge, app-level 301, sitemap/llms.txt). The Cloudflare 301 already covers English.
- Open: the foil chip links Black **162-9** (catalogued as metallic gloss black). Austin calls it semi-gloss. If 162-9 isn't the semi-gloss black we used, swap `foil_ids` to the right code. Default if silent: leave the chip.

## Next
- After CS-NUMERAI-1: live-check the hero, og:image and `/de/…` locale URL.
