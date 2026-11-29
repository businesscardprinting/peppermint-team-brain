# QR-2026-1266 · Andre @ Curtiss Construction · REVIEW PACKAGE v01 (internal, Austin first)

Built 2026-10-06 ~02:30 UTC by the prepress / art-direction agent. **Nothing was sent to Andre.** Andre has not paid. The thread is on Austin's hold until 06:00 UTC; the only write is one internal note on the quote. Local files: `/home/claude/andre/`. Project copy: `claude/proofs/qr-2026-1266-curtiss/`.

## 1. Final specs (Austin's brief checked against the call, 5 Oct 17:40 UTC)
| Item | Spec in this package | Source |
|---|---|---|
| Size | 3.5 × 2 in, square corners, black edges, no edge foil | quote specs; call: "I'd like all four edges to stay black" |
| Stock | 48pt = 3 × 16pt black **uncoated pulp** (eggshell tooth), laminated | call: "let's stick with the pulp-based paper… leave the cotton out of it"; Andre wants the mockup's rough texture, so soft-touch is out |
| Top ply | **CC monogram cut through the top ply only** (window, gold shows through) | Andre: "die-cutting through one layer… sounds perfect"; two plies "way too deep" |
| Cut method | Laser or blade, production's call. Plates drawn as a window cut | Austin on the call: "I'll let the production team decide." See question 3 |
| Middle ply | Solid gold foil block under the window | Austin's pitch on the call |
| Wordmark | "Curtiss Construction" in gold foil + registered deboss on the face ply, pressed before lamination | Andre: "a deep deboss, as deep as you guys can go without showing through the back"; earlier: "doesn't need to be nearly as drastic as the CC monogram" |
| Gold | Warm gold, **colour TBD by Austin** (1104M-type or a brushed gold). House pins: antique gold = 176-2M, favourite = 171M | brief |
| Back | Contact info in foil: (a) matte satin silver (our pick) vs (b) off-white / ivory pigment foil (Andre's ask). 3 layouts × 2 foils | Andre: "kind of like a matte ivory white for my information" |
| Back text | Andre Curtiss · Owner · CCB #251823 · [phone removed] · curtissconstruction.com · info@curtissconstruction.com | his email of 3 Oct 18:15 UTC ("exactly as written below") |

## 2. Spec conflicts to settle (Austin)
1. **The quote has no die-cut option to pick.** On the call Austin told Andre to "select the die-cut option" at checkout. `quote_requests.options` holds only option 4 (48pt smooth triplex, deep-pressed face, gold back, $4,295 @5k) and option 1 (duplex). Option 3 (3-layer cut-through, $5,450 @5k) was dropped on 4 Oct. The 19:26 UTC resend "with the 10% applied" went out on those two options. **Before Andre pays, the quote needs an option that matches this build**: uncoated pulp, CC window, gold block, foil + deboss wordmark, ivory or silver back. Its price is a money gate, so it's Austin's call. The current text also still promises a press check, which goes against the 2026-10-05 rule.
2. **Option 4's wording is now wrong.** It says "smooth, dense… sheets", "flat gold back" and "Press check". The call moved to uncoated pulp with tooth, an ivory back and no press check.
3. **Laser vs steel die.** The casebook entry (4 Oct) quoted "a steel cutting die, not a laser, because a laser leaves scorched edges on black board". Austin's brief says laser. On black, browning shows least, but finish-curation rule 53 says to warn the client up front. The plates suit either method; the vendor picks.
4. **"His name, foil-stamped."** I read this as the **Curtiss Construction wordmark** on the front, as in his mockup and logo file. Andre's personal name is on the back. If you meant his name on the front, say so.
5. **Wordmark size vs his lockup.** In his logo file the wordmark is 1.5× the monogram's width. On the card I set it at about 2× (monogram 26 mm tall, wordmark 50 mm wide) so the small caps reach ≈ 2.2 mm cap height and hold in foil + deboss. At his ratio they would be ≈ 1.6 mm (about 6.5 pt), too fine for a deep deboss.
6. **Back extras.** His back mockup (image2) also has "OREGON • LICENSED • BONDED • INSURED" and a diamond rule. His "exactly as written" text leaves them out, so I left them out. Ask him if he wants that line.

## 3. What changed in the logo, and why
- **Source:** his separate logo image (image3, 1320 × 2868 px), not the mockup font, per his 3 Oct instruction. Traced to vector; I removed one stray speck.
- **Centre column (the brief):** the black strip between the two C's is the part of the top ply left standing between the two cut-outs. It is about 15 mm long and held only at its ends. As sent it is **0.97 mm** wide at 26 mm tall, so it could tear or lift when the waste pops out and in a wallet over two years (Andre raised this himself on the call). Each C moves 0.5 mm outward, so the column is now **1.97 mm**. That is twice as wide, with plenty of room over the 1.0 mm laser bridge minimum.
- **Brand character kept:** every curve, spike and the centre pip are his original shapes, only moved apart. Stroke weights are unchanged. The wordmark is traced as sent, with its hairline serifs grown 0.035 mm per side so they survive foil + deboss.
- Before/after sheet: `sheets/QR-2026-1266_logo-before-after_v01.png`.

## 4. Typography (back)
**Archivo SemiExpanded, Medium**, set in tracked caps for the name and title. It is a grotesque descended from American industrial and wood type, and its wide, square stance reads engineered and masculine next to the spiky Western monogram without imitating it. Its open counters also hold up in foil at 8–9 pt. I didn't reuse the logo font anywhere on the back.

## 5. Back layouts
- **A · Centred:** Andre's own order and rhythm. Tracked name, rule–OWNER–rule, CCB, then phone, web, email. The safest pick, and close to his mockup.
- **B · Ledger:** identity top-left, contact bottom-left, a vertical 0.6 mm bar and a small CC mark (14 mm) on the right. It brings the brand mark to the back, so both sides read as one system.
- **C · Corner split:** identity top-left with a short 0.6 mm rule, contact right-aligned bottom-right. Architectural, with the most air.
- All type is 8–13 pt, tracked open, with element gaps well over 0.6 mm, and everything sits ≥ 7 mm inside trim.

## 6. Foil notes
- **Matte satin silver (our pick):** the slight shimmer keeps small type crisp and legible on black, and it reads as "almost white".
- **Off-white pigment foil (Andre's ask):** fully opaque and non-metallic. It can read creamy or yellowish next to black, and its edges are a touch softer. A matching roll is probably on the shelf; a custom roll adds about $75–100.
- **Gold (front):** one gold for both the wordmark and the reveal block, so they match. Colour is open.
- Foil is less precise than ink: that is why the type is tracked open, rules are 0.6 mm, and nothing sits closer than 7 mm to trim.

## 7. Pressman checks (`plates/pressman_checks_v01.json`, raster checks at 2400 dpi)
- All plates are K100 DeviceCMYK vector, hand-written PDFs with TrimBox and BleedBox set. 0 images, 0 fonts, 0 RGB. 1/16 in bleed. One page per file.
- Trim margin: min 6.1 mm (the middle-ply block), 7.3 mm front art, 7.0 mm back. Rule is ≥ 3.5 mm.
- Cut: a window, not a stencil. The two logo pieces drop out. All black material in the logo area stays connected to the card (1 region). The only slivers under 1 mm are inside corners at spike roots (≤ 0.044 mm²), not free strips. Outer contours only.
- Middle-ply gold block: cut outline + 1.2 mm spread, to absorb lamination registration (±0.5 mm).
- Wordmark (foil + deboss): median stroke 0.57 mm. Spike tips and serif ends taper below 0.3 mm by design (4.5 % of the area); expect them to round slightly.
- Back type: median stroke 0.34 mm (p5 0.25 mm), normal for 8–9 pt foil type. Every rule and bar is 0.6 mm.
- Still OPEN before a vendor packet: gold code, back foil, back layout, PP number. The plates stay in-house (source-files policy).

## 8. Renders
Text-only generations mangled the monogram (spikes lost, wordmark split) on 3 of 3 tries. That matches the casebook. What worked: composite the exact flats onto the AI scene locally, then run a materials-only edit. Gold-mask overlay QA: the shapes register; the only differences are wall shadows. Five generations were used.
- `renders/QR-2026-1266_render-hero_v01.jpg`: front + back (layout A, silver) on the plinth. The back's phone and email are placeholders in the AI pass, mostly hidden under the front card.
- `renders/QR-2026-1266_render-macro_v01.jpg`: macro of the window depth and the wordmark deboss.
- `renders/QR-2026-1266_render-hero-exact-composite_v01.jpg`: local-only composite with his real back text, less photoreal.

## 9. Open questions for Austin (my pick → default if silent)
1. **Quote option for this build + price** (money gate): my pick is a new recommended "48pt uncoated triplex · CC window · gold block · foil + deboss wordmark · ivory or silver back" option at 1k / 2.5k / 5k, keeping WELCOME10. Default if silent: nothing changes and nothing is sent.
2. **Gold foil code:** my pick is a warm matte gold (171M house favourite) unless you want 1104M or a brushed gold.
3. **Back foil:** my pick is matte satin silver; show Andre both.
4. **Back layout:** my pick is A (his own order); B is the strongest design.
5. **Cut method:** vendor's call. Do we warn Andre about laser browning if it's a laser?
6. The "Oregon · Licensed · Bonded · Insured" line: add it back?

## 10. File list
- Sheets: `sheets/QR-2026-1266_front-construction_v01.jpg`, `…_logo-before-after_v01.png`, `…_back-overview_v01.jpg`, `…_back-layout-A_v01.jpg`, `-B`, `-C`, `…_pressman-report_v01.jpg`, all in one PDF: `…_review-package_v01.pdf`.
- Plates (SVG + PDF): `plates/QR-2026-1266_FRONT_3-HF-GOLD-TBD_TopPly_v01`, `FRONT_4-DEBOSS_TopPly_v01`, `FRONT_6-CUT_TopPly-window_v01`, `MIDDLE_3-HF-GOLD-TBD_RevealBlock_v01`, `BACK_3-HF-BACKFOIL_LayoutA/B/C_v01`, plus `pressman_checks_v01.json`.
- Logo: `logo/CC_monogram_rebuilt_v01.svg`, `logo/CC_monogram_as-sent_traced_v01.svg`, `logo/Curtiss_wordmark_traced_v01.svg`, `logo/recraft_vector.svg` (raw trace).
- Code: `geom.py`, `build.py`, `comp.py`, `src/pp_brand.py` (local copy).

---

## DRAFT case-study outline (NOT for publishing; firewall applies: no vendor names, costs, locations or tool names)
**Working title:** "Cut, don't press: a Western monogram, three layers deep"
1. **The brief.** An Oregon custom-home builder with a bold, ranch-brand monogram (inspired by the running W) and a photoreal mockup he wanted "as close as humanly possible". He reorders 5,000 every two years.
2. **From a picture to a die.** His logo existed only as an image. We redrew it as clean vector, keeping every spike, then made one structural edit: the column between the two C's was widened from ~1 mm to ~2 mm so the cut card survives two years in a wallet. Before/after visual.
3. **Two roads to depth.** Our first pitch was triple-thick black cotton, gold foil and a heavy deboss: understated luxury, "I spent money, but it's not in your face." The other road was a multi-level cut, which is in-your-face, sharp and fitting for a builder. Explain why a deboss can't go "three-quarters through": hard stock pushes back and ghosts the back.
4. **The build.** Three black plies. The monogram is cut through the face ply and shows a gold layer one ply down. The wordmark is foiled and debossed on the face ply before lamination, so it presses deeper with nothing on the back. Black edges. Exploded diagram.
5. **Paper honesty.** Cotton reads fibrous and slightly desaturated in black; soft-touch is smooth but fights the deboss and shows fingerprints; an uncoated black pulp gives the mockup's tooth.
6. **The back.** Ink can't cover black, so the back is opaque foil. Satin silver (crisp at small sizes) vs ivory pigment (warm, can read creamy). Three layouts.
7. **Why it suits a masculine brand.** The blade-cut edge, the spikes, the gold set low in a crater, and a grotesque sans that complements the monogram rather than copying it.
8. **Process notes.** The simulation before any money changes hands; papers, foils and colours hand-picked after the order; the send-it-back guarantee.
9. **Call quotes to use** (with permission): "I wanted it to stay Western and be pretty bold"; "As long as we can get as close as humanly possible to my mockup… then we're good to go."
