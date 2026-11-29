# Image Prep SOP v0: photos of artwork → press-ready CMYK

Owner: Austin. Drafted 2026-10-05 (Cowork) from 4 Firecrawl research passes (~100 sources) plus a first test on PP-2026-0752. **Status: DRAFT v0. Numbers marked (cal) are starting values to calibrate on 30–50 real jobs.** Research files: `claude/prepress/image-prep/research/`. Test harness: `claude/prepress/image-prep/prep_v0.py`.

Applies to: any customer raster that is a photo or scan of artwork (paintings, illustrations, prints) going to CMYK offset or digital. Not for logos/vector art (those follow the prepress designer training).

## 0. The rule in one line
**Match the original, don't improve it.** Every craft tradition we found (drum-scanner operators, Margulis, giclée studios, museum imaging) aims at the artist's colour, not a prettier picture. "Improve" is only ever sold as an opt-in. So we run two modes:
- **Faithful** (default, free): undo what the *camera and paper* did (haze, lifted blacks, cast, softness, uncoated loss). Never change the artist's palette.
- **Enhanced** (opt-in, the customer approves a preview): extra contrast and colour, Margulis-style LAB boost.

No generative model ever touches the pixels (they redraw detail; vendors call it "hallucination"). AI is allowed for masks, defect flags and triage only. Same lesson as our gold-mask work.

## 1. Who does what
- **Agent** runs the pipeline, writes the metrics JSON and the three-up compare, picks Faithful unless a flag fires.
- **Designer** (Aurora/Tom) grades within 24 h, as with every proof (existing rule). They look at the flags, not every pixel.
- **Customer** sees rasters only: the soft-proof preview, plus the Enhanced preview if offered.
- **Austin**: pricing of any paid service and physical test strips (Austin-only areas).

## 2. Intake triage (before touching pixels)
1. **Effective ppi at print size.** ≥300 good · 200–300 fine for art prints · 150–200 warn · 100–150 needs upscale + flag · <100 ask for a better file.
2. **Embedded profile.** None → assume sRGB. Adobe RGB / P3 → convert to the working space and log it. Already CMYK → do NOT re-convert CMYK→CMYK blindly; ask the vendor or go back to RGB.
3. **Photo defects.** Fixable: crop, keystone, mild cast, haze, uneven light. **Not fixable → ask the customer for a re-shoot:** flash glare, hot reflections, strong shadows, motion blur. (Studios ask for a re-shoot here; these can't be fixed in post.)
4. **Ask once, early (estimating or order intake):** "Do you still have the original? Is this photo close to how it looks in daylight?" A second daylight phone photo with a white sheet of paper in frame beats any algorithm.
5. **Gold / silver / metallic paint** in the art photographs as yellow-brown. It can't be reproduced in CMYK. Offer a metallic spot ink or foil layer (our separation workflow).

## 3. The pipeline (in this order; the order is the craft)
Work on the whole image once, 16-bit/float, original kept untouched.

| # | Step | Default | Guard |
|---|---|---|---|
| 1 | Crop + perspective | Detect the artwork quad; fix keystone >2° | Never crop art content. Stats run on the artwork only (wall/frame ruins them) |
| 2 | Light denoise | Chroma denoise only; luma only if noisy | Skip on clean files |
| 3 | **White balance** | Neutral-pick if a grey card / paper border exists. Else 3 estimators (trimmed grey-world, white-patch p99, grey-edge) | Auto only if they agree within 4° and cast ≤8°. Disagree → **skip** (>8°) or half (4–8°) + flag. Paintings with a dominant hue fool every estimator |
| 4 | **Endpoints (levels)** | Same gain on R, G, B (monochromatic). Clip 0.1–0.3% black, 0.1% white. Target L\* ≈5 / ≈96 (white ≈ RGB 250, speculars only at 255) | Max shift 10 L\* each end (cal). Never per-channel Auto Tone/Auto Color: they strip intentional colour |
| 5 | Uneven light | Low-frequency flat-field at 50–80% | Only if a smooth fit explains it; can erase a painted sky |
| 6 | Tone curve | Mild S only if still hazy (L\* p5–p95 < 55) | Contrast gain ≤10%. CLAHE off (amplifies canvas weave) |
| 7 | **Colour** | Faithful: vibrance only on a flat photo (mean C\* < 18 and hazy), v 0.10–0.20, max +15% mean chroma | Enhanced: LAB boost, a/b ×1.10–1.15 about neutral + mild L curve, at ~75% strength (Margulis "colour boost") |
| 8 | Upscale | Lanczos to ≤2× | AI restoration upscaler only if ppi <150, flagged; consistency check SSIM ≥0.97 (cal). Never "creative" upscalers |
| 9 | **Sharpen last, once, L channel only, at final size** | 300 ppi near view: r 1.0–1.5 px, 60–100%, thr 2–4. Arm's length (A3+): r 1.5–2.0, 80–120%, thr 3–5 | Cap 100% on paintings (canvas weave, craquelure). Halve it if the phone already sharpened (halos) |
| 10 | Soft proof + gamut | RGB→CMYK→RGB round-trip ΔE00; >3 = out of gamut | If >5% out of gamut: pull the specific hue (blues, cyans, greens, violets go first) a little before converting, or trial Perceptual |
| 11 | **Convert** | See §4. Relative colorimetric + BPC by default | Perceptual only when it wins on p95 ΔE (it didn't on 0752: 71% of pixels shifted >3) |
| 12 | TAC + format check | TAC ≤ profile limit; profile embedded; ppi tag | Never edit or sharpen in CMYK after converting |
| 13 | Human grade | Three-up: received · corrected (screen) · soft proof on paper, plus flags | Designer approves or nudges; nothing goes to the customer before this |

## 4. Profiles, ink limits, paper
**First ask the vendor what they want:** (a) our RGB master and their RIP converts to their press, (b) CMYK in a named profile, or (c) their own device profile. Digital presses usually want (a) or (c). Always keep the RGB master next to any CMYK file.

| Paper | US vendor | EU vendor | TAC |
|---|---|---|---|
| Coated | GRACoL 2013 (CRPC6) | PSO Coated v3 (FOGRA51) | 320% / 300% |
| Uncoated | GRACoL 2013 Uncoated (CRPC3) | PSO Uncoated v3 (FOGRA52) | 280% / 300% (real uncoated work 240–280) |

- **Never convert to a coated profile for uncoated paper** (more dot gain, smaller gamut, slower drying, set-off). Re-tagging doesn't fix it; reconvert from the RGB master. FOGRA39 is legacy; use it only if a vendor asks.
- Uncoated stock: expect ~15% less contrast range and ~25–30% less colour than the screen (measured on 0752). Faithful mode's endpoint step is what wins most of that back.
- Profiles: ICC registry / ECI downloads. Fine to use and embed; don't re-host or edit them.
- Hand separations reference (Margulis / trade practice, coated): highlight 5C 2M 2Y 0K, shadow ~80/70/70/70, neutral = M=Y with C a few points higher (50/40/40 mid-grey, not 50/50/50). GCR light/medium on coated; avoid heavy GCR on uncoated.

## 5. Metallic spot ink with a CMYK image
- Gold areas: a named 100% spot layer, no tints, no hairlines.
- **Knockout vs overprint is a vendor question.** Most pressmen knock CMYK out under a solid metallic; some print metallic first, under the process inks. Ask before the plates are final.
- Uncoated paper dulls metallic ink (satin, not mirror). A double hit or a primer/varnish helps; foil is the upgrade.
- No published minimum line/gap for metallic ink was found. Get the number from the vendor and log it in production-rules.

## 6. QA gates (auto-approve vs flag) (cal)
| Metric | Gate |
|---|---|
| WB estimator spread | ≤4° to auto-correct |
| New clipping | <0.5% of pixels |
| Mean chroma change | ≤+15% in Faithful |
| Edit size vs received (median ΔE00) | ≤6; p95 ≤15 |
| Out of gamut (round-trip ΔE00 >3) | ≤5% |
| TAC | 0 pixels over the limit |
| Neutral cast after (a\*, b\* of near-neutrals) | under 3, or "unmeasurable" |
Anything over a gate goes to the designer with the reason in one line.

## 7. Customer side
- **Proof wording (add to art-print proofs):** "This preview is on screen. On uncoated paper the print is softer and a little less saturated than your screen. We prepared the file to stay true to your painting."
- **Physical proof for colour-critical art prints ≥16×20 in:** a test strip or section proof on the real paper. Market: $10 test strips (credited against the order), $35–75 per artwork for correction plus a proof, $50 "enhancement" add-ons, $75–125/h for heavy colour work. **Pricing is Austin's call. Logged in IDEAS-INBOX; nothing offered yet.**
- Approval language: approve as is / approve with changes / new proof.

## 8. Test plan
1. **Golden set:** 30–50 past art jobs from the order archive (phone photos, scans, pro captures). Run `prep_v0.py`, have Aurora/Tom grade each Faithful/Enhanced, and calibrate the (cal) gates from their accept/reject calls.
2. **Physical:** one 17×22 sheet on the real stock with four strips side by side (as received · Faithful · Enhanced · vendor RIP from RGB). Ganged with a live job it costs next to nothing. **Needs Austin's go (vendor cost).**
3. **Vendor matrix:** for each art-print vendor record the profile, knockout policy, metallic minimum line/gap and whether they want RGB.
4. **Then productise:** move the pipeline server-side (a Lovable edge function or worker) so it runs on every art upload without tokens (rule 10).

## 9. Test 1 result: PP-2026-0752 (Daniel, thangka photo, 17×22 in textured uncoated), 2026-10-05
Working copy 1800 px; soft proofs on GRACoL 2013 Uncoated with paper white simulated. Internal only; nothing was sent to the customer.
- **Input:** a hazy photo. The darkest 0.1% sits at L\* 26 (true black ≈ 5), contrast span 34.5, mean chroma 23.5, 0% out of gamut on uncoated. The problem is haze and lifted blacks, not saturation.
- **WB guard worked:** the estimators disagreed by 10.9° (ochre-dominant thangka), so the pipeline correctly skipped cast removal. A naive auto-WB would have stripped the warm ground.
- **On paper:** as received → contrast span 29.1, chroma 17.0. Coated-profile file on uncoated paper (the v01 class) → 28.7 / 16.2, the flattest. **Faithful** → 32.9 / 16.7 (blacks restored, edit median ΔE 2.1, barely visible). **Enhanced** → 34.7 / 19.0, closest to his screen look. Perceptual intent shifted 71% of pixels >3 ΔE: rejected.
- **Recommendation for 0752:** the production CMYK file = **Faithful → GRACoL 2013 Uncoated (CRPC3)**, built from his original RGB, replacing the FOGRA39 v01 file. (Or send the vendor the RGB master if they prefer to RIP it.) Faithful is a small correction toward the painting (median ΔE 2.1). Check it against proof v1's print simulation; if it matches or reads better, no new proof is needed. Enhanced only if Daniel asks for more punch.
