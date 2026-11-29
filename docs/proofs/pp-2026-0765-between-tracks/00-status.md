# PP-2026-0765 · William @ Between Tracks · print files v03 (7 Oct 2026, Cowork)

**Trigger:** Francis asked Austin whether the approved v02 plates were "clean or meant to look like that". They weren't: v02 was an auto-trace of William's 288 ppi chrome art → wobbly/grungy wordmark edges, slivers in E/R, blob A-dot, octagonal icon rings (envelope touching its ring), and traced contact type with letters touching ("betweentr a cksdj", "Howell, MI"). The chrome reference has clean geometric letters, so the grunge was a defect, not a style.

## Shipped (~12:52 UTC)
- **v03 plates**, same approved layout/sizes/foils (silent fix, no customer message):
  - Front wordmark: Nano Banana Pro flat redraw (Recraft image_edit, 40 credits, take 1 of 2) → each letter centred on its approved v02 position (row scale 1.335 / 1.379; engine letters matched v02 proportions within ~2%) → geometric true-up (`claude/vector-engine/trueup-kit-v1.md`). A-dot + bullets = true circles.
  - Waveform: same 12 bars and heights, even pitch 3.063 pt, width 1.74 pt, round caps; tapered line rebuilt smooth, 0.5 pt tips.
  - Tagline + all back text: real type, Onest Medium (best average fit of ~30 fonts to his letters). Contacts 7.0 pt, natural kerning (+0.35 pt on "tw"), start x 157 pt (1.7 mm further left), email ends 3.3 mm inside trim. Title "DJ / OWNER" 7.81 pt (his cap height).
  - Icons: true rings 0.39 mm (was 0.25 mm octagons), grown outward; Material Design glyphs (Apache-2.0) for phone/envelope/globe/pin, centred.
- **Pressman v03:** overlap 0; gold↔pearl ≥ 0.90 mm front (v02 0.68; house 1 mm → FLAG), 2.7 mm back; art ≥ 3.3 mm inside trim; no fonts, no images, K100 (`0 0 0 1 k`) only; min glyph gap 0.19 mm; TrimBox 3.5×2 in. Flags (accepted 6 Oct): waveform tips 0.18 mm, divider 0.32 mm, icon details ~0.17 mm. Residual micro-steps < 0.03 mm at some line/curve joins (invisible in print).
- Posted: internal order note (agent_commands `47dbf274`, order_messages `044d333f`, 🛠️ "Print files v03 replace v02") with 4 PDFs + 4 SVGs + 2 colour previews + `PP-2026-0765_v02_vs_v03.png`. Vendor portal production message `f3238099` to Hank: use v03, discard v02, confirm P81. Hank is back Thu 8 Oct, had not started.
- Build script: `claude/proofs/pp-2026-0765-between-tracks/build0765_v03.py`.
- **~13:25 UTC: Austin couldn't find the files** (they live only as attachments on the internal note; 0 `production_files` rows for this order, so the order's print-files area looks empty). Emailed Francis (francis.diman@gmail.com, cc info@) the 4 v03 PDF plates + 2 colour previews: Gmail `1a11687c7e0d08a9`.
- Note: 13:18 UTC vendor messages `9632849c` ("v02 replace v03, rolled back") then `d07c0c22` ("v03 replace v02") on FRONT_1, 0.4 s apart, most likely the FILE-CLINIC-1 build's test of rollback. Net instruction to Hank is still v03.

## Pending / next
- Hank's acknowledgement of v03 (+ P81 confirmation) on Thu. Francis watches the ack only.
- Lesson: agent-built plates must also be registered as order print files (production_files / File Clinic `files`), not only attached to a note. FILE-CLINIC-1 backfill should register v01–v03 with v03 current.
- Tom/Aurora coaching grade of v03 welcome (not blocking).

## Side ideas (not yet in IDEAS-INBOX; the inbox is too large to rewrite safely from this chat)
1. Auto-open a File Clinic ticket whenever the Pressman flags a plate.
2. Customer-side "request a change on my proof" with the same chat.
3. Strike-test card for hairline foil (ties to the 0.3 mm foil-minimum idea) — would settle the waveform/divider flags.
4. Pressman "roughness" metric (outline vs its smoothed self) to catch traced-chrome edges automatically.
