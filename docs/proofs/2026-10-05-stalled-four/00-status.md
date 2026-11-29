# Four stalled proofs: 0740, 0745, 0746, 0749 (Cowork prepress session, 2026-10-05)

Austin, 08:03 UTC: "have the prepress agent and the AI vector engine do proofs for those four, and then ask Tom or Aurora to check them for quality."

## Shipped
All four were posted at 09:33 UTC via `proof.upload`. Each had a separate Pressman pass first, and all four came back PASS WITH NOTES. A Review Desk item was created automatically for each, due 06 Oct 09:33. The plates are attached to each order as an internal DRAFT note, and the thread holds are released.

| Order | Customer | Proof | Questions to customer | Key press changes |
|---|---|---|---|---|
| PP-2026-0740 | Jordan @ The Perecman Firm | v2 (proof 1eb683f6) | PLLC line 6 pt or 8 pt (default 8) | Seal copper flattened to one foil tone; ring/stem 0.62 mm; seal lettering in copper-tone ink C18 M50 Y75 K8 on both sets (strokes 0.27–0.40 mm fail foil law); 1/16 bleed added with the pattern continued |
| PP-2026-0745 | Al (card for Brandie Heredia, Unmarked Academy) | v1 (03651214) | Gold: Matte Gold 171M (default) / 101 / 104 | Cropped to 1/16 bleed; rich black floods; back ring 0.12 → 0.62 mm; U hairlines opened to 0.6 mm; edge PANTONE 219 C; QR untouched (flowcode.com/p/esWmSMxvUI) |
| PP-2026-0746 | Josh @ Abalone Art | v1 (1ecced34) | none | ABALONE +0.12 mm/side, so horizontals are 0.52 mm and the counters stay open (the order text said 0.6 mm; full 0.6 would close the A to 0.18 mm under raised foil); contact rasters re-set as vector; back chevron D2 pass (20% coverage) |
| PP-2026-0749 | Lindsey @ LCS Leadership Solutions | v1 (c7e06c05) | "as sent" (default) vs "our take" (no grey flood on cotton); gold 171M default | PNGs rebuilt as vector (LCS + name traced, caps set in Public Sans); LCS hairlines 0.50 → 0.68 mm; trimmed 0.023 in of background top/bottom |

## Update 17:40 UTC: PP-2026-0740 proof v3 (vector fronts)
- Trigger: Tom's Review Desk escalation at 13:22 (rasters in the front plate; tiny CMYK seal in the QR). It reached nobody (Escalate-button bug; fix = PRR-2).
- v03 fronts for both sets: zero images, zero live fonts, CMYK only.
  - Lockup: column mark redrawn as geometry; headline in Rubik Medium and subheads in Rubik Regular, outlined; her raster had clipped the M of FIRM.
  - QR: rebuilt module by module (version 3, 29×29, 0.595 mm square modules; hers was stretched 3.5% with the bottom row clipped). It decodes qrco.de/bffgX3 down to 100 dpi.
  - QR centre: copper disc + column mark (5.36 mm), no lettering.
  - Backs and foil masks: v02, unchanged.
- Posted as proof v3 at 17:35 UTC: msg 9bac17ca, agent_commands 22729af4, review 7f05fa3c.
  - The review has all seven file roles: source, proof, preview, master_svg, layer_svg, and two package_files.
  - Text check filled.
- Old review 9646a8cd closed `sent_back`, credited to Tom (chips prr_raster_in_plate, prr_under_minimum).
- Internal order note f94973d2 has the v03 plates attached.
- Production Key delta: S1/S2 FRONT 1 rows are now `_v03`; I3 = PASS.
- Tom emailed twice (Gmail thread 1a10cff558f90fb5): the answer, then "v3 is on the desk, grade it".
- Build scripts: `claude/proofs/2026-10-05-stalled-four/pp-0740-v3/` (build_v03.py, typeset.py, patch_proof.py).
- **Next:**
  - Tom grades review 7f05fa3c.
  - Jordan approves v3 or answers the PLLC question; the 12 h nudge clock restarts from 17:35 UTC.
  - Vendor packet = v03 fronts + v02 backs/masks. Set 2 RF-X-COPPER is still an OPEN vendor item.

## Pending
- **Tom:** grade all four on the Review Desk, asked for by 18:00 UTC today (Taskmaster note 2fd0a074). Aurora is backup.
- **Customers:** approve or answer. The Orders Autopilot owns the threads again; 12 h nudges are due about 21:33 UTC.
- **Before any vendor packet:**
  - **0740:** the Set 2 custom raised copper (RF-X-COPPER) needs the vendor to confirm minimums and buy-in. Set 1's hot copper needs a light kiss, so nothing shows through on the front (her rule).
  - **0745:** the vendor must confirm the 32pt soft touch is two plies, foiled before mounting (his ask #3). The colour step is the 219 C edge pull, photographed with the gold on his stock.
  - **0749:** Francis to confirm the cart product includes printing (the grey flood and the black back text). If she picks "our take", re-export the plates as v02 without the flood.
  - **0746:** fix the order's `product_types` (it says hot_foil; the job is raised holo).
- **After approval:** a designer checks the print-ready plates before handoff (Austin's flow; see austin-decisions.md).

## Lessons
- The 0740 `order_source_files` held an unrelated old card. The real source was the Oct 1 creative attached on QR-2026-1006, so always cross-check the quote thread.
- 0746's EPS lived only as quote-message storage paths. To get signed URLs, post an internal `order.post_message` with `attachments: [{path, bucket}]`; the worker signs them.
- Ghostscript `-dPDFSETTINGS=/prepress` downsampled a QR raster to 300 ppi with JPEG compression. Turn downsampling off and use Flate.
- Stall detector idea, not built: a gate count for paid orders with art and no post-payment proof after 24 h. Not yet in IDEAS-INBOX.

## Update 6 Oct 00:45 UTC
- **Tom PASSED PP-2026-0740 proof v3 + v03 plates** (review 7f05fa3c: claimed 19:23, passed 19:53 UTC on 5 Oct, no reason chips).
- Jordan has not replied since v3 went out at 17:35 UTC. The Orders Autopilot owns the 12 h nudge (due ~05:35 UTC on 6 Oct).
- On approval, the vendor packet is the v03 fronts + v02 backs and masks, already graded. Set 2 RF-X-COPPER is still an OPEN vendor item.
