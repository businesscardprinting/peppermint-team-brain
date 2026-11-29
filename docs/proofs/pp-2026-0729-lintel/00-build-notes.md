# PP-2026-0729 (QR-2026-1191) — Lintel Partners, Phillip Williams, MD: vector build

## Status 2026-10-06 ~00:00 UTC (Cowork expedite): PROOF v1 + PLATES v01 SENT
- `proof.upload` cmd `52aa2a8b` (actor `cowork:expedite`) → proof `c7bbaafe`, review `0b78ee5c` (due 23:52 UTC 6 Oct), customer message `120bf24e` to Bonnie (apology + how to approve + 15% next-order thank-you).
- Build script: `build_v01.py` (fontTools + uharfbuzz + skia-pathops; Source Serif 4 **SmText** Semibold, Inter 4.0 Bold/Regular). Helper notes: `pdfs_proof_preflight_v01.py`.
- Plates v01 (on the order, storage `messages/order-7eeaca1d-…/agent-17912441*`): `PP-2026-0729_F_1_LP-OXBLOOD_v01`, `F_2_LP-INK`, `B_1_LP-BRONZE`, `B_2_LP-INK` (K100 PDF + SVG each), `FRONT_spot_v01.pdf` / `BACK_spot_v01.pdf` (named Separation inks), `FRONT_master_v01.svg` / `BACK_master_v01.svg` (named layers).
- **Next:** on Bonnie's approval → Hank Team same run (letterpress, playbook §8; standing overrides 2026-10-06 ~01:05): assignment + `sync_vendor_assignment_header` + production message with plates v01 + info@ email to Hank (cc Francis). Pantone refs below are approximate; Austin's post-payment colour step may swap the ref (ink is mixed to the brand hex either way).

### v01 changes vs the 2026-09-30 build (Tom's + Aurora's 10-05 reviews, House Spec v1 §3)
| Item | Sep-30 | v01 | Why |
|---|---|---|---|
| Back email/web | 7.5 pt, baseline 44.3 (p descender 0.64 mm past margin) | 8.5 pt, descenders end exactly at 44.2 (6.6 mm) | Tom; i-dots/full stops now 0.36 mm (≥ 0.35 dot floor) |
| MANAGING PARTNER | 6.5 pt +181, 0.1 mm past margin | 7.0 pt +181, bottom exactly on margin | Tom; House Spec §3 type ≥ 7 pt |
| Pillars | 7.8 pt +70 | 7.0 pt +149, same 55.7 mm measure | closer to the quote preview the client saw (~6.3 pt wide-tracked); holds 7 pt floor |
| Name | 13.9 pt, baseline 40.7 | 14.2 pt (SmText fitted to the same 48.6 mm), raised 0.50 mm | keep Ink ≥ 1 mm from Oxblood title (1.03 mm) |
| Colour | RGB fills | named spots PANTONE 490 U (Oxblood) / Black 4 U (Ink) / 7505 U (Bronze), mixed to hex | Aurora P-12 |
| Type verification | outlined, no table | type table on the proof's production key page | Aurora P-14 |

Preflight v01: all ink 6.6 mm from trim (4 plates); ink-to-ink front 1.03 / back 2.61 mm; rule 0.25 mm; no raster, no live text; PDF plates = SVG plates (edge-only diff at 1200 dpi). M/A/V crotches in 7 pt Inter caps narrow to a point (inherent): kiss-to-medium impression on type, deepest on the L square.

---

## Original notes (2026-09-30 build)

## Source and standard
- **Layout:** the quote preview for QR-2026-1191.
- **Brand standard:** LP-BS-2026-01, the client's attachment. It allows Source Serif 4 600 and Inter only, sets an exact palette, and says "never substitute".
- **How it was built:** in code, with the real brand fonts, and every glyph outlined. It was not redrawn in Recraft: an image model would redraw the letters, and the standard forbids any substitute face.
- **Format:** trim 88.9 × 50.8 mm (3.5 × 2 in), square corners, no bleed elements. Margins are 6.6 mm all round.

## Inks (spot colour, letterpress deboss)
| Plate | Hex | Front | Back |
|---|---|---|---|
| OXBLOOD | #5C1F1F | the L square mark (white L knocked out), MANAGING PARTNER | none |
| INK | #2B2420 | LINTEL PARTNERS, Phillip Williams, MD | the three pillars, email, web |
| BRONZE | #8C6D3F | none | the I II III numerals, the rule |

The stock is Ivory #F7F3EA eggshell, duplexed to 32pt; it is not printed.

## Type as set (Sep-30; superseded by the v01 table above)
| Element | Face | Size | Tracking |
|---|---|---|---|
| LINTEL PARTNERS | Inter 700 | 8.7 pt | +181 |
| Phillip Williams, MD | Source Serif 4 600 | 13.9 pt | 0 |
| MANAGING PARTNER | Inter 700 | 6.5 pt | +181 |
| I / II / III | Source Serif 4 600 | 9.6 pt | 0 |
| Pillars | Inter 700 | 7.8 pt | +70 (shared by all three) |
| Email, web | Inter 400 | 7.5 pt | 0 |
| Rule | — | 0.25 mm (0.7 pt) | full measure |

## Files (Sep-30, archived to Drive per ARCHIVE-INDEX)
- `lintel_front_print.svg`, `lintel_back_print.svg`, previews, `plate_<side>_<ink>.svg`, `build.py` (needs `pp_lockup` and `pp_clean`).
