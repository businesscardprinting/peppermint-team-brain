# PREPRESS LAW v1.2: proofs, print-ready files, colour and foil (Print Peppermint)

**Owner:** Austin. **Enacted:** 2026-10-05. **v1.1 (2026-10-06):** §11 process colour. **v1.2 (2026-10-08, Austin):** House Spec v2 line weights in §6 C1/D3 and the fidelity pointer in §4. **Applies to:** the Prepress / Proofing team, the Print-Ready file team (Plate Room), the Pressman check, the Orders Autopilot, every human designer, and the vendor portals.
**Precedence:** this law beats `separations-standard.md`, `playbook-v0.md` §4/§7, `prepress-desk-charter.md`, the rulebook, older skills and older scripts wherever they disagree. Changes only with Austin's approval: log them in `claude/orders-autopilot/austin-decisions.md` and bump the version here.

> Mission (Austin): the proof must match the order, and both must match what the vendor actually produces. Front-load the checking. One avoided reprint pays for a lot of tokens. "Whatever assets and resources and tokens we need to do this right… it's worth it."

Evidence base: the archive study of ~60 jobs, 2016–2026 (`claude/prepress/archive-study-2026-10-05.md`); Hank's sheet (62 vendor judgment calls, ~0 captured back); web research on trade-printer, plate-maker and die-maker specs.

---

## 1. One source of truth: the order, read live
1. **Every proof, plate file and vendor packet is generated from the live order record**, read at build time: `orders`, `order_items.product_options`, `quote_requests.options` (the selected option), the order flags (priority, `in_hand_date`, `no_hard_date`, special requests / "pay attention to" notes), and `order_source_files`.
   - Nobody types specs from memory.
   - The proof's spec block, the plate list and the vendor key are rendered from that same data. Planned: one `job_specs` row per version.
2. **Spec diff before every proof.** Compare the order spec with the art. Anything the art shows that the order doesn't (or the reverse) is a blocking flag: an extra foil, a different stock, a missing back, or a PMS on a CMYK job.
3. **No silent TBDs.** When something isn't decided yet (PMS not chosen, foil colour open, stock pending):
   - The designer may start, but the field becomes an **OPEN item** with an owner and our proposed default (e.g. "OPEN: ink colour. We propose PANTONE 2768 U").
   - A proof can go to the customer with an OPEN item only if the OPEN item *is the question we're asking them*, printed on the proof.
   - A vendor packet can't go out with any OPEN item.
4. **Spec changes after proof** (customer, Austin, vendor or pressman) update the order record first. Then the proof, master and plates are regenerated. Never patch only the file.

## 2. Naming: be as specific as possible, everywhere
| Thing | Customer-facing (proof, emails) | Production code | Vendor-facing |
|---|---|---|---|
| Hot foil, on our swatch card | "Matte Gold foil · 171M" / "Rose Gold foil · 117-3" | `HF-CH-171M` | Chenhui 171M |
| Hot foil, custom number | "… foil · <code> (custom)" | `HF-CH-X-<code>` | Chenhui <code>, buy-in |
| Raised digital foil (Quick Ship) | "Raised Scodix Gold Foil" / "Raised Scodix Silver Foil" / "Raised Scodix Holographic Foil" | `RF-SCX-GOLD` / `RF-SCX-SILVER` / `RF-SCX-HOLO` | Raised gold / silver / holographic |
| Spot ink | "PANTONE 276 U" (full name, series and U/C) | `PMS-276U` | PANTONE 276 U |
| Process | "CMYK, rich black C60 M40 Y40 K100" | `CMYK` | CMYK |
| Paper | House library name + caliper/gsm + shade, e.g. "Hyacinth Superfine 32pt (700gsm), natural white" | paper-library id | Vendor's paper name |
| Edge | "Edge painted PANTONE 1815 C" / "Edge foil Gold · 108" | `EDGE-PMS-1815C` / `EDGE-HF-CH-108` | same |

Rules:
- **Never a bare "gold foil" or "dark blue PMS".** Name + code on the proof, the files and the order record.
- An `RF-` code is invalid on a Hank job, and an `HF-` code is invalid on Quick Ship. Validate against the vendor.
- **Sources.** House names (Hyacinth, Chenhui) may appear the way they already do on the site. Never mention a country of origin or a vendor's name to customers.
- **Kurz** is a second foil source, kept for when Chenhui can't do the job: difficult substrates (plastics, laminates, labels), a brand-critical match Chenhui can't hit, or a customer who asks. Chenhui stays the default because it performs the same at about half the cost.

## 3. Pantone: how we pick and record a spot colour
1. **Start with an auto-convert.** Take the customer's colour (hex/RGB/CMYK, or sample the raster in Lab) and find the nearest 3 in the right library by ΔE2000. That gets us close; then adjust lighter or darker by judgment.
2. **Decide the series and the coating. This takes more finesse than the number.**
   - Series: standard, pastel, neon/fluorescent (801–807), or metallic (871–877, 8000s).
   - Coating: **U for uncoated, cotton and letterpress; C for coated, silk and soft touch.** Use the same suffix on every side of a job.
3. **Metallic and neon inks on uncoated stock shift.** The sheen goes diffuse and the colour looks duller and sandier.
   - Lesson from RPP551 Legend Memoirs: 871/877-type gold on uncoated came out dull.
   - Default fix: **hot foil when the customer wants real shine.** Otherwise use coated stock, a double hit, or tell the customer in advance that it will look satin.
   - Neon: double-hit on uncoated, and never on anything that will hang in a window.
4. **The proof shows the chosen PMS plus up to 2 alternates as chips**, with the line "closest to your #26336f", and asks the customer to confirm.
5. **Physical-book check by one human per project. It never blocks progress.** Who: Bailey, Austin, Handy Bindery (Nicole), or Susan. When:
   - the colour is brand-critical, or must match existing print;
   - best ΔE > 3;
   - the ink is metallic or neon;
   - it's a deep colour on cotton;
   - the job is thermography.

   Log the result on the order.
6. **Data sources (no Pantone Connect for now; revisit if mismatches pile up):**
   - Austin's chart PDF (CMYK builds): `0BxXItLSruClmeXFvUUJnRHBVNms`
   - Color Bridge booklet (Taro): `1ZvN0itnxjLSWwgjxp19CvTBe1nThhT2w`
   - Hex sheet: `1XzNCaZdN_HHLImhdGUg8WIvftbGuc_bX0gFuZTwo_0k` (rebuild hex from RGB)
   - Austin's curated 38-colour U palette: `1H6U19JnVrmZDeaPcHEqad1oNIJZhpd99jQB8CJHbMYk`
   - DB `colourants`

   Pantone values stay internal. Customers only see their own chips, marked "PANTONE® simulation".

## 4. Print-ready files
0. **Fidelity first.** Before redrawing or simplifying any customer mark, follow `claude/policies/art-fidelity-and-distillation.md` (2026-10-08): preserve the signature element, change only what the press can't hold, show any visible change side by side. Foil and letterpress hold lines down to 0.1 mm, so plates keep the customer's fine detail as drawn; do not thicken to a house number.
1. **One plate file per ink set or finish, per side.** All plates share the same page and position, so they register exactly when stacked.
2. **Finish and spot-ink plates are black and white: black = 100% K (0/0/0/100) = where the ink or finish goes; white = nothing.** This applies to foil, raised foil, spot UV, raised UV, emboss, deboss, white, letterpress plates and spot-ink plates. The exact ink or foil goes in the **file name and the layer label** (e.g. `…_3-PMS-276U_v01`).
   - This is what plate makers, die makers and trade printers work from.
   - Never registration black, rich black, a coloured plate, or tints/halftones on a letterpress plate.
   - The **production proof** shows the real colours, so nobody prints a blue plate in black. That's what the proof is for.
   - We also keep a **layered master with real named spot swatches** (`PANTONE 276 U`, `FOIL`, `SPOT_UV`, `DIE`, finishing spots set to overprint). Offset and packaging shops that separate in their RIP get the master on request.
3. **CMYK files are in colour.**
   - House rich black is C60 M40 Y40 K100, for floods and large type only.
   - Small text and hairlines are K100.
   - Total ink ≤ 280% (uncoated, CRPC3) or ≤ 320% (coated, CRPC6). Process colours follow §11.
   - No embedded spot colours, no RGB. Rasters at 300 ppi or more in CMYK, and no flattened PSD text.
4. **No knockout under foil, raised foil or raised UV.** The ink prints a full flood and the finish lays on top. Exception: Austin or the vendor asks for one, and then it gets a 0.3 mm overlap.
5. **House bleed is 1/16 in per side** (a 3.5×2 card is 3.625 × 2.125 in). TrimBox is set, no crop marks. A vendor that needs more bleed gets a vendor variant.
6. **Format.**
   - **SVG** is the working master and the review file. It can embed rasters, but it can't carry CMYK or spot colours.
   - **The vendor's print file is a PDF** exported from the master by `claude/prepress/pp_plates.py`: true DeviceCMYK, TrimBox/BleedBox, no RGB, no fonts, PDF Title = file name.
   - PDF/X-4 when a preflight tool is available.
   - Raster plus vector CMYK art is always delivered as PDF.
7. **Naming:** `PP-YYYY-NNNN_<FRONT|BACK|INSIDE|EDGE>_<seq>-<PROCESS>[_<Name|Piece>]_v<NN>.pdf` (and `.svg`).
   - seq follows press order: 1 ink → 2 white/letterpress → 3 foil → 4 emboss/deboss → 5 UV → 6 die.
   - Process vocabulary: `CMYK`, `PMS-276U`, `LP-PMS-276U`, `HF-CH-171M`, `RF-SCX-GOLD|SILVER|HOLO`, `EMBOSS`, `DEBOSS`, `SPOTUV`, `RAISEDUV`, `THERMO`, `WHITE`, `CUT`, `CREASE`, `DRILL`, `EDGE-…`.
   - No spaces, no "Proof", no "NEW", no hex codes. Every file in a set bumps its version together.
8. **Die, drill and edge files are separate.** Die lines are a stroked `CUT` spot (solid = cut, dashed = fold), never drawn inside the art plates. Drill positions go in a `DRILL` file. Edge colour gets a file or a coded line in the production key.
9. **Nothing non-printing on a plate.** No callouts, guides, proof sheets or other pages. One page per file.

## 5. The proof (customer and production in one PDF/JPG, with the real Peppermint logo)
**Page 1, for the customer:**
- Peppermint logo header, the **PP order number** (never the QR number), proof version, date.
- Large composites of each side, with the trim line and safe area shown.
- The spec block, **rendered from the live order**:
  - product, finished size, quantity (names/pieces), paper by house name;
  - per side: every ink (with a chip) and every foil (name + code + chip);
  - edges;
  - turnaround;
  - **in-hand date or "No hard date", and priority**.
- **Print separations**: for each side, composite | each ink plate | each finish mask, with labels and file names.
- "What we changed for press" (numbered), questions/OPEN items, the approval sentence, the simulation disclaimer.

**Page 2, the Production Key** (the pressman reads this; the customer may see it):
- Vendor, plate list with exact file names and codes, process order.
- Overprint/no-knockout note, bleed/trim, stock.
- **"Pay attention to"**: the order's special notes, plus every preflight RISK line.
- Preflight result summary, proof version and the SHA-256 of the approved proof.

**Other rules:**
- Notes are generated only from the finishes actually on the job. No boilerplate about finishes the job doesn't have.
- Multi-name jobs get one page per name; suites get one section per piece.
- Proofs are versioned v1, v2… An approved proof is frozen.

## 6. Preflight checklist (the Pressman runs all of it on every proof and every package)
Severity: **BLOCK** = can't send, **RISK** = send only with a note in the Production Key (and a customer question if it changes the look), **INFO**.

**A. Data**
- A1 BLOCK: proof spec = live order spec, field by field.
- A2 BLOCK: every finish in the proof has a plate, and every plate is in the proof.
- A3 BLOCK: no OPEN item in a vendor packet.
- A4 BLOCK: PP number, never the QR number.
- A5 RISK: in-hand date is within the turnaround → flag priority.

**B. Files**
- B1 BLOCK: masks are 0/0/0/100 only.
- B2 BLOCK: identical page/TrimBox on every plate, and registration matches.
- B3 BLOCK: no RGB, no fonts, no non-printing content, one page per file.
- B4 BLOCK: naming and PDF Title follow §4.7.
- B5 RISK: rich black on small type; TAC over the limit.
- B6 BLOCK: no embedded spot colours in a CMYK file.

**C. Foil (hot)**
- C1 RISK (FLAG, never BLOCK): House Spec v2 (2026-10-08). Lines: target 0.15 mm (0.43 pt), floor 0.1 mm (0.28 pt). Gaps/counters inside foil: target 0.25 mm (0.71 pt), floor 0.15 mm (0.43 pt, draft pending partner confirmation). Below a floor = PAY-ATTENTION line in the Production Key + precedent check; no customer warning on the number alone. (Was "BLOCK: ≥ 0.6 mm"; retired. `pp_preflight.py --hotfoil` codes C1 at these floors.)
- C2 RISK: foil text under 7 pt.
- C3 RISK: large solid foil areas (bridging, wavy). Offer offset/opaque white or a split.
- C4 BLOCK: foil code valid for the substrate, and in Hank's stock list (otherwise it's a buy-in, flagged "complex").
- C5 RISK: 3+ foils, or foil on foil. Needs traps or simplifying.
- C6 BLOCK: no variable foil.
- C7 RISK: dark foil on dark stock reads as sheen, not contrast.
- C8 BLOCK: foil can't land on letterpress ink.

**D. Raised Scodix (Quick Ship)**
- D1 RISK: text under 10 pt (12 pt for bold).
- D2 BLOCK: coverage > 30% (50% only for patterns/thin strokes), or any solid area bigger than 1×1 in.
- D3 RISK: raised lines or gaps under 0.17 mm (0.5 pt) floor; target 0.3 mm (0.85 pt). Precedent PP-2026-0048 (House Spec v2).
- D4 BLOCK: one raised foil colour per design, and only gold/silver/holo.
- D5 BLOCK: raised finish needs soft touch or matte laminate, never cotton.

**E. Spot UV / raised UV**
- E1 RISK: tone-on-tone. Under UV, print the element in rich black (60/40/40/100) and the background as a muted black about 10–15% lighter (e.g. K85–90, or 30/20/20/90). The same trick works for any colour (e.g. 0/100/90/20 element on a 15/70/60/35 background). UV goes over matte or soft touch.
- E2 BLOCK: no UV on cotton/uncoated (substitute clear raised thermo or clear foil).
- E3 RISK: coverage > 30%, or UV near the edge.

**F. Ink / Pantone**
- F1 BLOCK: every spot ink fully named, with U/C consistent with the stock and across sides.
- F2 RISK: metallic or neon on uncoated (§3.3).
- F3 RISK: QR code in a light ink or in foil. QR codes are always dark ink.
- F4 RISK: spot inks on small digital runs will print as CMYK.
- F5 INFO: physical-book check needed? (§3.5)

**G. Letterpress / emboss / deboss**
- G1 BLOCK: no tints on letterpress plates.
- G2 RISK: type under 8 pt or reverse type under 10 pt.
- G3 BLOCK: flood letterpress on cotton mottles. Use a duplex coloured ply.
- G4 RISK: single-ply emboss shows on the back. Switch to deboss or duplex.
- G5 RISK: deboss depth vs caliper (shallow on thin or hard stock).
- G6 BLOCK: no emboss/deboss on soft touch or silk laminate.

**H. Paper / format**
- H1 RISK: named stock confirmed in stock (or a pre-approved substitute).
- H2 RISK: caliper vs fold or score.
- H3 BLOCK: edge paint/foil at Hank needs 90×50 mm.
- H4 BLOCK: dark/black stock edges are foil only, never paint.
- H5 RISK: 5×7 and over exceeds Hank's die maximum.
- H6 BLOCK: edge colour has a code.

**I. Layout**
- I1 BLOCK: everything inside the 1/8 in safe area unless it's intentional bleed.
- I2 RISK: symmetrical borders near trim (1/16 in cut tolerance).
- I3 BLOCK: every name, number, email and URL matches the customer's text letter for letter, and QR codes decode.

## 7. The feedback loop: as-built records for clean reorders
1. **Vendor adjustments are data, not chat.**
   - Today, every vendor or pressman change becomes an internal order note tagged `AS-BUILT:`. Examples: a paper swap, foil code change, enlarged type, deboss instead of emboss.
   - Prepress then updates the order spec, master and plates, and notes whether the customer needs to know.
   - Once the portal ships, these go in `spec_change_orders` (origin='vendor') plus a required **as-built step at ship**: actual paper and caliper, foil codes, die, a first-article photo → `job_specs.as_built_version`.
2. **Reorders start from the as-built record**, never from the original proof.
3. **Every reprint is traced to a checklist line.** If no line would have caught it, add one, with Austin's approval.
4. **Backfill.** Mine Hank's sheet (Form Responses F/H–K and cell notes, ~62 judgment calls) into structured records to train the checklist.

## 8. Living documentation in the portals
Every portal (vendor, Handy, designer, admin) shows a **Production Key** for each order and a **"How to read our files"** page, both generated from this law. They cover:
- the plate list and what K100 means;
- foil code systems (HF-CH vs RF-SCX);
- PMS naming;
- no knockout under foil;
- bleed/trim;
- what to double-check;
- priority / in-hand date;
- where to log an adjustment.

The vendor-facing text is a short subset of this law and is updated whenever the law changes.

## 9. Roles
- **Agents** run §1 (spec sync), §6 (checklist) and §4 (plate export) on every job. They never skip a check for speed.
- **Designers** grade agent proofs on the Review Desk and do redraws when asked.
- **One human per project** does the Pantone book check when §3.5 applies.
- **Austin** approves changes to this law.

## 10. Implementation backlog
- `pp_plates.py` v2: 1/16 in default bleed, §4.7 naming, a spot-swatch master export, vendor variants.
- `pp_preflight.py`: §6 as code, writing a JSON result the proof and the Production Key render.
- Live spec reader (DB → job spec JSON).
- Lovable: Production Key + "How to read our files" in every portal, plus vendor adjustments / as-built capture. Prompt: `claude/prepress/lovable-prompt-PREPRESS-1-production-key.md`.
- **`colourants` series `ppc` is NOT the Swatchos chart** (found 2026-10-06: only 27 of 903 recipes match; the stored set is a generated hue wheel). The engine uses the chart directly; reloading the DB is an Ask for Austin.
- `colourants` v2 (process, vendor, vendor_code, customer_name, on_card, status; RF-SCX rows; map the generic rows).
- Hank sheet backfill.

First test job under this law: **PP-2026-0759 Restockbox proof v3 (test)**.

## 11. Process colour (CMYK): Curated CMYK snap + press-optimized grade (added 2026-10-06, Austin)
> Austin: move customers' colours "to the closest tested value from the Swatches system (colour number, then a CMYK recipe)", and build "a repeatable system for preparing raster artwork… the brightest, fullest, most saturated, most accurate, repeatable, consistent colours" before the print-ready file. Spot colour is a separate skill (§3).

**Engine:** `claude/prepress/color/pp_cmyk.py` + `pp_cmyk_config.json` (every knob lives in the config; every report carries the config version and hash). Library builder: `pp_cmyk_lib.py` (scrapes the Swatchos chart, 903 builds = 129 families × 7, and computes press Lab per stock). Plates: `pp_plates.py` reads the engine's `data-cmyk-map`.

1. **Stock class decides everything.** Coated / silk / soft touch / laminated → GRACoL 2013 CRPC6 (TAC 320). Uncoated / cotton / natural / letterpress → GRACoL 2013 Uncoated CRPC3 (TAC 280). All colour maths is LittleCMS, media-relative Lab, CIEDE2000.
2. **Flat and brand colours snap to Curated CMYK.** Every vector fill and every flat raster fill is scored against the 903 tested builds, measured against the best this stock can print (the ICC reproduction), so an out-of-gamut colour is judged on what is printable.
   - **≤ 2.0 dE: match.** **≤ 3.5 dE: snap.** The tested recipe goes to press and the Colour Key on the proof names it ("Curated CMYK 064-0").
   - **Never duller:** if the tested build has visibly less chroma than the best printable version (> 2.5 C*), it is offered, not snapped.
   - **3.5–6 dE: propose.** The ICC build goes to press; the curated build is offered as "Our take".
   - **> 6 dE: keep** the ICC build.
   - **Fewer inks win ties** (within 0.8 dE): cleaner, more repeatable builds.
   - **Near-black (L ≤ 18, neutral) → K100** for type and lines. Rich black C60 M40 Y40 K100 stays for floods, set per layer. **Near-white → paper (no ink).**
   - **The customer's own CMYK builds are kept** (Art Read: we don't change finished art). The curated build is proposed on the proof; it goes to press only on their yes.
   - **Out of reach → advisory.** When the stock can't reach a colour (gamut loss > 6 dE, mostly chroma), the proof says so in plain words and offers PANTONE / foil (and coated stock when on uncoated). This is the Color Bridge lesson: bright light colours lose most in CMYK, darks reproduce well.
3. **Continuous tone (photos, painted or illustrated art) gets a grade, not a snap.**
   - **Faithful** (conversion only) is the default for fine-art reproduction and customer photos (image-prep SOP v0).
   - **Press-optimized** for graphic and illustrated art, or when the customer asks for "make it pop": levels (0.2% / 0.05% clip, max 8 L shift), mild S-contrast (0.08), saturation 0.10 and vibrance 0.25 that **fill the stock's printable gamut instead of clipping it** (soft knee at 82% of the gamut boundary, ceiling 97%), skin hues and neutrals protected, lightness placed exactly as the plain conversion would (LittleCMS BPC). Budget: median change vs a plain conversion ≤ 5 dE, reported.
   - **Mixed art:** flat fills are snapped (only clusters where ≥ 85% of pixels sit within 1.5 dE of one colour, so gradients are never posterized); everything else is graded.
4. **Outputs per job:** CMYK TIFF/PDF with the stock profile, `_report.json` (every colour decision, config hash, TAC, edit size, chroma before/after), a three-up compare sheet (received / plain conversion / ours, soft-proofed on paper), and the customer-safe **Colour Key** for the proof (their colour, on-paper preview, build, plain-words meaning; never a vendor, chart brand or profile name).
5. **Proof rules.** Snaps and grades are shown, never silent: the Colour Key rides on every process-colour proof. Lane 1 (hands off) still gets the snap for colours we must convert anyway (RGB/hex art) because that is a better conversion, not a design change; a visible change (propose tier, press-optimized grade) is offered as "Our take" beside "As you sent it".
6. **Checks (add to §6):** F6 BLOCK: every colour in a process plate has a build in the map (the exporter refuses unmapped colours). F7 RISK: TAC p99.9 over the stock limit. F8 RISK: advisory colours (out of reach) not mentioned on the proof. F9 INFO: grade edit > budget.
7. **Physical truth.** Austin owns the physical cards. Brand-critical snaps get the §3.5 one-human card check (non-blocking). Measuring our own printed cards (one sheet per stock, spectro) replaces the profile simulation when it exists.
8. **Tuning.** Change `pp_cmyk_config.json`, never the code. Golden set: 30–50 past jobs graded by Aurora/Tom; adjustments logged in `claude/prepress/color/00-status.md`.
