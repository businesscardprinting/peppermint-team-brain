# PP-2026-0750 · Diane Kim @ Tatcha (Alec / Alexandra Schilling) · print-ready files v01 (7 Oct 2026, Cowork)

VIP. Two lines, $494 paid 2 Oct: **Letterpress Edition 100** (2×3.5 in vertical, 32pt cotton, contact side PMS letterpress deboss + purple-side offset flood, no foil) → Hank; **Digital Edition 250** (32pt uncoated, CMYK 4/4, purple painted edges) → quick-ship line. Proof v1 approved 11 Sep (Beatriz).

## Why it was stuck
Beatriz left; the agent couldn't set Diane's type because Alec's file (Rob Hawk template) embeds a Siaga subset missing D I N E M (bold) and E x u v d (regular). 12:14 UTC 7 Oct the thread asked Alec for the outlined original or Siaga files, and promised: "I'll rebuild the type from the proof you approved and show it to you before anything prints." Siaga is commercial (maxibestof.one); not bought (money gate).

## Shipped (~16:27 UTC, Austin's ask in Cowork)
- `PP-2026-0750_FRONT_1-LP-PANTONE-2695U_v01.pdf`: contact side, K100, 153×261 pt (1/16 in bleed), TrimBox.
- `PP-2026-0750_BACK_1-OFFSET-PANTONE-7676U-FLOOD_v01.pdf`: full-bleed flood, seal knocked out.
- `PP-2026-0750_DIGITAL-250_CMYK-4-4_v01.pdf`: 2 pages, the customer's own CMYK (text 79/90/33/22, flood 36.8/38.4/3.2/0); the K5 paper-preview background was dropped. The proof's "CMYK 87/38/3/0" back value was a typo.
- `PP-2026-0750_proof-v1_vs_print-ready-v01.png`: side by side (internal; no Peppermint logo, not customer-facing).
- How the files were built: the wordmark and seal are the customer's Illustrator vectors 1:1. Type uses the Siaga outlines extracted from the PDF (fontTools), and the 9 missing glyphs were constructed from Siaga parts: E = F + bar; u = n rotated; d = b mirrored; v and x from Siaga stroke widths; bold I/E/D/N/M from the H stem, B bars, H crossbar and O bowl. Baselines and centring are the template's; the phone is removed and the email sits on the phone baseline (as in the proof).
- Pressman: min glyph gap 0.18 mm, art ≥ 4 mm inside trim, no fonts or images. 6 pt contact type (stems 0.18 mm): advise a light-to-medium deboss.
- Posted as an internal note (agent_commands `7ae8213d`, order_messages `b358fa86`). Registered in File Clinic `files` as v01, current: `1b675953` FRONT_1, `08bf0fb7` BACK_1, `eebc05f3` DIGITAL.
- Emailed to Francis (cc Austin). Aurora posted the Drive "Print Ready Files" link 16:36 UTC.
- Build script: `build0750.py` (this folder). Lesson: skia-pathops `OpBuilder(fix_winding=True)` silently drops counters (0, 9, o, d, a). Use simplify + pairwise op instead.

## Type check (Orders Autopilot run 107, 7 Oct ~17:05 UTC)
- **Sent to Alec** (cmd `871a0426`, msg `8f9def87`, emailed): `PP-2026-0750_type-check.jpg`, a Peppermint-branded sheet (approved proof v1 vs press-ready contact side + 2× close-ups of every line). Purple side described as unchanged (same seal, the purple from his file).
- **Default:** no reply by **Fri 9 Oct 16:00 UTC** → goes ahead exactly as shown. A change request → fix the plates before Hank presses.

## Pending / next
1. Francis: package the 2 letterpress PDFs → **Publish** → assign Hank (or **Publish to vendor** once FILE-CLINIC-2 ships); Hank holds pressing until Alec's OK or Fri 16:00 UTC. On Francis's 7 Oct publish list (email 1a11752e).
2. Digital 250 → quick-ship order with a purple edge.
3. Ship window promised to Alec by Fri 9 Oct.
4. Pantone check: the proof lists 2695 U (contact) and 7676 U (flood); the 2 Oct quote copy said "same purple". The approved proof wins; flagged to Francis.
