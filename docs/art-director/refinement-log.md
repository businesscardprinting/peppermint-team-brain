# Art Director — refinement log

Human review findings on vector-tool output. Each item names the pipeline step it maps to and the fix. Recurring items get promoted into the `peppermint-art-director` skill and the `pp_*` scripts.

Steps: build/typesetting · pp_clean · pp_preflight · pp_fix · separations · delivery

## Approval gate (Austin, 2026-10-04): nothing becomes law without Austin
Human feedback goes into **Proposed** below, quoted as the reviewer wrote it, with the reviewer's name and source. It only moves to **Approved rules** (and into the skill, the scripts or the House Spec) after Austin approves that specific item. Feedback can be ill-informed or insightful, and Austin decides which. Every proposal also notes whether it conflicts with House Spec v1.

Feedback entry points (all feed Proposed):
1. Austin (founder): taste and final say.
2. Staff: designers (Aurora, Everton/Tom) for precision and file cleanliness; Francis for vendor handoff.
3. Customers: revision requests, complaints, reprints.
4. Vendors and press results: what actually printed (QC photos, reprint reasons).

## Open reviews
- 2026-09-30 — PP-2026-0729 Lintel Partners card (8 SVGs) sent to Tom (tomborbaprint@gmail.com). Gmail thread 1a0f3eb80e4672de. No reply after 72 h.
- 2026-10-04 12:31 UTC — **Lintel resent to Tom** in the same thread (msg 1a106e646ef9c744), "maybe we had your email wrong". **Done 2026-10-05 19:01 UTC** (Gmail 1a10d7199e9a4ddb, ISSUES). See P-17 to P-19.
- 2026-10-04 12:31 UTC — **Aurora** (auroramariagc@fastmail.com), first-day brief, Gmail thread 1a106e607761ba13, cc Francis. Covers:
  - Lintel check: 9 questions, including taste ratings. **Done 2026-10-05 18:26 UTC** (Gmail 1a10d5162d63cef5, ISSUES.docx). See P-12 to P-16. Q3 (trap), Q6 (inks/Pantone U) and part of Q4 weren't answered.
  - PP-2026-0754: print-ready vector package from the March PP-2026-0048 files, plus a MAINTENANCE raised-UV judgment. **Delivered 2026-10-06 07:12–07:14 UTC** as internal notes on the order (msgs 67d0619f zip, 16ea4abe .ai, 00eaeb0b). She put full-logo UV on HOLD and offered an icon-only version B. See P-20 to P-22. **v02 delivered 2026-10-06 13:44 UTC** (msg 8ee914b4) after Austin's "repeat March" call: mask A active, B retired, PAY-ATTENTION flag, page-group and UV /F1 fixes. See P-27 to P-29. No bot print build exists to compare against.
  - PP-2026-0752: gold-mask check (autopilot inbox note ab6c0c56). **Done 2026-10-05 14:09 UTC** (msg 0bc9d8c2). See P-1 to P-4. **Follow-up check of gold plate v01 + proof v1** (Cowork ask e373eb74): partial reply 2026-10-06 07:56/07:59 UTC (msgs a604e65f, 3c72063c), see P-23 to P-25. **CMYK review copy + registration overlay checked 2026-10-06 13:18 UTC** (msg 27f56bff): boxes match, overlay aligned, bleed accepted; no embedded ICC, see P-26. Still open: vendor checks, Daniel's approval, and Q1 (print-simulation taste), which she hasn't answered.
  - Masters QA: PP-2026-0756 and PP-2026-0744 v2. **Done 2026-10-05 15:18–15:19 UTC** (msgs 7d2bed8a, 08de14aa). See P-5 to P-11.
  - Not told this is a comparison: a bot builds 0754 in parallel and Austin compares both.
- A cloud listener watches both threads and reports to Austin. It writes findings here as **Proposed** only.

## Proposed (awaiting Austin)
Full capture and pixel verification for P-1 to P-4: `claude/designer-reviews/2026-10/aurora-0752-goldmask-0bc9d8c2-be1d-43bf-823c-0b9449731f9b.md`

- **P-1** · 2026-10-05 · Aurora · PP-2026-0752 (gold mask, separations)
  - Finding: "Restored missing right blue-scarf gold curves."
  - Verdict: AGREE, verified. About 9.2k px of gold added at x 3820–4210, y 3840–4085. In the bot's flagged swirl zone, gold went from 791 px to 2,951 px.
  - Proposed: the pixel classifier misses thin gold curves on a saturated blue ground. Option A: add a hue-specific recall pass (gold-on-blue) to the classifier. Option B: always list "thin gold on saturated ground" zones for the designer check. No House Spec conflict.
  - STATUS: awaiting Austin
- **P-2** · 2026-10-05 · Aurora · PP-2026-0752 (gold mask, separations)
  - Finding: "corrected two robe medallions" (also "Preserved the sleeve repairs").
  - Verdict: AGREE, verified. +2,560 / −276 px in the medallion zone the bot had flagged as uneven. +559 px on the left sleeve medallion.
  - Proposed: the bot's own "unsure" list was accurate. Keep the habit of naming unsure regions with coordinates in every designer-check note (it pointed her straight at the fixes). Possible script add: symmetry/radial completion for repeated ornaments. No House Spec conflict.
  - STATUS: awaiting Austin
- **P-3** · 2026-10-05 · Aurora · PP-2026-0752 (gold mask, pp_clean / separations)
  - Finding: "removed identified non-gold fragments and dark crown-outline pixels."
  - Verdict: AGREE, verified. About 9.8k px removed, mostly in the crown and the right upper ornaments. This matches the bot's own request for a slight choke where gold meets dark outlines.
  - Side effect, listener observation: her cleanup left 96 islands under 40 px (34 single-pixel) in the crown.
  - Proposed:
    - (a) by default, choke gold 1–2 px where it abuts dark painted outlines;
    - (b) run a despeckle (drop islands under ~10 px) on any human-edited mask before vectorising or plating.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-4** · 2026-10-05 · Aurora · PP-2026-0752 (preflight, House Spec gap)
  - Finding: "Please confirm that the finest metallic lines and gaps will reproduce on the textured uncoated stock before proof approval. Approval remains on hold."
  - Verdict: AGREE, a real open risk. On her mask ~3% of stroke length and ~2.6% of gaps are under 0.15 mm (autopilot measurement, msg 644c5498). Now with Francis for the vendor.
  - Proposed: House Spec v1 has **no row for metallic spot ink**. It only covers hot foil (0.6 mm) and CMYK (0.1 / 0.2 mm). Once the vendor answers, Austin decides whether to add a "Metallic ink (offset/digital), coated vs uncoated" row with line and gap minimums.
    - Don't borrow the foil 0.6 mm rule by default: it would cut about a third of this design's detail.
    - Related mismatch: House Spec §1 asks for vector or 1200 ppi line-art masks. Our designer briefs and the autopilot asked for a 346 ppi TIFF on the art's native canvas.
  - Conflict: a gap in House Spec, not a contradiction.
  - STATUS: awaiting Austin

Full capture for P-5 to P-11: `claude/designer-reviews/2026-10/aurora-0756-masters-qa-7d2bed8a-47bc-4c2e-9e97-47c1a321ae77.md` and `claude/designer-reviews/2026-10/aurora-0744-v2-masters-qa-08de14aa-2c1c-43ec-9c9c-272197f30724.md`

- **P-5** · 2026-10-05 · Aurora · PP-2026-0756 (preflight, foil type)
  - Finding: "The foil tagline has strokes around 0.21 mm, below the 0.6 mm house minimum."
  - Verdict: DISAGREE as stated. House Spec routes type to the type rows (7 pt positive foil), and the tagline is 7 pt sans. Next to it is a real miss: the titles are ~6.2 pt in foil, under the 7 pt floor. Our pressman passed them on "≥ 6 pt", a number that isn't in House Spec.
  - Proposed:
    - (a) pp_preflight / Pressman check foil type against House Spec 7 pt, not 6 pt.
    - (b) Austin clarifies whether "any hairline that behaves like a line is held to 0.6 mm" applies to strokes inside small type. Aurora read it that way.
  - Conflict: the bot conflicts with House Spec; the Spec wording is ambiguous.
  - STATUS: awaiting Austin
- **P-6** · 2026-10-05 · Aurora · PP-2026-0756 (separations, combination die)
  - Finding: "The deboss includes the small titles and tagline, below the published 10 pt minimum."
  - Verdict: AGREE, verified. The DEBOSS plate = foil art 1:1 (package msg 5bbae210). The bot flagged the same thing but fixed it with a vendor note, not on the plate.
  - Proposed: when foil and deboss share a combination die, build the DEBOSS plate without anything under the §4 minimums (type < 10 pt, stroke < 0.5 mm, gap < 1 mm). Write the "foil bite only" split into the plate files, not just the handoff note. The order is in `production` status, and the package was held for Aurora's OK.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-7** · 2026-10-05 · Aurora · PP-2026-0756 (delivery format)
  - Finding: "Named spot colours and overprint settings also need verification in the final production exports."
  - Verdict: UNSURE. The plates are DeviceGray K100 masks, one file per process, not PDF/X-4. That matches AR-1, but House Spec §1 still asks for one named spot swatch per operation, set to overprint, with PDF/X-4 preferred.
  - Proposed: Austin reconciles House Spec §1 with AR-1. For example: the plate filename carries the reserved swatch name, and an optional X-4 with named separations goes out when a press asks.
  - Conflict: House Spec §1 vs AR-1.
  - STATUS: awaiting Austin
- **P-8** · 2026-10-05 · Aurora · PP-2026-0744 (preflight, foil lines + type)
  - Finding: "The serif hairlines are too fine; I would use a sturdier weight or carefully strengthen the outlines, then check the counters, spacing, borders and ornaments against the foil minimum."
  - Verdict: AGREE, and understated.
    - Cormorant body at 8–10 pt fails the 12 pt high-contrast-serif foil floor.
    - v2 rules (0.54–0.56 pt = 0.19–0.20 mm) and frame lines (0.6–0.9 pt = 0.21–0.32 mm) are about ⅓ of the 0.6 mm floor.
    - The autopilot checked against the retired "0.25 pt metallic floor".
    - Alyssa was told in the v1 email that 0.55 pt is "just over the finest line foil stamps cleanly".
    - The order is still awaiting approval.
  - Proposed:
    - (a) Autopilot proof builds and pp_preflight read House Spec v1 numbers only, with no legacy floors.
    - (b) Austin picks the 0744 path: v3 (Medium weight or ≥ 12 pt and rules to 0.6 mm) or a documented, press-confirmed exception.
  - Conflict: the bot output conflicts with House Spec; Aurora is aligned.
  - STATUS: awaiting Austin
- **P-9** · 2026-10-05 · Aurora · PP-2026-0744 (QR placement)
  - Finding: "The decorative rules leave approximately 1.6–1.9 modules clear above the QR codes instead of four. The spacing needs adjustment."
  - Verdict: AGREE, verified. With 0.768 mm modules, the clearances are 1.55 modules (Hayloft Glow), 1.90 (Hunt Lodge) and 1.95 (Stable Whites). The neighbour is reflective foil, and the QR is a lower-contrast gold. The colour-step fallback ("slightly larger QR") would cut clearance further.
  - Proposed: add a QR row to House Spec, e.g. minimum module size and a quiet zone of 4 modules (ISO) or a stated house minimum, with foil neighbours counted as intrusions. Have pp_preflight measure it.
  - Conflict: a gap in House Spec, not a contradiction.
  - STATUS: awaiting Austin
- **P-10** · 2026-10-05 · Aurora · PP-2026-0744 (colour step)
  - Finding: "The gold ink is still marked TBC. Confirm the colour and test scanning on the actual stock before production."
  - Verdict: AGREE, already planned. The gold ladder plus the 3+ phone scan test on 32pt silk are in msg 8f942d9f.
  - Proposed: no rule change. This is confirmation only.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-11** · 2026-10-05 · Aurora · PP-2026-0744 (taste)
  - Finding: "Hayloft Glow feels more crowded than the other backs and would benefit from more breathing room."
  - Verdict: UNSURE (taste), but the geometry supports it. Hayloft Glow has the tightest QR clearance (1.19 mm), and its QR was already nudged 0.8 mm. Fixing P-9 will probably touch this layout anyway. Any visible change goes to Alyssa as v3.
  - Proposed: no rule. Austin's taste call, folded into the P-8/P-9 decision.
  - No House Spec conflict.
  - STATUS: awaiting Austin

Full capture for P-12 to P-16: `claude/designer-reviews/2026-10/aurora-lintel-1a10d5162d63cef5.md`

- **P-12** · 2026-10-05 · Aurora · PP-2026-0729 Lintel (delivery format, separations)
  - Finding: "OXBLOOD and INK are RGB fills rather than named spot colours · Define both as named spot-colour swatches … · blocker". Also: "Supply corrected vector PDFs with named spot inks preserved, outlined text, matching black separation PDFs and a separate colour preview, using the printer's required PDF preset."
  - Verdict: AGREE vs House Spec §1 ("named Pantone spot swatches for spot ink; no RGB", PDF/X-4 preferred). The SVG + RGB print files carry no named separation; the press-usable separations are only the B/W `plate_*.svg` files (AR-1 pattern). This is the second reviewer catch of this kind after P-7.
  - Proposed: the letterpress/spot delivery package adds a PDF/X-4 with named spot separations (OXBLOOD / INK / BRONZE, or the Pantone U names once chosen) next to the AR-1 plates, built by `pp_plates.py` or the build script. Decide together with P-7.
  - Conflict: pipeline output vs House Spec §1. Aurora is aligned with the Spec.
  - STATUS: awaiting Austin
- **P-13** · 2026-10-05 · Aurora · PP-2026-0729 Lintel (pp_preflight, letterpress type)
  - Finding: "M in MARKET · An inside gap was manually measured at approximately 0.22 mm, below the printer's 0.3 mm gap minimum · Confirm the measurement and reproduction risk with the printer … · should fix"
  - Verdict: UNSURE, partly agree. The bot flagged the same M crotches at 0.25–0.28 mm ("gap will plug") and judged them inherent to Inter's M at 600 and 700. An acute crotch narrows to zero at its vertex, so any reading depends on where it's taken. The pillars are 7.8 pt, above the 7 pt letterpress type floor.
  - Proposed: Austin decides whether House Spec §3 gets the same sentence §2 has ("type is governed by the type rows"), or a stated way to measure glyph crotches (e.g. width at a set depth from the vertex). The bot and the designer would then measure the same way. Also consider an isolated-dot minimum for letterpress (see P-15).
  - Conflict: a gap in House Spec §3, not a contradiction.
  - STATUS: awaiting Austin
- **P-14** · 2026-10-05 · Aurora · PP-2026-0729 Lintel (review process, delivery)
  - Finding: "Outlined text prevents confirmation of the original fonts and point sizes · Obtain the editable source or documented typography details … · blocker"
  - Verdict: DISAGREE that it's a file blocker: House Spec §1 requires outlined or embedded fonts, and the build notes record face, size and tracking for every element. AGREE it's a process gap: the review brief didn't include that table, so she couldn't verify sizes.
  - Proposed: every designer-review brief and every press package with outlined type includes the build's type-spec table (element · face · weight · size · tracking). Optionally ship a live-text PDF for checking only.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-15** · 2026-10-05 · Aurora · PP-2026-0729 Lintel (preflight, letterpress dots)
  - Finding: "Selected email full stop measures approximately 0.35 × 0.35 mm. Above the positive-line minimum; confirm isolated-dot reproduction with the press."
  - Verdict: AGREE. The bot flagged the same "isolated specks" (~0.08 mm²). House Spec §3 has no isolated-dot row.
  - Proposed: no change now. If Hank's press result shows dots dropping, Austin adds a letterpress isolated-dot minimum (area or diameter) to §3.
  - Conflict: a gap in House Spec, not a contradiction.
  - STATUS: awaiting Austin
- **P-16** · 2026-10-05 · Aurora · PP-2026-0729 Lintel (taste)
  - Finding: Composition 4/5, hierarchy 4/5, type setting 3/5, client readiness 3/5. "Keep the overall layout and restrained palette. … confirm contact-line readability with a print at actual size."
  - Verdict: UNSURE (taste). Her lower scores come from production items (the M, the dots), not from spacing she disliked. She proposed no layout change.
  - Proposed: no rule. Possible habit for Austin to weigh: an actual-size print check for any card with type at or under 7.5 pt.
  - No House Spec conflict.
  - STATUS: awaiting Austin

Full capture and file measurements for P-17 to P-19: `claude/designer-reviews/2026-10/tom-lintel-1a10d7199e9a4ddb.md`

- **P-17** · 2026-10-05 · Tom/Everton · PP-2026-0729 Lintel (build/typesetting, margins)
  - Finding: "Back — 'philip@lintelpartners.co' and 'lintelpartners.co' — The text crosses the 6.6 mm safe-area margin by approximately 0.131 mm on most letters, while the descender of the 'p' crosses it by approximately 0.64 mm — Move the contact line up slightly."
  - Verdict: AGREE on the measurement, verified on the files (0.100–0.134 mm; p descenders 0.640 mm). DISAGREE that it's a safe-area issue: 6.6 mm is the build's design margin from our brief, and House Spec §1 safety is 3 mm, so the closest ink is 5.96 mm from trim. UNSURE on the fix, because whether descenders may hang below the bottom margin is a convention call.
  - Root cause: `build.py` puts the bottom baselines at 6.5 mm from trim, not on the 6.6 grid line. Left, right and top sit exactly at 6.6.
  - (His quote says "philip@"; the file correctly reads "phillip@".)
  - Proposed:
    - (a) the build script snaps the bottom baselines exactly to the margin;
    - (b) Austin picks a house convention: baseline on the margin with descenders allowed below, or descenders clear of the margin;
    - (c) designer briefs state "design margin X mm; House Spec safety 3 mm" so reviewers don't treat a grid margin as safety.
  - No House Spec conflict (the brief was ambiguous).
  - STATUS: awaiting Austin
- **P-18** · 2026-10-05 · Tom/Everton · PP-2026-0729 Lintel (build/typesetting, margins)
  - Finding: "Front — 'MANAGING PARTNER' — The text crosses the 6.6 mm safe-area margin by approximately 0.1 mm — Move it up slightly."
  - Verdict: AGREE on the measurement, verified (0.100–0.122 mm, 6.48 mm from trim). DISAGREE that it's a safe-area issue. Same root cause as P-17. Caps have no descenders, so a 0.1 mm move puts it exactly on the grid.
  - Proposed: covered by P-17 (a). No separate rule.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-19** · 2026-10-05 · Tom/Everton · PP-2026-0729 Lintel (delivery, outlined type)
  - Finding: "The fonts and objects are outlined/grouped as compound paths. From my check, this does not appear to be an issue for production, but I wanted to flag it for awareness."
  - Verdict: AGREE. House Spec §1 requires outlined or embedded fonts. This contrasts with Aurora's P-14, where she called outlined type a blocker. Two reviewers split on the same point, which supports P-14's process fix (send the type-spec table with every review).
  - Proposed: no rule beyond P-14.
  - No House Spec conflict.
  - STATUS: awaiting Austin

Full capture and file measurements for P-20 to P-22: `claude/designer-reviews/2026-10/aurora-0754-printready-67d0619f-30f9-4cf4-a193-7725742499b6.md`

- **P-20** · 2026-10-06 · Aurora · PP-2026-0754 MG Capital (preflight, raised UV / proof promises)
  - Finding: "0.67 pt is NOT enough for the house raised-UV minimum of 0.6 mm = 1.701 pt. CAPITAL also contains thin strokes. … A is therefore HOLD for UV and needs vendor-approved exception or a revised design/coverage decision."
  - Verdict: AGREE, verified on her mask. MAINTENANCE: cap height 1.65 mm, stroke ≈ 0.24 mm, gaps 0.17 mm. CAPITAL thin strokes ≈ 0.17 mm. All are under the §5 0.6 mm floor, and under flat spot UV (0.3 mm line / 0.5 mm gap) too.
  - Proposed:
    - (a) the autopilot runs the House Spec §5 check on any raised-UV or raised-foil element before a proof or customer message calls it "thick enough". Proof v2 (msg b3123daa) told Manny 0.67 pt would "build up crisp", and v2 still awaits his approval.
    - (b) Austin picks the 0754 path: B (icon-only UV), a vendor-confirmed exception for full-logo UV, or a bolder, bigger wordmark (proof v3).
  - Conflict: the bot's proof v2 conflicts with House Spec §5. Aurora is aligned.
  - Update 2026-10-06 08:38 UTC (msg d3ef0ee9): Austin chose "repeat March" (precedent PP-2026-0048 shipped full-logo raised UV with MAINTENANCE ≈ 0.17 mm, no complaint). Mask A is the build; standing overrides ~10:35 "precedent first". Aurora delivered mask A as v02 at 13:44 UTC (P-27). Still open for Austin: whether House Spec §5 gets a written "proven precedent" exception line.
  - STATUS: awaiting Austin
- **P-21** · 2026-10-06 · Aurora · PP-2026-0754 (taste / coverage fallback)
  - Finding: "B recommendation: keep the entire printed logo unchanged; coat the icon only. … B requires Austin/customer approval because it changes the requested UV coverage. … do not substitute B silently."
  - Verdict: UNSURE (taste/commercial). B is technically sound: the icon gaps are 0.83 mm, the stems ≈ 1.4 mm, and the mask sits inset 0.06–0.085 mm (verified). But it drops UV from the wordmark Manny explicitly asked to raise.
  - Proposed: an optional house fallback ladder for raised finishes on small wordmarks: (1) mark-only finish, (2) enlarged or bolder wordmark, (3) press-confirmed exception. Always offered to the customer, never substituted silently.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-22** · 2026-10-06 · Aurora · PP-2026-0754 (pp_preflight, delivery hygiene)
  - Finding: "An independent PDF/X-4 preflight has NOT been run. The March files supplied no press ICC profile, so a generic CMYK profile is embedded; confirm the vendor's output condition before release." Also: "The March PDFs supplied no TrimBox: an explicit centered trim was added."
  - Verdict: AGREE. The listener found two more items a preflight will flag: (1) the fronts carry a page transparency group with /CS DeviceRGB (Inkscape/cairo; no live transparency); (2) the UV PDFs have an empty text object calling a missing font /F1 (ReportLab). The masks are K100 on their own layer/file per AR-1; only the .ai uses the named `RAISED-UV` swatch (the same §1 vs AR-1 question as P-7/P-12).
  - Proposed: pp_preflight / Pressman fail on (a) a DeviceRGB page group in any CMYK press PDF, (b) font references with no font resource, (c) a missing TrimBox, and (d) an OutputIntent that doesn't name a real condition (e.g. GRACoL2013 / FOGRA39) once the vendor's condition is known.
  - No House Spec conflict (§1: CMYK, no RGB; PDF/X-4 preferred).
  - Update 2026-10-06 (v02, msg 8ee914b4): (1) fixed on all three fronts; (2) fixed in the UV PDF. Listener correction: the same empty `BT /F1 … ET` was also in the back CMYK and all three fronts, and still is (see P-28). The original note under-scoped it.
  - STATUS: awaiting Austin

Full capture and file measurements for P-23 to P-25: `claude/designer-reviews/2026-10/aurora-0752-plates-review-a604e65f-727d-4d3e-9243-5e45fae42c32.md`

- **P-23** · 2026-10-06 · Aurora · PP-2026-0752 (separations, bleed)
  - Finding: "The PDF has approximately 1.59 mm bleed per side, rather than the specified 3 mm. Please correct this and confirm both the CMYK and gold files use matching dimensions and positioning."
  - Verdict: AGREE on the measurement, verified (TrimBox inset 4.50 pt = 1.5875 mm). UNSURE whether it's a defect, because our own rules conflict. House Spec v1 §1 and AR-1 say 3 mm. PREPRESS-LAW §4.5 says 1/16 in, with a vendor variant when a vendor needs more. The autopilot followed PREPRESS-LAW and cropped 19 px per side off the 3 mm canvas. The QC team logged the same conflict on 10-05 but never fixed it.
  - Proposed: Austin picks one house bleed number, and the other two docs (House Spec §1 / AR-1, or PREPRESS-LAW §4.5) change to match. Designer briefs then quote that number. For 0752, confirm the vendor's bleed and export a 3 mm variant if needed; her TIFF still holds the 3 mm canvas.
  - Conflict: House Spec §1 + AR-1 vs PREPRESS-LAW §4.5. Aurora is aligned with House Spec.
  - Update 2026-10-06 13:18 UTC (msg 27f56bff): after the autopilot's explanation she accepts 1/16 in as intentional, subject to the vendor. The rule conflict itself is still open.
  - STATUS: awaiting Austin
- **P-24** · 2026-10-06 · Aurora · PP-2026-0752 (delivery, plate-set completeness)
  - Finding: "The README lists PP-2026-0752_FRONT_1-CMYK_v01.pdf, but I can't find it in Order Files. Please attach it so I can finish checking colour preparation and registration against the gold plate."
  - Verdict: AGREE. The 43 MB CMYK plate was too big for the order upload and lives only in Austin's Cowork chat (note 644c5498), but the README lists it. Also, the autopilot's "preferred" route (vendor RIPs Daniel's original sRGB) would leave the CMYK plate off our canvas, so registration to the gold plate can't be verified. That conflicts with AR-1 ("in register") and "no RGB" (House Spec §1, PREPRESS-LAW §4.3).
  - Proposed:
    - (a) every plate in a set reaches the order together, as a Drive link when it's over the upload limit, and the README lists only files that are actually reachable;
    - (b) pp_plates / pp_preflight fail a set whose MediaBox/TrimBox differ between plates;
    - (c) no "vendor RIPs the RGB original" route for multi-plate jobs, unless Austin makes it an explicit exception.
  - Conflict: the autopilot's suggested route vs House Spec §1 / PREPRESS-LAW §4.3. Aurora is aligned.
  - Update 2026-10-06: autopilot run 78 (msg aa1d0584) built the CMYK plate in register and attached a 173 ppi review copy; the 35 MB press file is rebuilt on approval and goes by Drive link. Aurora confirmed the boxes match and the overlay looks aligned (msg 27f56bff).
  - STATUS: awaiting Austin
- **P-25** · 2026-10-06 · Aurora · PP-2026-0752 (separations, spot naming)
  - Finding: "The gold file is a standalone 100% K mask. The exact Pantone gold and the vendor's overprint setup still need confirmation."
  - Verdict: AGREE, already open. The vendor questions (gold name/code, e.g. PANTONE 871 U; double hit; min line/gap) are with Francis per 644c5498. The README already states overprint with no knockout (PREPRESS-LAW §4.4).
  - Proposed: no new rule. Fold into the P-7/P-12 decision (K100 mask vs named spot swatch set to overprint).
  - Conflict: the same House Spec §1 vs AR-1 question as P-7.
  - STATUS: awaiting Austin

Full capture and file check for P-26: `claude/designer-reviews/2026-10/aurora-0752-cmyk-review-27f56bff-42c5-43c5-8d7d-9bdd339cf910.md`

- **P-26** · 2026-10-06 · Aurora · PP-2026-0752 (delivery, colour / output intent)
  - Finding: "The review PDF names GRACoL 2013 Uncoated but has no embedded ICC profile; please confirm the full-resolution press file includes the vendor-approved profile."
  - Verdict: AGREE, verified. The review PDF's OutputIntent is `CGATS21-2-CRPC3` with no /DestOutputProfile. The press build script (`claude/proofs/pp-2026-0752/build0752_cmyk_v01.py`) writes the same dictionary, so **the 35 MB press file won't embed the profile either**. It also declares no PDF/X version (no /GTS_PDFXVersion, no XMP pdfx id). A registered-condition reference without a profile is accepted in X-1a/X-3; PDF/X-4 (House Spec §1 "preferred") requires the profile. Listener side note: the press plate image is JPEG q85; lossless or q≥95 is the safer default for fine-art plates.
  - Proposed:
    - (a) pp_cmyk / plate builds embed the target ICC as /DestOutputProfile and declare a PDF/X version (X-4, or X-1a when the vendor asks);
    - (b) pp_preflight fails a CMYK press PDF whose OutputIntent has no embedded profile, unless the vendor confirmed a registered-name-only intent;
    - (c) for 0752: once the vendor names its condition, rebuild with that profile (CRPC3 by default) embedded before release;
    - (d) Austin decides whether House Spec gets an image-compression line for raster plates.
  - Related: P-22 (d) (0754 generic output intent).
  - Conflict: the build vs House Spec §1 (PDF/X-4 preferred). Aurora is aligned.
  - STATUS: awaiting Austin

Full capture and file check for P-27 to P-29: `claude/designer-reviews/2026-10/aurora-0754-v02-mask-a-8ee914b4-333b-4f8e-ad38-edf2e9d9fb70.md`

- **P-27** · 2026-10-06 · Aurora · PP-2026-0754 MG Capital (delivery, executing Austin's override)
  - Finding: "attached is the updated v02 Illustrator master with full-logo UV Mask A active and Mask B retired, following Austin's instruction. The PDF review package includes the page-group and empty-text corrections plus the PAY-ATTENTION production note."
  - Verdict: AGREE, verified. .ai v02 layers: `CMYK` on, `RAISED-UV - FULL LOGO - PAY ATTENTION` on, `RETIRED - RAISED-UV B - DO NOT EXPORT` off. All 5 PDFs render identical to v01 (0 px differ at 600 dpi). The fronts' page group is now DeviceCMYK. The PAY-ATTENTION line is in the production key ("flag, not hold … do not silently thicken … or switch to icon-only"), not on the artwork.
  - Proposed: no new rule. Possible House Spec §5 addition for Austin (see P-20 update): "a proven, shipped precedent at the same size on the same stock overrides the §5 floor; flag it as PAY-ATTENTION in the production key".
  - Conflict: mask A is under House Spec §5, covered by Austin's "precedent first" override (standing overrides 2026-10-06 ~10:35).
  - STATUS: awaiting Austin
- **P-28** · 2026-10-06 · Listener (on Aurora's v02) · PP-2026-0754 (pp_preflight, delivery hygiene)
  - Finding (listener, not the reviewer): an empty `BT /F1 12 Tf 14.4 TL ET` with no /Font resource is still in the back CMYK PDF (1×) and in each of the three fronts (2×). poppler reports "Unknown font tag 'F1'" on all 4 files. It was only removed from the UV PDF, because our P-22 note named only the UV files.
  - Verdict: AGREE it's a residual preflight nit; it draws nothing on press. Our scoping error, not hers.
  - Proposed: (a) the pp_preflight check from P-22 (b) runs on every PDF in a package, never only the files a reviewer named; (b) for 0754, strip those objects (pikepdf, content-stream only) before the vendor export, or let the final native Illustrator export replace these PDFs.
  - No House Spec conflict.
  - STATUS: awaiting Austin
- **P-29** · 2026-10-06 · Aurora · PP-2026-0754 (delivery, PDF/X labelling)
  - Finding: "Output condition remains unresolved: the original embedded generic CMYK profile is retained and truthfully labelled as generic. … These are preflight review copies, not PDF/X-certified press releases."
  - Verdict: AGREE on the substance. Listener note: the same files still declare `GTS_PDFXVersion = PDF/X-4` in Info, with OutputIntent "Generic CMYK - vendor must confirm output condition". A RIP or vendor preflight may take the X-4 tag at face value. Also, her production key still says the .ai "was inspected, not rewritten" and lists the Illustrator steps, but the attached .ai v02 already has them done, so the key is stale on that point.
  - Proposed: stamp a PDF/X version only after a real preflight passes against the vendor's named condition. Review copies carry no X tag. Fold into P-22 (d) / P-26 (a).
  - Conflict: none with House Spec (§1 says PDF/X-4 preferred, which implies a valid one).
  - STATUS: awaiting Austin

## Approved rules
- **AR-1 · separations (Austin, 2026-10-05, direct).** Each ink set (CMYK process, or each spot Pantone) gets its own file per side. Each finish gets its own black-and-white mask per side: black = K 100% = finish, white = nothing. All plates share one page (trim + 3 mm bleed) in register. House rich black is C60 M40 Y40 K100. Every proof shows the separations. Full standard: `claude/prepress/separations-standard.md`. Exporter: `claude/prepress/pp_plates.py`.
- **AR-2 · geometric marks (2026-10-04, Austin approved the result on PP-2026-0759).** For logos with straight-edged geometry built from AI chrome/bevel renders, Nano Banana Pro → Recraft vectorize alone isn't press-clean. Run register-to-original + geometric true-up (one line per straight edge, angle clusters, Bézier bowls tangent where the kink is ≤20°). Scripts: `claude/proofs/pp-2026-0759-restockbox/build-v1-engine.md` (`register.py`, `geo_build.py`).

## 2026-10-08 · House Spec v2 line weights (Austin, approved)
- Austin retired the 0.6 mm (1.7 pt) foil/raised line and gap floor on the production partner's answer: "The minimum size for foil and letterpress is 0.1 mm, but we usually achieve 0.15 mm or more for better results." It made the redraw engine bloat and simplify customer art (Tom's grader flag on the PP-2026-0726 wave).
- New numbers (House Spec v2 block): foil and letterpress lines target 0.15 mm / floor 0.1 mm; gaps inside foil target 0.25 mm / floor 0.15 mm (draft, partner asked 8 Oct); raised foil/UV target 0.3 mm / floor 0.17 mm (precedent PP-2026-0048). Below a floor = PAY-ATTENTION flag + precedent check, never a FAIL.
- `pp_preflight.py` updated: foil 0.10/0.15 line, 0.15/0.25 gap; new `raised` process 0.17/0.30; letterpress positive 0.10/0.15; floor findings report as FLAG; default 80 px/mm.
- Affects open items: P-4 (no need to borrow a foil floor for metallic ink), P-5 (b) (the "hairline held to 0.6 mm" wording is gone), P-8 (0744 rules at 0.19–0.32 mm now pass the foil floor), P-20/P-27 (MAINTENANCE ≈0.17 mm is at the raised floor). Statuses unchanged; Austin still closes them.
- Before redrawing or simplifying any customer mark: `claude/policies/art-fidelity-and-distillation.md` (2026-10-08).
