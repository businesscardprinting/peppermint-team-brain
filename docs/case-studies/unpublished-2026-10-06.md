# Case studies unpublished, 2026-10-06 (Austin's request)

Austin asked to **unpublish, not delete**, these 8 studies. Done via SQL on `case_studies` (project 29d6005c…): `published_at` set to null. Rows, images and copy are untouched. Live check: the URLs return 404, and Lighthouse Tattoo (kept) still returns 200.

| Slug | Original published_at (restore value) |
|---|---|
| soul-rich-art-lavender-foil-black | 2026-08-26 |
| media-magic-gold-foil-navy-rounded | 2026-08-22 |
| touch-of-beauty-holographic-script | 2026-04-15 |
| tl-custom-cakes-die-cut-foil-sunset | 2026-02-05 |
| edler-family-farms-sweet-potato-die-cut | 2025-09-25 |
| the-raft-food-truck-die-cut | 2025-08-19 |
| strategic-tax-solutions-banknote-card | 2025-06-12 |
| lakes-family-dental-two-foils-on-black | 2025-06-16 |

- **Kept on purpose:** Lighthouse Tattoo. Austin was unsure about it but kept it because it may help with keywords.
- **To restore one:** `update case_studies set published_at='<date>' where slug='<slug>'`. Only do this when Austin explicitly says so.
- **Not done:** no 301 redirects. The pages now 404. If any of them had backlinks or rankings, consider a 301 to the matching product page (see the SEO cannibalisation map).
