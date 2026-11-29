# /cmyk page polish (Curated CMYK) · 00-status

Owner: Austin. Started 10 Oct 2026, Cowork (Austin chat). Lane: storefront.

## Decision (Austin, 10 Oct ~11:05 UTC)
- The kit card is now ONE 5 × 7 uncoated card printed both sides, `PP-CMYK-57` (file `Peppermint-BoxInsert-v3-CMYK-216xxx.pdf`). Side 1: K ramp + cool hues. Side 2: warm hues + house builds (K only, PP rich black 60/40/40/100, soft rich 40/30/30/100, PP coral 0/69/63/0). The 2023 four-card set is retired.
- The 2020 booklet may not be restocked: "The bigger book" stays, never offered or called in-kit.

## Shipped
- DB swatch recompute (live): 903 `ppc` rows via CRPC6/CRPC3. Rollback: `update colourants c set hex=b.hex, hex_uncoated=b.hex_uncoated from colourants_ppc_hex_backup_20261010 b where c.id=b.id`.
- CMYK-PAGE-1 live since the 05:57 UTC publish (old four-card images).
- New images (NB Pro, real card faces composited in, so every number is exact): hero job `a4fa9a2f`, flat lay `4928b631`, /samples kit shot `78674968` (with the real foil swatch card photo). Rejected `19a8b1e0`. ~8 credits.
- **CMYK-CARD-2 built ~13:30 UTC** (`umsg_01m4jrfmhkfjwr9vccbnkk63nv`, commit `ca32e826`, 6.8 credits, build green, unpublished): new hero + flat lay with real sizes (no layout shift), hero/paragraph/FAQ copy for the 5 × 7 card, /samples process-card image + "Browse every build →", 10 swatch-card photos renamed `foil-swatch-card-*`, new `supplier-name-firewall.test.ts` (4) + CMYK tests (7) pass. /cmyk has no OG image (none added). Old four-card photos deleted.
- Needs you `c71bd01f`: Q1/Q2 answered (payload `answered_in_chat`); Q3 (library reload) open, default no change, Mon 13 Oct 09:00 UTC.

## Findings
- FIREWALL (HIGH, still live after this job): 500 foil chip images `/foil-chips/chenhui-<code>-chip.jpg/.webp` (URLs from the foil catalog in the DB) and the `/foil/chenhui/*` page URLs + sitemap. Needs a DB rename + approved 301 map; belongs to the /foil lane (FOIL-LIB-2). The firewall test allowlists them as a ratchet (ceiling 500).
- PP-CMYK-57 file defects: 3 symbols print as empty boxes (non-embedded Helvetica, WinAnsi) and side 1's helper line runs off the margin. Fix before reprinting.
- Never write "Pantone" on the page.

## Pending / next
- Austin: preview /cmyk + /samples, then Publish (default: nothing publishes); Q3; card file fixes.
- /foil lane: the chenhui slug + chip rename (handoff posted in `claude/command-center/inbox/2026-10-10-cmyk-card-2.md`).
- After publish: live-check both pages and page source for "chenhui-house", then close.
