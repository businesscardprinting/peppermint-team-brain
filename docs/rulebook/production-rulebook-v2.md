# Production Rulebook v2

**Print Peppermint · draft 2026-09-30 · for Austin's review.** This rulebook drives Gus (the customer-facing art director) and the deterministic feasibility engine. It consolidates House Spec v1, the locked production laws in memory, the 37 live `sn_feasibility_rules`, the QC, art-director, creative-direction, quote-builder, visual-pitch and identity-mark skills, the prepress training manual, case-study lessons, and 35 expert and supplier sources. The machine-readable twin is `claude/rulebook/production-rulebook-v2.json`.

**90 rules:** BLOCK 2 · FIX 44 · CONFIRM 19 · STEER 16 · INFO 9. **10 conflicts need Austin** (section 6).

> **House Spec v2 line weights (Austin, 2026-10-08) supersede every 0.6 mm figure that used to be here.** Production partner: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results." Foil and letterpress lines: target 0.15 mm (0.43 pt), floor 0.1 mm (0.28 pt). Gaps/counters/reversed lines inside foil or letterpress: target 0.25 mm, floor 0.15 mm (draft, pending partner confirmation). Raised foil / raised UV: target 0.3 mm, floor 0.17 mm (precedent PP-2026-0048). Below a floor = PAY-ATTENTION flag + precedent check; never a block, never a customer warning on the number alone. Flat spot UV, emboss/deboss, type sizes and QR rules unchanged. Rules PR2-FOIL-01, PR2-FOIL-02, PR2-RAISED-01, PR2-LP-02, principles 3 and 7, guardrail 14 and conflicts C-01/C-24 are updated below. Before redrawing or simplifying any customer mark, follow `claude/policies/art-fidelity-and-distillation.md` (2026-10-08): preserve the signature element, change only what the press can't hold, show any visible change side by side.

House knowledge outranks the web when it comes from real jobs. Web numbers appear as context and in `sources`, never as customer-facing specs.

## 1. Balance principles

The founder's view: block only what is physically impossible or reliably fails. Everything else becomes a default fix, a 'we'll confirm', or a taste steer.

1. **BLOCK is rare.** Only two rules in v2 are BLOCK (paper processes on metal, impression on plastic). Everything else ends in a default fix, a 'we'll confirm', or a taste steer. If the engine is about to refuse, it must first look for the production-safe variant.
2. **Prefer the production-safe variant over refusing.** Every FIX rule carries a `default_fix`. Gus applies it, renders the fixed version, and says so in one line. The customer never has to solve the problem.
3. **One line, with the physical reason.** Customer copy is one plain sentence: what we did and why, in physics, not policy ('gaps narrower than about 0.15 mm fill in when the foil is pressed'). No rule IDs, vendor names, prices or margins.
4. **Never more than one warning per message.** If several rules fire, Gus applies all FIXes silently except the one with the biggest visible change, which gets the single line. Remaining notes go into the proof note or the spec sheet. Priority: BLOCK > FIX that changes the look > CONFIRM > STEER > INFO.
5. **CONFIRM means sell it and flag it.** CONFIRM never stops checkout or the quote. It adds an internal flag (`confirm_with`) and, at most, a short 'our press team will confirm' line. Production verifies before the die is made.
6. **STEER is a suggestion, never a gate.** A STEER is offered once. If the customer keeps their choice, it is honored and not repeated. PR2-LAW-01 (a customer's 'no' is absolute) outranks every STEER.
7. **House numbers come from what our presses actually hold.** v2 (8 Oct): foil and letterpress lines target 0.15 mm, floor 0.1 mm, per our production partner. The old 0.6 mm 'conservative' number was wrong and made us bloat customer art. Line minimums are guidelines: a shipped precedent wins, and below-floor detail is a PAY-ATTENTION flag for the plate/die maker, not a refusal. Web minimums are context, never customer-facing specs.
8. **Honest renders.** What Gus shows must be buildable. Render guardrails (below) apply to every image, even when the rule tier is only STEER.
9. **Unknown is CONFIRM, not BLOCK.** A pairing with no rule falls to PR2-SUB-06 (catch-all CONFIRM), not to a refusal.

### Tiers

| Tier | Engine behavior | Customer sees |
|---|---|---|
| BLOCK | Never render, never sell as asked; offer the alternative in the same message | One line: why, plus the alternative |
| FIX | Apply `default_fix` automatically | One line: what changed and the physical reason |
| CONFIRM | Sell it; add an internal flag (`confirm_with`) | At most: 'our press team will confirm this' |
| STEER | Suggest once, never force; honor the customer's choice | One optional suggestion |
| INFO | Teaching note | Nothing, unless asked |

`locked` = house law. `never_sell_as_requested` = the combination as asked is never produced or rendered; the engine applies the default fix instead.

## 2. Render guardrails

What the image model must never show, because we can't build it. These apply to every render, whatever the tier.

1. **No foil gradients.** Foil is one flat metal or pigment tone per die. Never show foil shading from gold to copper, ombre foil, or photographic detail inside foil. (PR2-GEN-01)
2. **Metallic ink is not foil.** PMS 871/877 ink renders as a soft satin shimmer, never mirror reflections or specular glints. (PR2-FOIL-14)
3. **Foil must look pressed, not printed on top.** Hot foil on uncoated/cotton shows a slight bite; raised digital foil sits 50-200 microns proud with a rounded shoulder. Don't show either as a thick 3D slab.
4. **No foil or paint on the edge of rounded or shaped cards unless confirmed.** Edge foil/gilding: square corners only. Edge paint on rounded corners: only after PR2-EDGE-03 is confirmed. Never show edge color following notches, windows or internal cuts. (PR2-EDGE-02/03/04)
5. **No paint on metal cut edges.** Metal cards show bare steel cut edges; color appears as a rim on the face. (PR2-EDGE-10)
6. **Emboss depth within the caliper.** Render emboss/deboss at 0.3-1.0 mm on 32pt; judge 10-15% shallower than instinct. Never show relief taller than the card is thick or sharp sculpted undercuts. (PR2-IMP-06)
7. **Single-ply emboss has a mirror on the back.** If the back of a single-ply embossed card is shown, it carries the reversed impression; show a clean back only for duplex. (PR2-IMP-03)
8. **No emboss or letterpress on soft-touch, laminate, plastic or metal.** Soft-touch/laminated cards are flat except for raised UV/raised foil; plastic has no impression; metal shows etch/engrave, not bite. (PR2-IMP-01, PR2-PLAS-01, PR2-METAL-01)
9. **No spot UV gloss on cotton or uncoated.** Gloss accents on cotton render as clear foil (flat, satin-gloss, slight bite), not a thick glossy coating. (PR2-UV-01)
10. **Impossible layering.** No foil on top of printed ink, no foil on top of spot UV, no two foils stacked, no raised UV on top of hot foil, no letterpress ink on top of foil. (PR2-FOIL-05/06/10, PR2-RAISED-03)
11. **Light-on-dark is foil.** White or pale color on black/dark uncoated stock renders as opaque pigment foil with a slight bite, never as flat white ink on specialty paper. (PR2-FOIL-13, PR2-LP-04)
12. **Dark foil on dark stock is a sheen.** Black foil on black stock shows as a gloss/tone shift visible only at an angle, not as high-contrast type. (PR2-FOIL-08)
13. **Foils we don't stock.** No glitter foil, no translucent/tinted see-through foils, no multi-color holographic patterns, no custom-pattern holograms unless explicitly quoted. Holographic = standard rainbow roll, best on smooth stock. Raised foil: gold, silver or holographic only, one per design.
14. **Hairlines honest.** Render foil and letterpress lines as fine as the art draws them down to 0.1 mm at printed size (hairlines at or above 0.1 mm hold in foil); raised lines down to 0.17 mm; emboss/deboss per PR2-IMP-02. Don't thicken or simplify a customer's mark in a render to 'make it foil-safe'; finer-than-floor detail is shown as drawn and flagged for production.
15. **QR and small text.** QR codes are real, scannable, flat dark ink on a light ground with quiet zone; never foil, embossed or glossy. Small text and contact details are composited real type; never let the model draw them; never let it draw Arabic or other RTL scripts. (PR2-CODE-01..04)
16. **Show construction truthfully.** Duplex/triplex shows a fine seam or colored core stripe on every edge; white paper printed dark shows a white core edge unless edge-painted or dyed-through. (PR2-CON-01, PR2-EDGE-09)
17. **Label simulations.** Every rendered finish is a production simulation and is captioned as such on public pages.

## 3. Vendor profiles

| Profile | Who | Dies | Tolerances | Notes |
|---|---|---|---|---|
| `china_trade` | Hank (paper specialty) and plastic/metal/NFC makers (CLF, shortlist) | magnesium/zinc by default (fast, cheap, melt-and-reuse); copper on request; brass for sculpted and combination dies | foil to print +/-0.5 mm, foil to foil +/-0.25 mm, cutting +/-0.8 mm | Claude's specialty estimates run 2-3x hot vs Hank actuals; never tell customers production is in China unless asked. |
| `us_trade_line` | Quick Ship menu (4over; never named to customers) | n/a (digital foil/raised lines, fixed menu) | cutting up to 1/16 in (1.6 mm) | Fixed combinations only (PR2-QS-01, PR2-CON-02). White core edges on dark print. |
| `boutique_local` | US/EU letterpress and foil studios (Boxcar-class), hand edge gilders | copper or photopolymer; brass for sculpt | tight; cutting ~+/-0.8 mm | Publishes 0.25 pt lines (≈ our v2 0.1 mm floor), 8 pt foil type, 12 pt LP reverse and stricter coverage caps (foil solids <= 6 in^2). House numbers still apply to our files. |

A rule's `vendor_profile` is `same` unless the value differs by profile, in which case each profile's value is listed.

## 4. Rules

### 4.1 Index

| ID | Rule | Tier | Law | Maps to |
|---|---|---|---|---|
| PR2-LAW-01 | A customer's free-text 'no' is absolute | INFO | yes | H01 (kept) |
| PR2-LAW-02 | A customer hex binds to the nearest Pantone | FIX | yes | H02 (kept) |
| PR2-LAW-03 | The customer's own name, domain and contact block are never foreign copy | INFO | yes | H04 (kept) |
| PR2-FOIL-01 | Foil lines: design to 0.15 mm, floor 0.1 mm (v2) | CONFIRM | yes | R04 (changed) |
| PR2-FOIL-02 | Gaps inside foil: design to 0.25 mm, floor 0.15 mm (v2 draft) | CONFIRM | yes | R04 (new (split from R04)) |
| PR2-FOIL-03 | Foil type sizes | FIX |  | — (new) |
| PR2-FOIL-04 | Small type in black or dark pigment foil | FIX |  | R24 (kept) |
| PR2-FOIL-05 | Foil lands on bare stock, never on ink | FIX | yes | R03 (changed) |
| PR2-FOIL-06 | Two foils sit side by side, never stacked | FIX |  | R05 (kept) |
| PR2-FOIL-07 | Foil near the trim: 3 mm in, or bleed 3 mm | FIX |  | — (new) |
| PR2-FOIL-08 | Dark foil on dark stock reads as a sheen | STEER |  | R07 (changed (fail -> STEER)) |
| PR2-FOIL-09 | Large solid foil areas | CONFIRM |  | — (new) |
| PR2-FOIL-10 | Foil on laminates, coatings and varnish | FIX |  | — (new) |
| PR2-FOIL-11 | Holographic foil wants smooth stock | STEER |  | — (new) |
| PR2-FOIL-12 | Foil on both sides of a single ply | CONFIRM |  | — (new) |
| PR2-FOIL-13 | Opaque white or light color on dark stock is pigment foil | FIX |  | R28 (kept) |
| PR2-FOIL-14 | Metallic ink is not foil | STEER |  | — (new) |
| PR2-GEN-01 | Gradients, tones and photos become one solid shape | FIX |  | R21 (changed) |
| PR2-RAISED-01 | Raised foil and raised UV minimums | CONFIRM | yes | — (new) |
| PR2-RAISED-02 | Raised foil: gold, silver or holographic, one color per design | FIX |  | — (new) |
| PR2-RAISED-03 | Raised digital and flat hot foil are separate passes | CONFIRM |  | R06 (changed) |
| PR2-RAISED-04 | Raised finishes need a coated or laminated ground | FIX |  | — (new) |
| PR2-RAISED-05 | Keep raised coverage modest | STEER |  | — (new) |
| PR2-RAISED-06 | House steer toward hot foil + impression | STEER |  | — (new) |
| PR2-UV-01 | No spot UV on uncoated or cotton | FIX | yes | R02 (changed (fail -> FIX clear foil)) |
| PR2-UV-02 | Flat spot UV minimums | FIX |  | — (new) |
| PR2-UV-03 | Spot UV registration and edge clearance | FIX |  | — (new) |
| PR2-LP-01 | Letterpress needs a soft uncoated sheet | FIX |  | R13 (kept) |
| PR2-LP-02 | Letterpress line, dot and type minimums | FIX |  | — (new) |
| PR2-LP-03 | Letterpress floods on cotton mottle | STEER |  | R10 (changed (fail -> STEER)) |
| PR2-LP-04 | No light ink on dark stock | FIX |  | R22 (changed (split)) |
| PR2-LP-05 | No white ink on uncoated cotton | FIX |  | — (new) |
| PR2-LP-06 | Letterpress color to color | FIX |  | — (new) |
| PR2-LP-07 | Letterpress colors and short runs | INFO |  | R31 (kept) |
| PR2-LP-08 | Deep impression shows on the back of a single sheet | CONFIRM |  | — (new) |
| PR2-IMP-01 | No emboss or deboss on laminate or soft-touch | FIX | yes | R01 (kept) |
| PR2-IMP-02 | Emboss and deboss minimums | FIX |  | — (new) |
| PR2-IMP-03 | Emboss caliper and the reverse side | STEER |  | R25 (changed (conditional -> STEER)) |
| PR2-IMP-04 | Impressions on both faces of one sheet need duplex | FIX |  | — (new) |
| PR2-IMP-05 | Blind deboss on dark or pearlescent stock barely reads | STEER |  | R09 (changed (fail -> STEER)) |
| PR2-IMP-06 | Depth stays within what the sheet can take | FIX |  | — (new) |
| PR2-IMP-07 | Foil in register with an emboss uses one combination die | INFO |  | — (new) |
| PR2-IMP-08 | Multi-level and sculpted dies | CONFIRM |  | — (new) |
| PR2-IMP-09 | Die metal matches the run | INFO |  | — (new) |
| PR2-CON-01 | Duplex is the standard isolation fix | INFO |  | — (new) |
| PR2-CON-02 | Quick Ship triplex stays print-only | FIX |  | R18 (kept) |
| PR2-CON-03 | Caliper tiers and the two kinds of 'point' | INFO |  | — (new) |
| PR2-EDGE-01 | Edge paint has no caliper minimum | STEER | yes | H03 (kept (absorbs R15 retirement)) |
| PR2-EDGE-02 | Edges can't follow internal cuts or tight contours | FIX |  | R14 (kept) |
| PR2-EDGE-03 | Edge paint with rounded corners | CONFIRM |  | — (new) |
| PR2-EDGE-04 | Edge foil and gilding need square corners | FIX | yes | R08 (kept) |
| PR2-EDGE-05 | Edge foil wants thick, square, sealed stock | STEER |  | — (new) |
| PR2-EDGE-06 | Edge foil on cotton | CONFIRM |  | R17 (kept) |
| PR2-EDGE-07 | Edge paint on laminated stock | INFO |  | R16 (changed (conditional -> INFO, pending Austin)) |
| PR2-EDGE-08 | Keep foil and critical art 3 mm off a painted or foiled edge | FIX |  | — (new) |
| PR2-EDGE-09 | White core shows on the edge of printed dark cards | STEER |  | — (new) |
| PR2-EDGE-10 | Paint won't hold on metal cut edges | FIX |  | — (new) |
| PR2-SUB-01 | No CMYK on dark dyed-through stock | FIX |  | R22 (changed (split)) |
| PR2-SUB-02 | CMYK on colored stock and on cotton | STEER |  | — (new) |
| PR2-SUB-03 | Heavy ink on uncoated prints soft | STEER |  | R23 (changed (conditional -> STEER)) |
| PR2-SUB-04 | Pantone book follows the stock | FIX |  | — (new) |
| PR2-SUB-05 | Rich black, TAC and tints | FIX |  | — (new) |
| PR2-SUB-06 | Material and process compatibility (catch-all) | CONFIRM |  | R00 (changed (fail -> CONFIRM catch-all)) |
| PR2-CUT-01 | Shapes larger than 5 x 7 in need their own die quote | CONFIRM | yes | R29 (kept) |
| PR2-CUT-02 | Die line geometry | FIX |  | — (new) |
| PR2-CUT-03 | Cutting drift and borders near trim | STEER |  | R30 (changed) |
| PR2-CUT-04 | Bleed and safety | FIX |  | — (new) |
| PR2-CUT-05 | Laser cut minimums and intent | FIX |  | — (new) |
| PR2-CUT-06 | Corner radius defaults | INFO |  | — (new) |
| PR2-CODE-01 | QR codes always print in ink | FIX | yes | R11 (kept) |
| PR2-CODE-02 | QR size and quiet zone | FIX |  | — (new) |
| PR2-CODE-03 | Small and detailed text is typeset, never rendered | FIX | yes | R12 (kept) |
| PR2-CODE-04 | Arabic and other RTL scripts are never drawn by AI | FIX |  | — (new) |
| PR2-METAL-01 | Metal takes laser, etch, color fill and UV print | BLOCK | yes | R19 (kept (tier BLOCK)) |
| PR2-METAL-02 | Metal detail limits | FIX |  | R20 (changed (params added)) |
| PR2-METAL-03 | NFC in metal needs a path for the signal | FIX |  | — (new) |
| PR2-METAL-04 | Mirror metal and QR/contact contrast | STEER |  | — (new) |
| PR2-PLAS-01 | No impression on plastic | BLOCK | yes | — (new) |
| PR2-PLAS-02 | Foil on plastic is direct hot foil, confirmed with the maker | CONFIRM |  | R32 (changed) |
| PR2-PLAS-03 | Frosted and clear plastic need a white flood for opaque color | CONFIRM |  | — (new) |
| PR2-PKG-01 | Black foil with emboss on packaging board: keep it shallow | CONFIRM |  | R26 (kept) |
| PR2-PKG-02 | Keep finishes off scores, folds and glue flaps | FIX |  | — (new) |
| PR2-WED-02 | Envelopes: limited print areas, no bleeds | CONFIRM |  | — (new) |
| PR2-WED-03 | Variable foil (guest names, per-person cards) | CONFIRM |  | — (new) |
| PR2-FILE-01 | Finish artwork is vector, one swatch per operation | FIX |  | — (new) |
| PR2-FILE-02 | An AI render is a picture, not a print file | FIX |  | — (new) |
| PR2-COMBO-01 | More than two finishes on one side | CONFIRM |  | R27 (kept) |
| PR2-COMBO-02 | Restraint beats a pile-on | STEER |  | — (new) |
| PR2-COMBO-03 | Thermography | CONFIRM |  | — (new) |
| PR2-QS-01 | Quick Ship (US trade line) menu limits | FIX |  | — (new) |

### 4.2 House laws

#### PR2-LAW-01 · A customer's free-text 'no' is absolute

**INFO** · house law · confidence: house-verified

- **Applies to:** all products, all finishes
- **Customer line:** "You said no to this, so it stays out, even where we'd normally suggest it."
- **Internal:** Engine precedence rule. A customer's explicit exclusion outranks every STEER and every house default. It can only be overridden by a BLOCK (physically impossible), and then Gus explains and offers alternatives; he never re-adds the excluded element.
- **Sources:** `sn_rule:H01`, `memory`

#### PR2-LAW-02 · A customer hex binds to the nearest Pantone

**FIX** · house law · confidence: house-verified · default fix: `nearest_pms_and_name_shift`

- **Applies to:** any spot ink, foil color request, edge paint color
- **Customer line:** "We match your hex to the nearest Pantone and tell you how far it moved, because presses mix Pantone inks, not screen colors."
- **Internal:** Treat a stated hex like a picked palette swatch. Use the U book for uncoated/cotton and the C book for coated. State the delta in one line (e.g. 'slightly warmer'). For foil, map to the nearest house foil and say so.
- **Params:** `{"pantone_book_uncoated": "U", "pantone_book_coated": "C"}`
- **Sources:** `sn_rule:H02`, `house-spec`

#### PR2-LAW-03 · The customer's own name, domain and contact block are never foreign copy

**INFO** · house law · confidence: house-verified

- **Applies to:** content QC, Gate 1
- **Customer line:** "Your own details are yours to use anywhere on the piece."
- **Internal:** Prevents the third-party-copy guard from flagging the customer's own brand. Third-party marks and other customers' details still flag (Gate 1).
- **Sources:** `sn_rule:H04`, `skill:print-peppermint-qc`

### 4.3 Hot foil

#### PR2-FOIL-01 · Foil lines: design to 0.15 mm, floor 0.1 mm (House Spec v2)

**CONFIRM** · house law · confidence: house-verified (production partner, 2026-10-08) · default fix: `none_flag_below_floor`

- **Applies to:** hot foil (flat), all stocks. Raised foil and raised UV follow PR2-RAISED-01.
- **Customer line:** "Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep gaps inside foil at about 0.25 mm (0.7 pt) so they don't fill in."
- **Internal:** v2 (Austin, 8 Oct 2026, on Hank: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results"). Target 0.15 mm (0.43 pt / 0.006 in); floor 0.1 mm (0.28 pt / 0.004 in). At or above the floor: build as drawn, no customer note. Below the floor: PAY-ATTENTION flag in the production key + precedent check; never a block and never a customer warning on the number alone. Do not auto-thicken customer art; follow `claude/policies/art-fidelity-and-distillation.md` (preserve the signature element, change only what the press can't hold, show any visible change side by side). Hairlines at or above 0.1 mm hold in foil, so "move hairlines to ink" is no longer a default. Tapering tips and inside notches are warnings, not failures (pp_preflight). The retired v1 number (0.6 mm / 1.7 pt) bloated and simplified customer marks.
- **Params:** `{"target_line_mm": 0.15, "target_line_pt": 0.43, "min_line_mm": 0.1, "min_line_pt": 0.28, "below_floor": "PAY-ATTENTION flag + precedent check", "superseded": {"min_line_mm": 0.6, "min_line_pt": 1.7, "preflight_warn_mm": 0.75}}`
- **By vendor:** china_trade: 0.1 mm floor, 0.15 mm usual (partner statement, 8 Oct); us_trade_line: flat foil menu product, same numbers until the trade line states otherwise; boutique_local: copper/photopolymer shops publish ~0.25 pt (≈0.09 mm), consistent with v2
- **Sources:** `house-spec (v2 block)`, `hank-2026-10-08`, `memory`, `sn_rule:R04`, `skill:peppermint-art-director`, [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.suttle-straus.com](https://www.suttle-straus.com/blog/how-to-design-print-materials-for-foil-stamping), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [www.printswell.com](https://www.printswell.com/hubfs/Foil%20Setup%20Guide%202025.pdf), [heyijiapack.com](https://heyijiapack.com/news/read-18810.html)

#### PR2-FOIL-02 · Gaps inside foil: design to 0.25 mm, floor 0.15 mm (v2 draft)

**CONFIRM** · house law · confidence: draft, pending production partner confirmation (asked 8 Oct) · default fix: `none_flag_below_floor`

- **Applies to:** gaps, counters, knockouts and reversed lines inside hot foil (and inside letterpress solids; see PR2-LP-02 for reversed letterpress lines). Raised foil and raised UV follow PR2-RAISED-01.
- **Customer line:** "Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep gaps inside foil at about 0.25 mm (0.7 pt) so they don't fill in."
- **Internal:** Target 0.25 mm (0.71 pt / 0.010 in); floor 0.15 mm (0.43 pt / 0.006 in), DRAFT until Hank confirms. Below the floor: PAY-ATTENTION flag + precedent check, never a block. If a gap must open, open only that gap and keep the mark's character (art-fidelity policy); for type, prefer weight/size over local patching. On heavy stock (48pt+), boutique/FSEA practice is gap >= half the caliper; flag CONFIRM when a 64pt build has gaps under 0.8 mm.
- **Params:** `{"target_gap_mm": 0.25, "target_gap_pt": 0.71, "min_gap_mm": 0.15, "min_gap_pt": 0.43, "status": "draft_pending_partner", "thick_stock_gap_rule": "gap >= 0.5 x caliper when caliper >= 48pt (advisory)", "superseded": {"min_gap_mm": 0.6}}`
- **Sources:** `house-spec (v2 block)`, `skill:peppermint-art-director`, [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf)

#### PR2-FOIL-03 · Foil type sizes

**FIX** · confidence: house-verified · default fix: `size_up_or_move_to_ink`

- **Applies to:** hot foil type
- **Customer line:** "Small foil type fills in, so we set foil text at 7 pt or larger (10 pt when it's knocked out of a foil panel) and put anything smaller in ink."
- **Internal:** 7 pt positive minimum, 8 pt recommended, low-contrast faces. 10 pt reversed, medium or bold. 12 pt for Didone/high-contrast serifs. Default fix: size up if the layout allows; otherwise move the small line (e.g. address) to ink or letterpress and keep foil for name/mark.
- **Params:** `{"positive_min_pt": 7, "positive_recommended_pt": 8, "reversed_min_pt": 10, "high_contrast_serif_min_pt": 12}`
- **By vendor:** china_trade: same; us_trade_line: 8 pt safer on 18pt silk digital-foil line; boutique_local: Boxcar: 8 pt most fonts, 10 pt reverse
- **Sources:** `house-spec`, [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [riseandshinepaper.com](https://riseandshinepaper.com/how-we-print/foil-stamping/)

#### PR2-FOIL-04 · Small type in black or dark pigment foil

**FIX** · confidence: needs-Austin · default fix: `move_small_type_to_ink`

- **Applies to:** black/dark pigment foil, type
- **Customer line:** "Black foil closes up the insides of small letters, so small text goes in black ink and the foil stays on the larger elements."
- **Internal:** Keep R24's provisional cap-height threshold. Applies only to dark pigment foils (Chenhui PY96M etc.); metallic foils follow PR2-FOIL-03.
- **Params:** `{"min_cap_height_mm": 2.5, "provisional": true}`
- **Sources:** `sn_rule:R24`, `sn_finish_kb:foil.pigment`

#### PR2-FOIL-05 · Foil lands on bare stock, never on ink

**FIX** · house law, never sold as requested · confidence: house-verified · default fix: `knock_out_ink_1mm_gap`

- **Applies to:** hot foil + letterpress, offset, digital, white ink
- **Customer line:** "Foil won't bond on top of ink, so we knock the ink out underneath the foil and leave a clean gap between them."
- **Internal:** House law: foil can't land on letterpress ink. Default: knock out ink under foil and design a 1 mm gap. If the design needs foil to touch ink (a foil outline around a printed field), CONFIRM with Hank: butt or 0.1-0.3 mm kiss fit, never a wide overlap. FSEA also warns against wax/silicone inks and wet ink under foil.
- **Params:** `{"default_gap_mm": 1.0, "contact_option": "butt / kiss fit, production confirms"}`
- **Sources:** `memory`, `house-spec`, `sn_rule:R03`, [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [corkindustries.com](https://corkindustries.com/uv-inks-coatings-offer-advantages-when-foil-stamping/)

#### PR2-FOIL-06 · Two foils sit side by side, never stacked

**FIX** · confidence: house-verified · default fix: `trap_0.3_or_separate_1mm`

- **Applies to:** multi-foil designs
- **Customer line:** "Two foils can't be stacked, so where they meet one overlaps the other by a hair (0.3 mm) and elsewhere they sit at least 1 mm apart."
- **Internal:** Larger or background foil stamps first; the detail foil overlaps it 0.3 mm on shared edges only (pp_trap.py). Foil-to-foil registration is +/-0.25 mm; don't design a keyline that depends on a tighter fit. FSEA advises butt/kiss fit rather than trapping; house practice (trap 0.3 mm) wins because it is proven on our vendors.
- **Params:** `{"trap_mm": 0.3, "separate_foil_gap_mm": 1.0, "foil_to_foil_registration_mm": 0.25}`
- **Sources:** `memory`, `house-spec`, `sn_rule:R05`, `skill:peppermint-art-director`, [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf)

#### PR2-FOIL-07 · Foil near the trim: 3 mm in, or bleed 3 mm

**FIX** · confidence: house-verified · default fix: `pull_in_or_bleed_3mm`

- **Applies to:** hot foil, raised foil
- **Customer line:** "Foil either stays 3 mm inside the edge or runs off it, because cutting shifts slightly and a sliver of foil at the edge looks like a mistake."
- **Internal:** Never stop foil between 0 and 3 mm from trim. Foil registration to print is +/-0.5 mm and cutting +/-0.8 mm (China).
- **Params:** `{"foil_to_trim_mm": 3, "foil_bleed_mm": 3, "foil_to_print_registration_mm": 0.5}`
- **Sources:** `house-spec`, [printninja.com](https://printninja.com/foil-stamping-setup-guide/)

#### PR2-FOIL-08 · Dark foil on dark stock reads as a sheen

**STEER** · confidence: house-verified

- **Applies to:** black, navy, dark pigment or gunmetal foil on dark stock
- **Customer line:** "Black foil on black paper reads as a subtle sheen rather than contrast, which is lovely for a quiet mark but not for anything that has to be read."
- **Internal:** Downgraded from fail: tone-on-tone foil is a legitimate luxury move. Only escalate to FIX when the element must be legible (contact details, QR). Otherwise one-line steer and honor the choice.
- **Sources:** `memory`, `sn_rule:R07`

#### PR2-FOIL-09 · Large solid foil areas

**CONFIRM** · confidence: expert-consensus · confirm with: hank

- **Applies to:** hot foil solids, especially on cotton/textured/recycled stock
- **Customer line:** "Big solid foil panels can show texture or tiny bubbles on soft paper, so our press team checks large floods before we promise a mirror finish."
- **Internal:** Boxcar caps 100% foil solids at ~6 in^2 (39 cm^2); Owosso/FSEA: solids trap gas and need more tonnage; a fine screen can vent. Heavy solids plus fine detail in the same color may need two dies/passes (price). Sell it; flag it; mention the texture as character on cotton.
- **Params:** `{"solid_area_confirm_cm2": 39, "solid_area_confirm_in2": 6}`
- **By vendor:** china_trade: usually runs; may split passes; us_trade_line: menu product limits apply; boutique_local: Boxcar will not run >6 in^2 solids
- **Sources:** `skill:identity-mark-direction`, [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.owosso.com](https://www.owosso.com/faq_cat/tech-tips/), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [riseandshinepaper.com](https://riseandshinepaper.com/how-we-print/foil-stamping/)

#### PR2-FOIL-10 · Foil on laminates, coatings and varnish

**FIX** · confidence: house-verified · default fix: `separate_foil_and_uv_areas`

- **Applies to:** hot foil on soft-touch, silk/matte laminate, gloss laminate, spot UV, varnish
- **Customer line:** "Foil bonds well to matte and soft-touch laminate, but it won't grip a spot UV coating, so we keep foil and UV on separate areas."
- **Internal:** House-verified: hot foil on soft-touch and silk/matte laminate is a core product (Hank benchmarks). Foil over spot UV or varnish: never, auto-separate. Gloss laminate: CONFIRM (needs a laminate-specific foil; Chinese vendors cite +20-30% cost). FSEA/Owosso: UV coatings, some laminations and wax inks resist foil; dyne > 40 required.
- **Params:** `{"min_dyne": 40}`
- **By vendor:** china_trade: soft-touch/matte OK; gloss lam CONFIRM; us_trade_line: per menu; boutique_local: many boutique shops do not foil laminates at all
- **Sources:** `quoting benchmarks (studio-benchmark-pricing)`, [www.printpeppermint.com](https://www.printpeppermint.com/guides/foil/foil-combinations), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [www.owosso.com](https://www.owosso.com/faq_cat/tech-tips/), [heyijiapack.com](https://heyijiapack.com/news/read-18810.html), [corkindustries.com](https://corkindustries.com/uv-inks-coatings-offer-advantages-when-foil-stamping/)

#### PR2-FOIL-11 · Holographic foil wants smooth stock

**STEER** · confidence: expert-consensus

- **Applies to:** holographic foil
- **Customer line:** "Holographic foil needs a smooth surface to throw its rainbow, so on textured cotton it will look softer than the sample."
- **Internal:** FSEA: textured surfaces distort and usually destroy the holographic effect. Suggest smooth uncoated, silk or soft-touch. Don't block; the customer may still want it.
- **Sources:** [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [riseandshinepaper.com](https://riseandshinepaper.com/how-we-print/foil-stamping/)

#### PR2-FOIL-12 · Foil on both sides of a single ply

**CONFIRM** · confidence: expert-consensus · confirm with: hank

- **Applies to:** hot foil front and back, single-ply stock
- **Customer line:** "Foil on both sides of a single sheet can press through to the other side, so we check the artwork and may lighten the impression or bond two sheets."
- **Internal:** Boxcar: 1-ply under 30pt needs artwork review for double-sided foil; heavy coverage both sides (all-over back pattern) needs duplex. Default fix when coverage is heavy: duplex.
- **Params:** `{"review_below_caliper_pt": 30}`
- **Sources:** [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), `house-spec`

#### PR2-FOIL-13 · Opaque white or light color on dark stock is pigment foil

**FIX** · confidence: house-verified · default fix: `white_pigment_foil`

- **Applies to:** business cards, invitations, stationery on dark or colored stock
- **Customer line:** "For solid white on a dark card we use white pigment foil, which stays opaque on any paper where ink would sink in."
- **Internal:** Internal steer: no opaque ink passes (white ink, gold ink, screen ink) on specialty paper card work; substitute pigment foil from the house palette (custom roll ~$50/color, internal). Digital white ink stays allowed on plastic and on coated/laminated digital products.
- **Sources:** `memory (quoting.md internal steer)`, `sn_rule:R28`, [riseandshinepaper.com](https://riseandshinepaper.com/how-we-print/white-ink-printing/), [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-FOIL-14 · Metallic ink is not foil

**STEER** · confidence: house-verified

- **Applies to:** PMS metallic ink (871, 877) requests on cotton/uncoated
- **Customer line:** "Metallic ink gives a soft shimmer, and on cotton it dulls further, so if you want real shine we'd use foil."
- **Internal:** Nunn case: PMS 871 on cotton drinks the sheen; matte gold foil chosen. Offer matte foil for a quiet gold. Never render metallic ink as mirror foil (render guardrail).
- **Sources:** `case-study:nunn-folded-announcement`, `skill:peppermint-creative-art-direction`

### 4.4 All pressed processes

#### PR2-GEN-01 · Gradients, tones and photos become one solid shape

**FIX** · confidence: house-verified · default fix: `flatten_to_solid`

- **Applies to:** hot foil, letterpress, emboss/deboss, laser engraving
- **Customer line:** "Foil, letterpress and embossing press one solid shape, so a gradient becomes a clean single-color version."
- **Internal:** A die or plate is binary. Flatten to one solid tone. Letterpress halftones only if unavoidable: 85-100 lpi, no tints under 15% (house-spec). If the gradient was the idea, CONFIRM: move it to CMYK/offset print and keep foil for a solid element.
- **Params:** `{"letterpress_halftone_lpi": "85-100", "letterpress_min_tint_pct": 15}`
- **Sources:** `sn_rule:R21`, `house-spec`, `skill:peppermint-creative-art-direction`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

### 4.5 Raised digital foil and raised UV

#### PR2-RAISED-01 · Raised foil and raised UV minimums

**CONFIRM** · house law · confidence: house-verified precedent (PP-2026-0048); pending trade-printer spec · default fix: `none_flag_below_floor`

- **Applies to:** raised (Scodix-style) foil and raised spot UV (Quick Ship US trade line)
- **Customer line:** "Raised coating builds up best on lines of about 0.3 mm or more, so we keep the finest raised details to that weight where the design allows."
- **Internal:** v2 (8 Oct 2026): target 0.3 mm (0.85 pt / 0.012 in) for lines and gaps; floor 0.17 mm (0.5 pt / 0.007 in), set from our shipped precedent PP-2026-0048 (raised UV at ≈0.17 mm, reordered, no complaint). Below the floor: PAY-ATTENTION flag + precedent check, never a block. Type 8 pt, reversed 10 pt (unchanged). Raised height is typically 50-250 microns depending on line; don't promise sculpted depth. Replace with the trade printer's published spec when we have it.
- **Params:** `{"target_line_mm": 0.3, "target_gap_mm": 0.3, "min_line_mm": 0.17, "min_gap_mm": 0.17, "min_line_pt": 0.5, "type_pt": 8, "type_reversed_pt": 10, "typical_height_um": "50-200", "precedent": "PP-2026-0048", "superseded": {"min_line_mm": 0.6, "min_gap_mm": 0.6}}`
- **Sources:** `house-spec (v2 block)`, `precedent:PP-2026-0048`, [support.primoprint.com](http://support.primoprint.com/en/articles/1538308-raised-spot-uv-file-setup), [scodix.com](https://scodix.com/printing-techniques-create-sense-of-luxury/), [printshop.paperlust.co](https://printshop.paperlust.co/blog/foil-stamping-explained)

#### PR2-RAISED-02 · Raised foil: gold, silver or holographic, one color per design

**FIX** · confidence: house-verified · default fix: `keep_one_raised_color`

- **Applies to:** raised digital foil
- **Customer line:** "Raised foil comes in gold, silver or holographic, one color per design, so a second foil color moves to flat hot foil or print."
- **Internal:** Digital raised foil lines run one foil roll per job. A second metallic color is flat hot foil on a separate pass (see PR2-RAISED-03).
- **Params:** `{"colors": ["gold", "silver", "holographic"], "max_colors": 1}`
- **Sources:** `house-spec`, `skill:print-peppermint-qc`

#### PR2-RAISED-03 · Raised digital and flat hot foil are separate passes

**CONFIRM** · confidence: house-verified · confirm with: hank

- **Applies to:** raised foil or raised UV combined with flat hot foil
- **Customer line:** "Raised coating and flat foil run on different machines, so our press team plans the order and keeps them apart on the card."
- **Internal:** Memory: raised Scodix and flat hot foil cannot combine in the same pass. Hot foil does not adhere on top of raised UV. Keep areas separate, plan pass order.
- **Sources:** `memory`, `sn_rule:R06`

#### PR2-RAISED-04 · Raised finishes need a coated or laminated ground

**FIX** · confidence: house-verified · default fix: `move_to_soft_touch_or_swap_to_clear_foil`

- **Applies to:** raised UV, raised foil
- **Customer line:** "Raised coating needs a sealed surface to sit on, so we build it on soft-touch or silk rather than cotton."
- **Internal:** Raised Scodix UV bonds to soft-touch (house-verified). On cotton/uncoated, offer blind emboss/deboss or clear foil instead (house steer prefers these anyway). Coverage and stock per vendor.
- **Sources:** `memory`, `house-spec`, `case-study:tackett-group`, [smartpress.com](https://smartpress.com/support/product-faq/raised-uv-printing-faq)

#### PR2-RAISED-05 · Keep raised coverage modest

**STEER** · confidence: expert-consensus

- **Applies to:** raised UV, raised foil
- **Customer line:** "We keep raised coating to under about a third of the card, because large raised areas make cards stick together in the box."
- **Internal:** Primoprint: under 30% or cards block; Flexpress: spot UV most effective under ~25%.
- **Params:** `{"max_coverage_pct": 30}`
- **Sources:** [support.primoprint.com](http://support.primoprint.com/en/articles/1538308-raised-spot-uv-file-setup), [www.flexpress.co.uk](https://www.flexpress.co.uk/spot-uv-guide/)

#### PR2-RAISED-06 · House steer toward hot foil + impression

**STEER** · confidence: house-verified

- **Applies to:** any brief that asks for raised foil or raised UV on paper cards
- **Customer line:** "For a quieter, more tactile result we'd usually press the foil and pair it with a deboss rather than build it up digitally."
- **Internal:** Internal steer (never disclosed as a vendor preference). Offer the combination build as the recommended option; keep raised as the fast/cheaper option. Never force.
- **Sources:** `memory (quoting.md internal steer)`, `skill:peppermint-creative-art-direction`

### 4.6 Spot UV

#### PR2-UV-01 · No spot UV on uncoated or cotton

**FIX** · house law, never sold as requested · confidence: house-verified · default fix: `swap_to_clear_foil`

- **Applies to:** flat and raised spot UV on uncoated, cotton, colour-through uncoated
- **Customer line:** "Spot UV soaks into uncoated paper and won't cure, so on cotton we give you the same gloss contrast with clear foil."
- **Internal:** House law. Default fix: clear foil (same shape) on cotton; alternative blind deboss. Also: flat spot UV is invisible on gloss laminate - steer to soft-touch or matte. The live custom-edge-finishing configurator note ('on cotton the effect will be softer') contradicts this law and must be replaced by the auto-fix.
- **Sources:** `memory`, `house-spec`, `sn_rule:R02`, [www.flexpress.co.uk](https://www.flexpress.co.uk/spot-uv-guide/), `skill:peppermint-creative-art-direction`

#### PR2-UV-02 · Flat spot UV minimums

**FIX** · confidence: house-verified · default fix: `thicken`

- **Applies to:** flat spot UV
- **Customer line:** "Spot UV can't hold hairlines, so we keep its lines at 0.3 mm and text at 8 pt or larger."
- **Internal:** Line 0.3 mm, gap 0.5 mm, type 8 pt.
- **Params:** `{"min_line_mm": 0.3, "min_gap_mm": 0.5, "min_type_pt": 8}`
- **Sources:** `house-spec`, [www.flexpress.co.uk](https://www.flexpress.co.uk/spot-uv-guide/)

#### PR2-UV-03 · Spot UV registration and edge clearance

**FIX** · confidence: house-verified · default fix: `choke_or_flood_uv_area`

- **Applies to:** flat and raised spot UV
- **Customer line:** "Spot UV can shift about half a millimetre, so we don't draw tight UV outlines around printed shapes and keep it clear of the edges."
- **Internal:** Registration +/-0.5 mm; don't design a UV keyline around print. Keep UV 1.5-3 mm from trim and folds (cracking). Raised UV cannot bleed.
- **Params:** `{"registration_mm": 0.5, "edge_clearance_mm": 3}`
- **Sources:** `house-spec`, [www.flexpress.co.uk](https://www.flexpress.co.uk/spot-uv-guide/), [smartpress.com](https://smartpress.com/support/product-faq/raised-uv-printing-faq)

### 4.7 Letterpress

#### PR2-LP-01 · Letterpress needs a soft uncoated sheet

**FIX** · never sold as requested · confidence: house-verified · default fix: `move_to_cotton_or_swap_foil`

- **Applies to:** letterpress on coated, laminated, metallic, plastic, metal
- **Customer line:** "Letterpress needs soft paper to bite into, so we move it to cotton or uncoated stock (or use foil on the coated sheet)."
- **Internal:** Default fix: move letterpress to a cotton ply (duplex keeps a laminated face if wanted), or swap to foil. Smooth uncoated and cotton both work; 'cotton only' in old visualizer copy is over-strict.
- **Sources:** `sn_rule:R13`, `skill:peppermint-creative-art-direction`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-LP-02 · Letterpress line, dot and type minimums

**FIX** · confidence: house-verified · default fix: `thicken_or_size_up`

- **Applies to:** letterpress plates
- **Customer line:** "Foil and letterpress hold lines down to 0.1 mm (0.28 pt). We design to 0.15 mm (about 0.43 pt, 0.006 in) or thicker for the crispest strike, and keep text at 7 pt or larger (10 pt when reversed)."
- **Internal:** v2 (8 Oct): positive line target 0.15 mm (0.43 pt), floor 0.1 mm (0.28 pt), per our production partner; below the floor = PAY-ATTENTION flag, not a fix. Reversed line/gap 0.3 mm (unchanged); type 7 pt; reversed type 10 pt medium/bold (Boxcar says 12 pt reversed - use 12 pt for thin faces). Dots (i-dots, periods, dotted rules) >= 1 pt (0.35 mm) per Boxcar.
- **Params:** `{"line_mm": 0.15, "min_line_mm": 0.1, "reversed_line_mm": 0.3, "type_pt": 7, "reversed_type_pt": 10, "reversed_type_thin_face_pt": 12, "min_dot_mm": 0.35}`
- **By vendor:** china_trade: house numbers; us_trade_line: n/a (no letterpress on Quick Ship); boutique_local: Boxcar: 0.25 pt lines (KF152 0.35 pt), 6 pt type, 12 pt reverse
- **Sources:** `house-spec`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/), [www.boxcarpress.com](https://www.boxcarpress.com/blog/checking-line-thicknesses/)

#### PR2-LP-03 · Letterpress floods on cotton mottle

**STEER** · confidence: house-verified

- **Applies to:** letterpress solid areas
- **Customer line:** "Large letterpress solids print with a soft, suede-like texture, so if you want a flat field of color we'd make it from a colored sheet instead."
- **Internal:** Per-solid threshold 13 cm^2 (2 in^2) on cotton (house-spec); R10's 30% coverage param reconciled as a secondary check. Downgraded from fail: some customers want the texture. Heavy solid + fine type in the same color may need a separate pass (price).
- **Params:** `{"max_solid_cm2": 13, "max_solid_in2": 2, "max_coverage_pct": 30}`
- **Sources:** `memory`, `house-spec`, `sn_rule:R10`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-LP-04 · No light ink on dark stock

**FIX** · never sold as requested · confidence: house-verified · default fix: `swap_to_foil`

- **Applies to:** letterpress or offset light/white/metallic ink on dark uncoated stock
- **Customer line:** "Letterpress ink is see-through, so light colors on dark paper look chalky; we use foil for light-on-dark."
- **Internal:** Boxcar: translucent inks, double hits cost extra and still show paper. Default fix: pigment or metallic foil; or a light ply duplexed.
- **Sources:** `house-spec`, `sn_rule:R22`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-LP-05 · No white ink on uncoated cotton

**FIX** · never sold as requested · confidence: house-verified · default fix: `white_pigment_foil`

- **Applies to:** white ink on cotton/uncoated
- **Customer line:** "White ink sinks into cotton, so we use white pigment foil or a blind deboss for the same shape."
- **Internal:** Designer training: tell Austin before writing to the customer if it changes method/price.
- **Sources:** `house-spec`, `training:prepress-designer-training-v1`

#### PR2-LP-06 · Letterpress color to color

**FIX** · confidence: house-verified · default fix: `trap_or_separate`

- **Applies to:** multi-color letterpress
- **Customer line:** "Each letterpress color is its own plate, so where two colors touch they overlap by a hair and elsewhere they sit 1 mm apart."
- **Internal:** Trap 0.3 mm where colors touch, else 1 mm apart; registration +/-0.3 mm.
- **Params:** `{"trap_mm": 0.3, "separate_gap_mm": 1, "registration_mm": 0.3}`
- **Sources:** `house-spec`

#### PR2-LP-07 · Letterpress colors and short runs

**INFO** · confidence: house-verified

- **Applies to:** letterpress, 2+ colors or two-sided, low quantity
- **Customer line:** "Each letterpress color is a separate plate and press pass, so extra colors or two-sided letterpress add cost that matters most on short runs."
- **Internal:** Pricing awareness only; never blocks.
- **Sources:** `sn_rule:R31`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-LP-08 · Deep impression shows on the back of a single sheet

**CONFIRM** · confidence: expert-consensus · default fix: `duplex_or_lighten`

- **Applies to:** letterpress, blind letterpress, deboss on single ply with print on the reverse
- **Customer line:** "A deep bite on one side shows through on the other, so for printing on both sides we either lighten the impression or bond two sheets."
- **Internal:** Briar Press consensus: no trick removes show-through on deep impression; balance depth vs back. House: no show-through needs 32pt (0.8 mm) duplex or heavier. Default: duplex when the back carries type/foil; otherwise lighten impression.
- **Params:** `{"impression_depth_mm": "0.2-0.6", "no_show_through_min": "32pt duplex"}`
- **Sources:** `house-spec`, [www.briarpress.org](https://www.briarpress.org/6325), [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/)

### 4.8 Emboss and deboss

#### PR2-IMP-01 · No emboss or deboss on laminate or soft-touch

**FIX** · house law, never sold as requested · confidence: house-verified · default fix: `move_impression_to_uncoated_or_swap_raised_uv`

- **Applies to:** emboss, deboss, blind letterpress on soft-touch, silk, gloss laminate
- **Customer line:** "Laminate is a stiff film that won't take a clean impression, so we put the emboss on an uncoated or cotton sheet (or give you raised UV on the soft-touch)."
- **Internal:** House law. Default fix (pick by brief): (a) keep the finish, move to cotton/uncoated; (b) keep soft-touch, swap impression to raised UV or foil; (c) duplex: soft-touch back ply, cotton impression ply. Never render an embossed soft-touch card. Note: published case study 'charlies-heating-cooling' claims a blind emboss on soft-touch - see conflict C-04.
- **Sources:** `memory`, `house-spec`, `sn_rule:R01`, `case-study:tackett-group`, `skill:peppermint-creative-art-direction`

#### PR2-IMP-02 · Emboss and deboss minimums

**FIX** · confidence: house-verified · default fix: `thicken_simplify`

- **Applies to:** emboss, deboss, blind letterpress
- **Customer line:** "An embossed shape reads only by its shadow, so strokes need 0.5 mm, gaps 1 mm and text 10 pt in a medium or bold weight."
- **Internal:** Fine interior cut-outs disappear entirely; remove them. Web sources run from 1 pt (China) to 2 pt rules (FSEA); house 0.5 mm stroke / 10 pt type stays.
- **Params:** `{"stroke_mm": 0.5, "gap_mm": 1.0, "type_pt": 10}`
- **Sources:** `house-spec`, `skill:identity-mark-direction`, [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [d3sqrs7mqq4a60.cloudfront.net](https://d3sqrs7mqq4a60.cloudfront.net/production/public/2018-02/Embossing_and_Foil_Stamping_Tips.pdf), [www.chinabookprinter.com](https://www.chinabookprinter.com/how-to-prepare-files-for-embossing/)

#### PR2-IMP-03 · Emboss caliper and the reverse side

**STEER** · confidence: house-verified

- **Applies to:** emboss/deboss on single ply
- **Customer line:** "An emboss always leaves a mirror image on the back of a single sheet, so if the back matters we bond a second sheet behind it."
- **Internal:** Minimum 16pt (0.4 mm) uncoated/cotton; 32pt for deboss that must not show through. Thinner single ply gives a taller emboss (TuBee) but a visible reverse. Honor 'let it show' (Nunn). On folded pieces the mirror lands on the facing panel: settle the fold before the proof (Nunn).
- **Params:** `{"min_caliper_pt": 16, "no_show_through_caliper_pt": 32}`
- **Sources:** `house-spec`, `sn_rule:R25`, `case-study:tubee`, `case-study:nunn`

#### PR2-IMP-04 · Impressions on both faces of one sheet need duplex

**FIX** · confidence: house-verified · default fix: `duplex`

- **Applies to:** emboss/deboss/letterpress front AND back
- **Customer line:** "Pressing both faces of one sheet makes the impressions fight each other, so we press each sheet separately and bond them."
- **Internal:** Duplex construction; press each ply before bonding. Adds ~25-35% to landed cost (quote-builder).
- **Sources:** `memory`, `house-spec`, `case-study:tubee`, `case-study:boutique-bathrooms`

#### PR2-IMP-05 · Blind deboss on dark or pearlescent stock barely reads

**STEER** · confidence: house-verified

- **Applies to:** blind deboss/emboss on black/dark uncoated, metallic or pearl papers; hairline blind deboss
- **Customer line:** "A blind impression reads by shadow, so on black paper it's very quiet; if it needs to be read we can add foil in the impression."
- **Internal:** Downgraded from fail (R09): tone-on-tone is a legitimate choice; honor it. Stefano Losi: a hairline blind deboss on 48pt cotton read too quiet; inked (PMS 2955) on reprint. Pearlized paper is poor for deboss (TuBee notes).
- **Sources:** `memory`, `sn_rule:R09`, `case-study:stefano-losi`, `case-study:tubee`

#### PR2-IMP-06 · Depth stays within what the sheet can take

**FIX** · confidence: house-verified · default fix: `house_depth`

- **Applies to:** emboss/deboss depth
- **Customer line:** "We set the depth the paper can hold without cracking, usually up to about 1 mm on a thick card."
- **Internal:** House depth 0.3-1.0 mm. Web: text/cover papers withstand ~2.5x caliper; steeper bevels risk tearing. Render correction: judge 10-15% shallower than instinct. Grain direction matters on coated/folded board.
- **Params:** `{"depth_mm": "0.3-1.0", "max_depth_rule": "<= 2.5 x caliper (web)", "bevel_deg": "30-50 typical"}`
- **Sources:** `house-spec`, `skill:print-peppermint-qc`, [d3sqrs7mqq4a60.cloudfront.net](https://d3sqrs7mqq4a60.cloudfront.net/production/public/2018-02/Embossing_and_Foil_Stamping_Tips.pdf), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf)

#### PR2-IMP-07 · Foil in register with an emboss uses one combination die

**INFO** · confidence: house-verified

- **Applies to:** registered foil + emboss
- **Customer line:** "When foil sits exactly on a raised shape we make one combined die, so the foil and the emboss line up perfectly."
- **Internal:** Combination (brass) die: foil art = emboss art. Separate passes register only to +/-0.5 mm. China trade: brass combo die priced separately; same price as foil+emboss separately in some quotes (Nunn).
- **Params:** `{"separate_pass_registration_mm": 0.5}`
- **By vendor:** china_trade: brass combination die on request; us_trade_line: not offered; boutique_local: brass combo die, 2-3 week die lead
- **Sources:** `house-spec`, `memory`, [universalengraving.com](https://universalengraving.com/the-ultimate-guide-to-hot-stamping-dies), [www.owosso.com](https://www.owosso.com/faq_cat/tech-tips/)

#### PR2-IMP-08 · Multi-level and sculpted dies

**CONFIRM** · confidence: house-verified · confirm with: hank

- **Applies to:** multi-level emboss, sculpted brass
- **Customer line:** "A sculpted, multi-level emboss is hand-engraved in brass, so it costs more and takes longer, and we confirm the depth plan first."
- **Internal:** Brass dies $200-400 each (creative skill), longer press setup. File: one layer per level plus grayscale depth ref. Deep sculpt on single ply destroys the back: duplex.
- **Params:** `{"die_cost_usd": "200-400"}`
- **By vendor:** china_trade: available (brass), quote per die; us_trade_line: not offered; boutique_local: UEI/Owosso-grade brass, US lead times
- **Sources:** `house-spec`, `skill:peppermint-creative-art-direction`, [universalengraving.com](https://universalengraving.com/product-pages/sheet-fed-dies/brass), [www.owosso.com](https://www.owosso.com/faq_cat/tech-tips/)

#### PR2-IMP-09 · Die metal matches the run

**INFO** · confidence: expert-consensus

- **Applies to:** foil, emboss, deboss dies
- **Customer line:** "We choose the die metal for the job: fast magnesium for normal card runs, copper or brass for long runs, fine detail or sculpting."
- **Internal:** China trade default: magnesium/zinc (fast, cheap, ~1k-5k impressions per FSEA; Owosso reports tens of thousands with care). Copper 50k-100k+ and holds finer detail; brass >1M, repairable, required for sculpt/combination. Implication: a 1,000-card job is fine on magnesium; long reorders may need a new die.
- **Params:** `{"magnesium_impressions": "1,000-5,000 (FSEA); up to tens of thousands (Owosso)", "copper_impressions": "50,000-100,000+", "brass_impressions": ">1,000,000"}`
- **By vendor:** china_trade: magnesium/zinc default; us_trade_line: n/a; boutique_local: copper default at quality shops
- **Sources:** [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [www.owosso.com](https://www.owosso.com/faq_cat/tech-tips/), [universalengraving.com](https://universalengraving.com/the-ultimate-guide-to-hot-stamping-dies), [platecrafters.com](https://platecrafters.com/when-the-impression-matters-choosing-the-right-die-for-foil-stamping/), [heyijiapack.com](https://heyijiapack.com/news/read-18810.html), `case-study:tubee (magnesium melt/reuse)`

### 4.9 Construction

#### PR2-CON-01 · Duplex is the standard isolation fix

**INFO** · confidence: house-verified

- **Applies to:** duplex/triplex construction
- **Customer line:** "Two sheets bonded into one card let each face carry its own impression, color or paper without touching the other."
- **Internal:** Press each ply before bonding. Join shows as a fine line on every edge; colored ply shows as a stripe (feature). Curl risk is low with same-stock plies; mixed stocks need glue control (Briar Press).
- **Sources:** `memory`, `house-spec`, `sn_finish_kb:construction.duplex`, [www.briarpress.org](https://www.briarpress.org/46231), [www.4over4.com](https://www.4over4.com/guide/what-are-duplex-business-cards-and-when-to-use-them)

#### PR2-CON-02 · Quick Ship triplex stays print-only

**FIX** · confidence: house-verified · default fix: `route_to_studio`

- **Applies to:** Quick Ship (US trade line) triplex
- **Customer line:** "Our fastest triplex cards are print-only, so foil or edge work moves the job to our Studio line."
- **Internal:** Profile rule for us_trade_line.
- **By vendor:** china_trade: triplex with finishes available; us_trade_line: print only; boutique_local: available
- **Sources:** `sn_rule:R18`, `sn_finish_kb:construction.triplex`

#### PR2-CON-03 · Caliper tiers and the two kinds of 'point'

**INFO** · confidence: house-verified

- **Applies to:** all paper cards
- **Customer line:** "A 32pt card is about 0.8 mm thick; paper points measure thickness, type points measure letters."
- **Internal:** Tiers 16pt (0.4 mm) / 32pt default (0.8 mm) / 48pt (1.2 mm) / 64pt by request. 1 caliper pt = 0.001 in; 1 type pt = 0.353 mm.
- **Params:** `{"tiers_pt": [16, 32, 48, 64]}`
- **Sources:** `house-spec`, `skill:print-peppermint-qc`

### 4.10 Edges

#### PR2-EDGE-01 · Edge paint has no caliper minimum

**STEER** · house law · confidence: house-verified

- **Applies to:** edge paint (not edge foil/gilding)
- **Customer line:** "Any thickness can be edge painted; thicker cards just show a bolder line (16pt a hairline, 32pt a clear line, 48pt a band)."
- **Internal:** House law. The stack is clamped and painted as one surface. Caliper is a visibility steer only; never tell a customer 32pt is required. Paint color: Pantone U reference; reads slightly deeper on cotton. Jukebox paints any stock regardless of thickness.
- **Params:** `{"min_caliper_pt": null, "visibility": {"16pt": "hairline", "32pt": "clear line", "48pt": "band"}}`
- **Sources:** `house-spec`, `sn_rule:H03`, `sn_rule:R15 (retired)`, [www.jukeboxprint.com](https://www.jukeboxprint.com/blog/design-on-the-edge)

#### PR2-EDGE-02 · Edges can't follow internal cuts or tight contours

**FIX** · never sold as requested · confidence: house-verified · default fix: `keep_die_drop_edge`

- **Applies to:** edge paint/foil with custom die shapes
- **Customer line:** "Edge color is applied to a clamped stack, so it can't follow notches, windows or tight curves; we keep the shape and drop the edge color, or keep the edge on a simpler outline."
- **Internal:** Default: ask which matters more in ONE line only if both were explicitly requested; otherwise keep the die (it's the concept) and drop the edge. Simple exterior shapes (circles) can be painted by some vendors - CONFIRM.
- **Sources:** `house-spec`, `sn_rule:R14`, [www.printpeppermint.com](https://www.printpeppermint.com/finishes/edges/foiled-edge), [www.jukeboxprint.com](https://www.jukeboxprint.com/blog/design-on-the-edge)

#### PR2-EDGE-03 · Edge paint with rounded corners

**CONFIRM** · confidence: needs-Austin · confirm with: production_lead

- **Applies to:** edge paint + rounded corners
- **Customer line:** "Painted edges can follow a rounded corner, but the corners can take the paint unevenly, so our production team confirms before we promise it."
- **Internal:** CONFLICT C-03. House spec says square corners/straight cuts only; but two published case studies (Capra Bank, Charlie's HVAC) and the live edge-finishing configurator show rounded corners with painted edges, and Jukebox paints circles. Recommended: allow as CONFIRM (not BLOCK) until Austin rules.
- **Sources:** `house-spec`, `case-study:capra-bank`, `case-study:charlies-heating-cooling`, `lovable-prompt-custom-edge-finishing-refactor`, [www.jukeboxprint.com](https://www.jukeboxprint.com/blog/design-on-the-edge)

#### PR2-EDGE-04 · Edge foil and gilding need square corners

**FIX** · house law, never sold as requested · confidence: house-verified · default fix: `square_corners`

- **Applies to:** edge foil, edge gilding
- **Customer line:** "Edge foil breaks at the curve of a rounded corner, so gilded edges come with square corners."
- **Internal:** House law (memory + R08). Default: keep edge foil, set corners square. If the customer insists on rounded, offer edge paint (PR2-EDGE-03). The live configurator currently sells Edge Foil + Rounded Corners together - fix it.
- **Sources:** `memory`, `sn_rule:R08`, `sn_finish_kb:edge.foil`, [www.printpeppermint.com](https://www.printpeppermint.com/finishes/edges/foiled-edge)

#### PR2-EDGE-05 · Edge foil wants thick, square, sealed stock

**STEER** · confidence: expert-consensus

- **Applies to:** edge foil / gilding caliper and surface
- **Customer line:** "Gilded edges are as wide as the card is thick, so we recommend 32pt at least and 48pt for a strong gleam."
- **Internal:** The no-minimum paint law does not cover edge foil/gilding. Practical minimum 32pt, preferred 48pt; ragged or textured edges break the reflection; metallic edges magnify trimming flaws.
- **Params:** `{"practical_min_pt": 32, "preferred_pt": 48}`
- **By vendor:** china_trade: 32pt+ cotton/duplex typical; us_trade_line: 4over gilding on 32/48pt silk or velvet laminated only; boutique_local: hand gilding, 32pt+
- **Sources:** `house-spec`, [www.printpeppermint.com](https://www.printpeppermint.com/finishes/edges/foiled-edge), [www.4over4.com](https://www.4over4.com/service/edge-gilding)

#### PR2-EDGE-06 · Edge foil on cotton

**CONFIRM** · confidence: house-verified · confirm with: hank

- **Applies to:** edge foil on cotton
- **Customer line:** "Soft cotton fibers can take edge foil unevenly, so our press team confirms it before we promise it."
- **Internal:** Confirm with Hank before quoting (memory, training).
- **Sources:** `memory`, `sn_rule:R17`, `training:prepress-designer-training-v1`

#### PR2-EDGE-07 · Edge paint on laminated stock

**INFO** · confidence: needs-Austin

- **Applies to:** edge paint on soft-touch/silk laminated cards
- **Customer line:** "Painted edges work on laminated cards too; the paint sits on the cut paper core, not the film."
- **Internal:** CONFLICT C-05. R16 is conditional and flagged conflict=true in the DB; house has shipped painted edges on soft-touch (Capra Bank, Charlie's HVAC per case studies) and 4over gilds 32/48pt laminated. Recommended: INFO (sell it); Austin to confirm.
- **Sources:** `sn_rule:R16`, `case-study:capra-bank`, [www.4over4.com](https://www.4over4.com/service/edge-gilding)

#### PR2-EDGE-08 · Keep foil and critical art 3 mm off a painted or foiled edge

**FIX** · confidence: house-verified · default fix: `pull_foil_in_3mm`

- **Applies to:** foil or art near edges on edge-finished cards
- **Customer line:** "We stop foil 3 mm short of a painted edge, because foil running into the edge blocks the paint and looks ragged."
- **Internal:** Only background ink may bleed into a painted edge. Boxcar: foil bleed wider than 1/8 in prevents edge painting/foiling.
- **Params:** `{"art_from_edge_mm": 3}`
- **Sources:** `house-spec`, [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/)

#### PR2-EDGE-09 · White core shows on the edge of printed dark cards

**STEER** · confidence: house-verified

- **Applies to:** dark full-bleed print on white stock (esp. Quick Ship)
- **Customer line:** "A dark card printed on white paper shows a white edge, so we'd add edge paint or use a paper dyed dark all the way through."
- **Internal:** Quick Ship 18pt silk is white paper printed black; true black stock or edge foil only via custom (~3 weeks).
- **By vendor:** china_trade: dyed-through stock or edge paint available; us_trade_line: white core; no fix on Quick Ship; boutique_local: edge paint
- **Sources:** `memory`, `lovable-prompt-visualizer-combined-mockups-design-rules`

#### PR2-EDGE-10 · Paint won't hold on metal cut edges

**FIX** · never sold as requested · confidence: house-verified · default fix: `face_rim_bare_edge`

- **Applies to:** metal cards, edge color
- **Customer line:** "Paint on a steel edge chips in a wallet, so we put the color as a thin rim on the face and leave the cut edge bare."
- **Internal:** Futhark Studios reprint lesson. Anodize/PVD color or face rim; cut edges bare steel.
- **Sources:** `case-study:futhark-studios`

### 4.11 Substrate and ink

#### PR2-SUB-01 · No CMYK on dark dyed-through stock

**FIX** · never sold as requested · confidence: house-verified · default fix: `swap_to_foil`

- **Applies to:** CMYK/digital/offset on black or dark uncoated
- **Customer line:** "Ink sinks into dark uncoated paper and nearly disappears, so light color on dark comes from foil or a light sheet bonded behind."
- **Internal:** Default: foil (pigment or metallic). On plastic/coated digital, white underprint is fine.
- **Sources:** `house-spec`, `sn_rule:R22`, `sn_finish_kb:substrate.black_uncoated`

#### PR2-SUB-02 · CMYK on colored stock and on cotton

**STEER** · confidence: house-verified

- **Applies to:** CMYK on colored or cotton stock; photo-heavy designs
- **Customer line:** "Process color shifts on colored paper and softens on cotton, so for photos and exact brand colors we print on white or use spot color."
- **Internal:** Chefz Dogz pattern: white cotton with printed green background instead of CMYK on green stock. Photo cards go to silk/soft-touch.
- **Sources:** `skill:peppermint-creative-art-direction`, `case-study:tackett-group`

#### PR2-SUB-03 · Heavy ink on uncoated prints soft

**STEER** · confidence: house-verified

- **Applies to:** large ink areas on uncoated
- **Customer line:** "Large ink areas on uncoated paper print soft and slightly mottled, which suits some designs and not others."
- **Internal:** Downgraded from conditional to STEER; show it honestly in render.
- **Sources:** `sn_rule:R23`, [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-SUB-04 · Pantone book follows the stock

**FIX** · confidence: house-verified · default fix: `set_book_by_stock`

- **Applies to:** spot color
- **Customer line:** "We match to the Uncoated Pantone book on cotton and the Coated book on coated stock, because the same ink looks different on each."
- **Internal:** Letterpress ink is translucent; paper color shifts it (blue on cream goes greener).
- **Sources:** `house-spec`, `file-setup-guides/authoring-brief`

#### PR2-SUB-05 · Rich black, TAC and tints

**FIX** · confidence: house-verified · default fix: `k100_small_type`

- **Applies to:** CMYK files
- **Customer line:** "Small text prints in pure black because four-color black can blur when the plates shift."
- **Internal:** Rich black C60 M40 Y40 K100 only for areas >= 5 mm; K100 for type and fine lines; TAC <= 300%; tint floor 8%; CMYK lines 0.1 mm (0.2 reversed), type 6 pt (8 pt reversed, 9 pt uncoated).
- **Params:** `{"rich_black": "C60 M40 Y40 K100", "rich_black_min_mm": 5, "tac_pct": 300, "tint_floor_pct": 8, "line_mm": 0.1, "reversed_line_mm": 0.2, "type_pt": 6, "reversed_type_pt": 8, "reversed_type_uncoated_pt": 9}`
- **Sources:** `house-spec`

#### PR2-SUB-06 · Material and process compatibility (catch-all)

**CONFIRM** · confidence: house-verified · confirm with: hank

- **Applies to:** any finish + paper pairing without a specific rule
- **Customer line:** "This finish and this paper are an unusual pairing, so our press team confirms it before we promise it."
- **Internal:** Retained as the catch-all. Downgraded from fail: unknown pairings are sold and flagged, not refused. Known bad pairings have their own rules.
- **Sources:** `sn_rule:R00`

### 4.12 Cutting, bleed, shape

#### PR2-CUT-01 · Shapes larger than 5 x 7 in need their own die quote

**CONFIRM** · house law · confidence: house-verified · confirm with: hank

- **Applies to:** custom die cut
- **Customer line:** "A custom shape larger than 5 x 7 inches needs its own cutting-die quote."
- **Internal:** House law: 5x7 exceeds Hank's standard die-cut maximum. Sell it, quote custom oversized.
- **Params:** `{"max_standard_die_in": "5x7"}`
- **Sources:** `memory`, `sn_rule:R29`, `training:prepress-designer-training-v1`

#### PR2-CUT-02 · Die line geometry

**FIX** · confidence: house-verified · default fix: `round_and_space`

- **Applies to:** custom die cut (steel rule)
- **Customer line:** "A cutting blade can't turn a razor-sharp inside corner or cut two lines too close together, so we round tight corners and space cuts at least 3 mm apart."
- **Internal:** Inside radius >= 1.3 mm (0.05 in); cut-to-cut and cut-to-trim >= 3 mm; closed cutouts need bridges; bleed and safety follow the cut 3 mm.
- **Params:** `{"inside_radius_mm": 1.3, "cut_to_cut_mm": 3, "bleed_mm": 3, "safety_mm": 3}`
- **Sources:** `house-spec`, `skill:print-peppermint-qc`

#### PR2-CUT-03 · Cutting drift and borders near trim

**STEER** · confidence: house-verified

- **Applies to:** trim and die cut
- **Customer line:** "Cutting can drift slightly, so a thin border close to the edge can look uneven; we'd either drop it or bring it well inside."
- **Internal:** China trade +/-0.8 mm across a stack; US trade line up to 1/16 in (1.6 mm). R30's '1/16 in' text is the US figure. Safety 3 mm.
- **Params:** `{"cut_tolerance_mm": {"china_trade": 0.8, "us_trade_line": 1.6, "boutique_local": 0.8}}`
- **By vendor:** china_trade: +/-0.8 mm; us_trade_line: +/-1.6 mm (1/16 in); boutique_local: +/-0.8 mm typical
- **Sources:** `house-spec`, `sn_rule:R30`, [www.4over4.com](https://www.4over4.com/help/industry/how-accurate-is-cutting-and-die-cutting-on-printed-products)

#### PR2-CUT-04 · Bleed and safety

**FIX** · confidence: house-verified · default fix: `extend_bleed`

- **Applies to:** all files
- **Customer line:** "We extend backgrounds past the edge and keep text inside the safe area, so a tiny cutting shift never shows a white edge or clips a letter."
- **Internal:** Bleed 3 mm paper/board, 1 mm metal; safety 3 mm; metal cutouts 2 mm from edge.
- **Params:** `{"bleed_mm": 3, "bleed_metal_mm": 1, "safety_mm": 3, "metal_cutout_safety_mm": 2}`
- **Sources:** `house-spec`

#### PR2-CUT-05 · Laser cut minimums and intent

**FIX** · confidence: house-verified · default fix: `widen_bridges`

- **Applies to:** laser cut paper/wood/multi-ply
- **Customer line:** "Laser-cut details need small bridges and slots to stay strong, so we keep bridges at 1 mm and tell you whether islands drop out."
- **Internal:** Bridge 1.0 mm, slot 0.8 mm, gap 1.0 mm, frame 3 mm; reveal lines 0.5 / gaps 0.4 mm; multi-ply +/-0.5 mm. Every file states 'window' or 'stencil'.
- **Params:** `{"bridge_mm": 1.0, "slot_mm": 0.8, "gap_mm": 1.0, "frame_mm": 3}`
- **Sources:** `house-spec`, `laser-cut-file-standard-2026-09-28`

#### PR2-CUT-06 · Corner radius defaults

**INFO** · confidence: house-verified

- **Applies to:** rounded corners
- **Customer line:** "Rounded corners come as a standard soft radius unless you ask for something rounder."
- **Internal:** Metal, wood, NFC: 3 mm; paper 1/8 in default, 1/4 in rounder; China custom: we choose and don't surface the option; Quick Ship plastic 1/8 in or 1/4 in.
- **Params:** `{"metal_wood_nfc_mm": 3, "paper_default_in": 0.125, "paper_round_in": 0.25}`
- **Sources:** `skill:print-peppermint-qc (AUSTIN rows)`, `house-spec`

### 4.13 Codes and text

#### PR2-CODE-01 · QR codes always print in ink

**FIX** · house law, never sold as requested · confidence: house-verified · default fix: `qr_to_flat_ink`

- **Applies to:** QR codes and barcodes on any paper/plastic product
- **Customer line:** "QR codes print in flat ink so every phone can read them; foil, embossing and gloss glare or blur the pattern."
- **Internal:** House law. Auto-move QR to flat ink (K100 or darkest spot ink), keep foil >= 1 mm away, scan at proof. Never foil, emboss, deboss, spot UV, raised UV, or letterpress bite.
- **Params:** `{"foil_clearance_mm": 1}`
- **Sources:** `memory`, `house-spec`, `sn_rule:R11`, `case-study:sarrah-sayami`

#### PR2-CODE-02 · QR size and quiet zone

**FIX** · confidence: expert-consensus · default fix: `size_up_qr`

- **Applies to:** QR codes
- **Customer line:** "We size the QR code to at least 2 cm with a clear margin around it, so it scans at arm's length."
- **Internal:** Min 20 mm printed (business cards); quiet zone 4 modules; dark on light, high contrast; shorten URLs to lower density. Real, scannable codes only (never fake patterns).
- **Params:** `{"min_size_mm": 20, "quiet_zone_modules": 4}`
- **Sources:** [qrcodekit.com](https://qrcodekit.com/guides/size-of-qr-code-for-print/), `skill:peppermint-visual-pitch`

#### PR2-CODE-03 · Small and detailed text is typeset, never rendered

**FIX** · house law · confidence: house-verified · default fix: `typeset_at_proof`

- **Applies to:** contact details, small type, all AI renders
- **Customer line:** "Contact details and small text are set by our designer at proof, so every character is exact."
- **Internal:** Image models garble small text; composite real type after generation.
- **Sources:** `memory`, `sn_rule:R12`, `skill:peppermint-art-director`

#### PR2-CODE-04 · Arabic and other RTL scripts are never drawn by AI

**FIX** · confidence: house-verified · default fix: `placeholder_then_typeset`

- **Applies to:** Arabic, Hebrew, Persian, other RTL/complex scripts
- **Customer line:** "We set Arabic in a real font and have a native reader check it, because image tools can't join the letters correctly."
- **Internal:** Use Greek as positional placeholder in renders; typeset with pp_lockup HarfBuzz shaping; native reader proofs.
- **Sources:** `memory`, `skill:peppermint-art-director`

### 4.14 Metal and NFC

#### PR2-METAL-01 · Metal takes laser, etch, color fill and UV print

**BLOCK** · house law, never sold as requested · confidence: house-verified · default fix: `offer_metal_equivalent`

- **Applies to:** metal cards
- **Customer line:** "Metal cards are laser engraved, etched, color filled or UV printed; hot foil, letterpress and paper embossing are paper processes that don't work on steel."
- **Internal:** Never render foil-stamped or letterpressed steel. Suggest the metal equivalent in the same message: mirror-polish or color fill for a 'foil' look, deep etch for a 'deboss' look.
- **Sources:** `sn_rule:R19`, `lovable-prompt-publish-guide-metal-complete`

#### PR2-METAL-02 · Metal detail limits

**FIX** · confidence: house-verified · default fix: `size_up`

- **Applies to:** metal engraving, etching, cutouts
- **Customer line:** "On metal, text needs at least a 1.5 mm cap height and lines at least 0.3 mm, and cutouts stay 2 mm from the edge so the card stays rigid."
- **Internal:** ID-1 85.6 x 53.98 mm; corner radius 3 mm; bleed 1 mm; cutout safety 2 mm; live metal guide says 6 pt min text, 0.3 mm lines.
- **Params:** `{"min_cap_height_mm": 1.5, "min_line_mm": 0.3, "cutout_safety_mm": 2, "corner_radius_mm": 3, "size_mm": "85.6x53.98"}`
- **Sources:** `sn_rule:R20`, `house-spec`, `lovable-prompt-publish-guide-metal-complete`

#### PR2-METAL-03 · NFC in metal needs a path for the signal

**FIX** · confidence: house-verified · default fix: `hybrid_pvc_back`

- **Applies to:** NFC metal cards
- **Customer line:** "Metal blocks the NFC signal, so the chip sits in a plastic-backed or pocketed build rather than under solid steel."
- **Internal:** Three builds: steel face + PVC back (chip between), chip sticker on back, milled pocket. Chip NTAG215 standard.
- **Sources:** `case-study:futhark-studios`, `buy-now/01-business-cards-nfc`

#### PR2-METAL-04 · Mirror metal and QR/contact contrast

**STEER** · confidence: single-source

- **Applies to:** mirror/polished metal, QR on metal
- **Customer line:** "Mirror steel reflects the camera, so QR codes and small contact lines scan and read better on a matte or black finish."
- **Internal:** Metal QR: laser ablation on matte black/gunmetal/brushed; >= 13 mm for short URLs, 19-25 mm for longer; 4-module quiet zone.
- **Params:** `{"qr_min_mm_short_url": 13, "qr_min_mm_long_url": 19}`
- **Sources:** [www.swiftprinting.com](https://www.swiftprinting.com/swift-times/metal-business-cards-qr-guide-2026)

### 4.15 Plastic

#### PR2-PLAS-01 · No impression on plastic

**BLOCK** · house law, never sold as requested · confidence: house-verified · default fix: `offer_raised_uv_or_foil`

- **Applies to:** PVC/plastic cards: letterpress, emboss, deboss, blind
- **Customer line:** "Plastic cards can't be letterpressed or embossed, so the texture comes from raised UV or foil instead."
- **Internal:** House spec. Suggest raised UV, hot foil (CONFIRM) or white-ink/frosted contrast in the same message.
- **Sources:** `house-spec`, `skill:print-peppermint-qc`

#### PR2-PLAS-02 · Foil on plastic is direct hot foil, confirmed with the maker

**CONFIRM** · confidence: house-verified · confirm with: vendor

- **Applies to:** hot foil on PVC/frosted/clear plastic
- **Customer line:** "Foil on plastic depends on the sheet, so we confirm it with the maker before we promise it."
- **Internal:** Never accept foil applied as stickers (CLF PP-2026-0529 failure). RFQs now specify direct hot foil.
- **Sources:** `sn_rule:R32`, `vendor-sourcing-nfc-plastic-metal-2026-09-29`

#### PR2-PLAS-03 · Frosted and clear plastic need a white flood for opaque color

**CONFIRM** · confidence: house-verified · confirm with: vendor

- **Applies to:** frosted/clear PVC
- **Customer line:** "On clear or frosted plastic, colors look see-through unless we print white behind them, and an NFC chip inside will show."
- **Internal:** Fandom build: white flood with knocked-out logo reads translucent. NFC inlay visible on frosted/clear (CLF issue) - tell the customer or use an opaque build.
- **Sources:** `case-study:fandom-frosted-plastic`, `vendor-sourcing-nfc-plastic-metal-2026-09-29`

### 4.16 Packaging

#### PR2-PKG-01 · Black foil with emboss on packaging board: keep it shallow

**CONFIRM** · confidence: house-verified

- **Applies to:** folding cartons, rigid box wraps: black foil + emboss
- **Customer line:** "On packaging board, black foil stays crisp with a shallow emboss, so we set the depth shallow."
- **Internal:** Deep texture causes foil bridging (memory).
- **Sources:** `memory`, `sn_rule:R26`

#### PR2-PKG-02 · Keep finishes off scores, folds and glue flaps

**FIX** · confidence: expert-consensus · default fix: `pull_back_3mm`

- **Applies to:** folded pieces, cartons, invitations
- **Customer line:** "Foil, UV and embossing crack across a fold, so we keep them at least 3 mm from scores and glue areas."
- **Internal:** Boxcar: 1/8 in foil clearance from scores; FSEA: keep foil and embossing away from folds; Flexpress: UV 1.5-3 mm from folds.
- **Params:** `{"score_clearance_mm": 3}`
- **Sources:** [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.kluge.biz](https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf), [www.flexpress.co.uk](https://www.flexpress.co.uk/spot-uv-guide/)

### 4.17 Invitations and stationery

#### PR2-WED-02 · Envelopes: limited print areas, no bleeds

**CONFIRM** · confidence: single-source

- **Applies to:** envelopes (foil/letterpress)
- **Customer line:** "Envelopes can only be pressed in certain areas and can't print to the edge, so we check placement on your envelope template."
- **Internal:** Boxcar: no bleeds on envelopes; flap and front areas only.
- **Sources:** [www.boxcarpress.com](https://www.boxcarpress.com/designing-for-foil-stamping/), [www.boxcarpress.com](https://www.boxcarpress.com/letterpress-design-tips/)

#### PR2-WED-03 · Variable foil (guest names, per-person cards)

**CONFIRM** · confidence: house-verified

- **Applies to:** variable data in foil or letterpress
- **Customer line:** "Every different name in foil needs its own small die, so personalized foil is priced per name."
- **Internal:** Shared dies amortize across sets; individual plates per name (Trident, Sayami). Price, not feasibility.
- **Sources:** `skill:peppermint-creative-art-direction`, `case-study:sarrah-sayami`, `memory (quoting.md)`

### 4.18 Files

#### PR2-FILE-01 · Finish artwork is vector, one swatch per operation

**FIX** · confidence: house-verified · default fix: `prepress_rebuild`

- **Applies to:** all finish layers
- **Customer line:** "Every die and plate is cut from clean outlines, so our designer rebuilds finish artwork as vector on its own layer."
- **Internal:** 100% of one reserved swatch (FOIL-<COLOR>, EMBOSS/DEBOSS, SPOT-UV/RAISED-UV, WHITE, CUT, CREASE, PERF, KISS, ENGRAVE), own layer, overprint; rasters 300 ppi, line art 1200 ppi; PDF/X-4.
- **Sources:** `house-spec`, `skill:print-peppermint-qc`

#### PR2-FILE-02 · An AI render is a picture, not a print file

**FIX** · confidence: house-verified · default fix: `designer_rebuild`

- **Applies to:** customer-supplied AI images as final art
- **Customer line:** "An AI image can't be used as a press file, so our designer rebuilds it in vector with real fonts, keeping your layout."
- **Internal:** Run Gate 1 on every word; regenerate QR from URL; never ship the render.
- **Sources:** `training:prepress-designer-training-v1`, `case-study:sarrah-sayami`, `skill:peppermint-art-director`

### 4.19 Combinations

#### PR2-COMBO-01 · More than two finishes on one side

**CONFIRM** · confidence: house-verified · confirm with: hank

- **Applies to:** 3+ finishes on one face
- **Customer line:** "Three or more finishes on one side are possible, but each adds a pass, so we confirm the order and registration."
- **Internal:** Order of operations: print, foil, emboss/deboss, spot UV, die cut, edge paint. Each pass adds +/-0.5 mm registration risk.
- **Params:** `{"order": ["print", "foil", "emboss_deboss", "spot_uv", "die_cut", "edge"]}`
- **Sources:** `sn_rule:R27`, `house-spec`, `training:prepress-designer-training-v1`

#### PR2-COMBO-02 · Restraint beats a pile-on

**STEER** · confidence: house-verified

- **Applies to:** specs stacking 4+ premium techniques
- **Customer line:** "The strongest cards usually lean on one or two techniques, so we'd suggest picking the one that carries your idea."
- **Internal:** Taste steer only (creative skill: Maximalist Luxury Pile-On). Never block; one line.
- **Sources:** `skill:peppermint-creative-art-direction`, `skill:print-peppermint-qc (gate 3)`

#### PR2-COMBO-03 · Thermography

**CONFIRM** · confidence: needs-Austin · confirm with: austin

- **Applies to:** thermography requests
- **Customer line:** "Raised thermography is a glossy raised ink that works on uncoated paper; we confirm availability for your stock."
- **Internal:** CONFLICT C-06: QC skill says 'not sold, house product is raised spot UV', yet the TuBee revised quote offered raised clear thermography on 16pt cotton. Until Austin rules: CONFIRM, and steer to clear foil or raised UV per stock.
- **Sources:** `skill:print-peppermint-qc`, `case-study:tubee`

### 4.20 Quick Ship

#### PR2-QS-01 · Quick Ship (US trade line) menu limits

**FIX** · confidence: house-verified · default fix: `route_to_studio_or_adjust`

- **Applies to:** Quick Ship products
- **Customer line:** "Our fastest line has a fixed menu, so a few combinations (like raised foil with rounded corners) move to the Studio line."
- **Internal:** 20pt soft-touch raised foil: 1 or 2 sides, no rounded corners. Raised foil + raised UV on one side: back becomes plain print. 18pt silk flat foil: both sides, optional flat spot UV, rounded corners OK, 500 min, white core edges. True black stock / edge foil only via custom (~3 weeks). Never name 4over to customers. Deadline fallback: when a specialty build cannot make the date, offer Quick Ship as a parallel order (memory).
- **By vendor:** china_trade: n/a; us_trade_line: applies; boutique_local: n/a
- **Sources:** `memory`

## 5. Mapping to the live rule table

`sn_feasibility_rules` (H01–H04, R00–R32) → v2. 'changed' = keep the row, update verdict/params/text as described in the v2 rule. Where a 'kept' law had verdict `fail` (R01, R04, R08, R11, R13, R14, R19), v2 keeps the prohibition as `never_sell_as_requested` and adds the auto-fix, so the engine repairs the spec instead of stopping the sale.

| sn rule | v2 rule(s) | Status |
|---|---|---|
| H01 | PR2-LAW-01 | kept |
| H02 | PR2-LAW-02 | kept |
| H03 | PR2-EDGE-01 | kept (absorbs R15 retirement) |
| H04 | PR2-LAW-03 | kept |
| R00 | PR2-SUB-06 | changed (fail -> CONFIRM catch-all) |
| R01 | PR2-IMP-01 | kept |
| R02 | PR2-UV-01 | changed (fail -> FIX clear foil) |
| R03 | PR2-FOIL-05 | changed |
| R04 | PR2-FOIL-01, PR2-FOIL-02 | changed; new (split from R04) |
| R05 | PR2-FOIL-06 | kept |
| R06 | PR2-RAISED-03 | changed |
| R07 | PR2-FOIL-08 | changed (fail -> STEER) |
| R08 | PR2-EDGE-04 | kept |
| R09 | PR2-IMP-05 | changed (fail -> STEER) |
| R10 | PR2-LP-03 | changed (fail -> STEER) |
| R11 | PR2-CODE-01 | kept |
| R12 | PR2-CODE-03 | kept |
| R13 | PR2-LP-01 | kept |
| R14 | PR2-EDGE-02 | kept |
| R15 | PR2-EDGE-01 | retire — Already inactive (Edge Painting Caliper Law); absorbed by PR2-EDGE-01. |
| R16 | PR2-EDGE-07 | changed (conditional -> INFO, pending Austin) |
| R17 | PR2-EDGE-06 | kept |
| R18 | PR2-CON-02 | kept |
| R19 | PR2-METAL-01 | kept (tier BLOCK) |
| R20 | PR2-METAL-02 | changed (params added) |
| R21 | PR2-GEN-01 | changed |
| R22 | PR2-LP-04, PR2-SUB-01 | changed (split) |
| R23 | PR2-SUB-03 | changed (conditional -> STEER) |
| R24 | PR2-FOIL-04 | kept |
| R25 | PR2-IMP-03 | changed (conditional -> STEER) |
| R26 | PR2-PKG-01 | kept |
| R27 | PR2-COMBO-01 | kept |
| R28 | PR2-FOIL-13 | kept |
| R29 | PR2-CUT-01 | kept |
| R30 | PR2-CUT-03 | changed |
| R31 | PR2-LP-07 | kept |
| R32 | PR2-PLAS-02 | changed |

**New in v2 (no live row):** 53 rules: PR2-FOIL-02, PR2-FOIL-03, PR2-FOIL-07, PR2-FOIL-09, PR2-FOIL-10, PR2-FOIL-11, PR2-FOIL-12, PR2-FOIL-14, PR2-RAISED-01, PR2-RAISED-02, PR2-RAISED-04, PR2-RAISED-05, PR2-RAISED-06, PR2-UV-02, PR2-UV-03, PR2-LP-02, PR2-LP-05, PR2-LP-06, PR2-LP-08, PR2-IMP-02, PR2-IMP-04, PR2-IMP-06, PR2-IMP-07, PR2-IMP-08, PR2-IMP-09, PR2-CON-01, PR2-CON-03, PR2-EDGE-03, PR2-EDGE-05, PR2-EDGE-08, PR2-EDGE-09, PR2-EDGE-10, PR2-SUB-02, PR2-SUB-04, PR2-SUB-05, PR2-CUT-02, PR2-CUT-04, PR2-CUT-05, PR2-CUT-06, PR2-CODE-02, PR2-CODE-04, PR2-METAL-03, PR2-METAL-04, PR2-PLAS-01, PR2-PLAS-03, PR2-PKG-02, PR2-WED-02, PR2-WED-03, PR2-FILE-01, PR2-FILE-02, PR2-COMBO-02, PR2-COMBO-03, PR2-QS-01.

## 6. Conflicts

Every place the sources disagree, with a recommended resolution. **Austin** = needs a decision.

| ID | Topic | Where they disagree | Recommended resolution | Austin |
|---|---|---|---|---|
| C-01 | Foil minimum line | **RESOLVED 2026-10-08 (Austin, on the production partner's answer): v2 = target 0.15 mm, floor 0.1 mm for lines; gaps 0.25 / 0.15 mm (draft); raised 0.3 / 0.17 mm.** History: house law 0.6 mm (house-spec, memory, R04) vs QC skill house-minimums (per-series 0.25-0.6 pt, 0.5 pt floor), creative-art-direction skill (0.5 pt lines, 5 pt type), old visualizer prompt (0.5 pt / 6 pt), LIVE printpeppermint.com foil-artwork-preparation guide (still says 1 pt positive / 1.5 pt reversed); web: Boxcar 0.25 pt, Suttle-Straus 0.5 pt, FSEA 2 pt rules, Chinese factories <=0.1 mm. | v2 numbers replace 0.6 mm everywhere. Update the QC skill house-minimums.md, creative-art-direction skill, house-spec.ts, sn_feasibility_rules R04/PR2-FOIL-02/PR2-RAISED-01 and the live guides (Lovable sweep). | done (Austin 8 Oct) |
| C-02 | Edge paint caliper | Law: no caliper minimum (H03, house-spec) vs QC house-minimums ('32pt+, 48pt statement'), authoring-brief research notes ('needs 32pt+'), house-spec-sweep prompt table (still 32 pt), old visualizer prompt ('edge paint/foil requires 32pt'), 4over4 DIY guide (32pt). Jukebox paints any thickness. | Law stands for paint. Fix the stale docs. Keep a separate STEER for edge FOIL/gilding (32pt practical, 48pt preferred), which the law explicitly excludes. | no |
| C-03 | Edge paint + rounded corners | house-spec and designer training: square corners, straight cuts only; memory law is about gilt/gold edges. But published case studies Capra Bank (32pt soft-touch, painted PMS 654 edge, rounded corners) and Charlie's Heating & Cooling (rounded, copper painted edges), the live custom-edge-finishing configurator (rounded corners toggle with edge paint and edge foil), and Jukebox (paints circular cards) show it is done. | Recommend: edge PAINT + rounded corners = CONFIRM (sell and flag); edge FOIL/gilding + rounded = FIX to square (law R08). Remove the rounded toggle from the configurator when edge foil is selected. | **yes** |
| C-04 | Emboss on soft-touch | Law R01/memory: no emboss/deboss on soft-touch or laminate. Published case study 'charlies-heating-cooling-copper-foil-soft-touch' says 16pt charcoal soft-touch with 'the cheetah repeated as a blind emboss on the reverse'. | Law stands. Austin to verify whether that job was really embossed (e.g. a duplex uncoated back ply) or the copy is wrong; correct the case study either way. | **yes** |
| C-05 | Edge paint on laminated stock | R16 conditional (DB flags conflict=true) vs shipped/published soft-touch painted-edge jobs (Capra Bank, Charlie's) and 4over4 gilding on 32/48pt silk and velvet laminated. | Downgrade to INFO (sell freely). Austin to confirm. | **yes** |
| C-06 | Thermography | QC house-minimums: 'Thermography not sold; the house product is raised spot UV'. TuBee case study: revised quote option 2 was 'raised clear thermography' on 16pt cotton. | Decide whether thermography is on the menu (useful: it is the raised-gloss option that works on uncoated). Until then CONFIRM (PR2-COMBO-03). | **yes** |
| C-07 | Foil next to ink: gap or overlap | house-spec: knock out ink and design a 1 mm gap, not a butt join. R03 customer text: 'one is knocked out under the other with a hair of overlap'. FSEA: foils kiss-fit/butt, don't trap next to foil. Boxcar: traps foil to all other methods. | Default 1 mm designed gap; contact (butt or 0.1-0.3 mm kiss fit) only when the design needs it, as CONFIRM. Rewrite R03's text. Austin to confirm the contact tolerance with Hank. | **yes** |
| C-08 | Foil-to-foil trapping | House (memory, pp_trap.py): trap 0.3 mm on shared edges. FSEA: do not trap next to foils; butt/kiss fit. | House-verified practice wins (0.3 mm trap). No change. | no |
| C-09 | Foil on laminates, UV and coatings | House: hot foil on soft-touch/silk is core product (Hank benchmarks). FSEA/Owosso: UV coatings and some laminations are hard to stamp; one web tip says avoid coated papers. Chinese packaging source: gloss laminate needs special foil (+20-30%). Live foil-combinations guide and old visualizer prompt: foil does not adhere on spot UV. | Matte/soft-touch laminate OK; foil over spot UV/varnish never (auto-separate); gloss laminate CONFIRM (PR2-FOIL-10). | no |
| C-10 | Foil on cotton | FSEA: cotton and porous papers dull certain foils; holographic only on smooth stock. House: foil on cotton is a best seller (45 Hank quotes). | House wins; add holographic-on-smooth STEER only (PR2-FOIL-11). | no |
| C-11 | Letterpress type and reverse minimums | House 7 pt / 10 pt reversed / 0.15 mm lines. Boxcar 6 pt / 12 pt reversed / 0.25 pt lines / dots >= 1-1.25 pt. QC skill (older): 8 pt. | Keep house; add 12 pt reversed for thin faces and a 0.35 mm dot minimum (PR2-LP-02). | no |
| C-12 | Letterpress floods: tier and threshold | R10 verdict fail, maxCoveragePct 30 (provisional) vs house-spec 13 cm^2 (2 in^2) per solid vs Boxcar: solids > 1/2 in show paper texture (a look many like). | STEER, per-solid 13 cm^2 with 30% total as secondary. Austin to approve the downgrade from fail. | **yes** |
| C-13 | Cutting tolerance | house-spec +/-0.8 mm vs R30 text 'about 1/16 in' (1.6 mm) vs 4over4 1/16 in. | Per vendor profile: China +/-0.8 mm, US trade line +/-1.6 mm. Rewrite R30 text. | no |
| C-14 | Foil type minimum | House 7 pt (8 rec.) vs Boxcar/FSEA 8 pt vs Rise & Shine 6 pt vs creative skill 5 pt. | Keep house; purge the 5 pt figure from the creative skill. | no |
| C-15 | Small type in black foil | R24 minCapMm 2.5 flagged provisional; no other source. | Keep 2.5 mm cap height as FIX threshold. Austin to confirm the number. | **yes** |
| C-16 | Emboss caliper and show-through | House 16pt minimum, 32pt for no show-through. Old visualizer: 'thinner than 32pt shows through, recommend 32pt+'. QC: 'clean past ~16pt'. TuBee call: thinner stock gives more emboss height. Web: depth up to ~2.5x caliper. | 16pt min; show-through becomes a STEER/INFO (PR2-IMP-03), duplex as the fix. | no |
| C-17 | Taste rules coded as 'fail' | R07 (dark foil on dark stock) and R09 (blind deboss on black) are verdict=fail, but memory frames them as 'reads as sheen' / 'not viable for contrast', i.e. taste and legibility. | Downgrade both to STEER; escalate to FIX only when the element must be read (contact info, QR). Austin to approve. | **yes** |
| C-18 | White on dark: ink or foil | Internal steer (quoting.md): no opaque ink passes on specialty card work, use pigment foil. house-spec CMYK row: 'Use foil or white ink' on dark stock. Case studies: white ink on soft-touch (Charlie's) and on frosted PVC (Fandom). | Paper specialty cards: pigment foil (PR2-FOIL-13). Plastic and coated digital products: white ink allowed. | no |
| C-19 | Letterpress substrate | R13 'soft uncoated sheet' vs old visualizer 'letterpress only works on cotton'. | R13 wording is right (smooth uncoated works); retire the 'cotton only' line. | no |
| C-20 | Foil knowledge-base text | sn_finish_kb foil.hot_metallic: 'It sits in the paper, not on it.' House foil guide and every die maker: foil is a film bonded on the surface (with a slight bite on soft stock). | Rewrite the KB fact: 'A metal film pressed onto the surface with heat; on soft stock it leaves a slight bite.' | no |
| C-21 | Spot UV on cotton in the configurator | Law R02 vs live custom-edge-finishing configurator note: 'On cotton... the effect will be softer and more subtle' (it sells UV on cotton). | Configurator must apply PR2-UV-01 (swap to clear foil) instead of selling UV on cotton. | no |
| C-22 | Edge foil + rounded corners in the configurator | Law R08 vs live configurator example 'Cotton 48pt, Edge Foil Gold... Rounded Corners +$35'. | Disable rounded corners when edge foil is selected (or auto-switch to edge paint + CONFIRM). | no |
| C-23 | Magnesium die life and reorders | FSEA: magnesium 1k-5k impressions; Owosso: tens of thousands with care; UEI: short runs. China trade uses magnesium/zinc by default and remelts. | Fine for 100-1,000-card jobs. Austin to decide whether dies are kept for reorders (affects the reorder setup fee promise). | **yes** |
| C-24 | Foil gap on very thick stock | House gap v2: target 0.25 mm, floor 0.15 mm (draft, 8 Oct; was 0.6 mm). Boxcar/FSEA: space between foil lines >= half the stock caliper (48pt -> 0.6 mm; 64pt -> 0.8 mm). | Keep the v2 gap numbers; keep an advisory CONFIRM for 48pt+ builds with gaps under half the caliper (PR2-FOIL-02). Ask the production partner with the gap question (asked 8 Oct). | **yes** |
| C-25 | Raised UV coverage | R02 param smallCoveragePct 10 (meaning unclear) vs Primoprint <30% (cards stick) vs Flexpress ~25%. | STEER at 30% (PR2-RAISED-05); drop the unexplained 10% param or document it. | no |

## 7. The foil handbook

Searched Google Drive for foil/handbook/stamping/embossing/FSEA/Kurz/die/letterpress/troubleshooting/dwell/counter die. No FSEA or Kurz/API handbook PDF found (only proofs, masks, a 'kurz-colorit foils' swatch folder with 3 JPGs, paper swatch PDFs). Substitute: the FSEA 'Designer's Guide to Foil Stamping & Embossing' PDF found on the web and used as a source. If Austin can name the file or send it, its numbers should be checked against sections 4.2 to 4.7.

## 8. Web sources

- http://support.primoprint.com/en/articles/1538308-raised-spot-uv-file-setup
- https://columbinelabel.com/foil-stamp-printing-process/
- https://corkindustries.com/uv-inks-coatings-offer-advantages-when-foil-stamping/
- https://d3sqrs7mqq4a60.cloudfront.net/production/public/2018-02/Embossing_and_Foil_Stamping_Tips.pdf
- https://heyijiapack.com/news/read-18810.html
- https://platecrafters.com/when-the-impression-matters-choosing-the-right-die-for-foil-stamping/
- https://printninja.com/foil-stamping-setup-guide/
- https://printshop.paperlust.co/blog/foil-stamping-explained
- https://qrcodekit.com/guides/size-of-qr-code-for-print/
- https://riseandshinepaper.com/how-we-print/foil-stamping/
- https://riseandshinepaper.com/how-we-print/white-ink-printing/
- https://scodix.com/printing-techniques-create-sense-of-luxury/
- https://smartpress.com/support/product-faq/raised-uv-printing-faq
- https://universalengraving.com/product-pages/sheet-fed-dies/brass
- https://universalengraving.com/the-ultimate-guide-to-hot-stamping-dies
- https://www.4over4.com/guide/how-to-make-painted-edge-business-cards
- https://www.4over4.com/guide/what-are-duplex-business-cards-and-when-to-use-them
- https://www.4over4.com/help/industry/how-accurate-is-cutting-and-die-cutting-on-printed-products
- https://www.4over4.com/service/edge-gilding
- https://www.boxcarpress.com/blog/checking-line-thicknesses/
- https://www.boxcarpress.com/designing-for-foil-stamping/
- https://www.boxcarpress.com/letterpress-design-tips/
- https://www.briarpress.org/46231
- https://www.briarpress.org/6325
- https://www.chinabookprinter.com/how-to-prepare-files-for-embossing/
- https://www.flexpress.co.uk/spot-uv-guide/
- https://www.jukeboxprint.com/blog/design-on-the-edge
- https://www.kluge.biz/wp-content/uploads/2015/10/FSEA-The-Designers-Guide-to-Foil-Stamping-Embossing-US.pdf
- https://www.owosso.com/faq_cat/tech-tips/
- https://www.printpeppermint.com/finishes/edges/foiled-edge
- https://www.printpeppermint.com/guides/foil/foil-artwork-preparation
- https://www.printpeppermint.com/guides/foil/foil-combinations
- https://www.printswell.com/hubfs/Foil%20Setup%20Guide%202025.pdf
- https://www.suttle-straus.com/blog/how-to-design-print-materials-for-foil-stamping
- https://www.swiftprinting.com/swift-times/metal-business-cards-qr-guide-2026

House sources: `house-spec` = claude/house-spec/house-spec-v1.md; `memory` = project memory production-rules.md and quoting.md; `sn_rule:X` = live sn_feasibility_rules row; `sn_finish_kb:X` = live sn_finish_kb row; `skill:X` = Claude skill; `case-study:X` = claude/case-studies-2026-09-29 and published case studies; `training:X` = claude/training.