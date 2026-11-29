# PP / RPP / RRPP-2026-0543 · Annie Putman @ Hidden Gem Hypnotherapy · second content miss (updated 9 Oct 2026 ~05:45 UTC, Austin chat)

Internal only. Original PP-2026-0543 ($265.50, 100 × 16pt black uncoated, holo foil 2 sides, rounded) → free reprint RPP-2026-0543 → arrived 8 Oct with the SAME missing letters ("HYPNOTHERAPIS_", "HIDDENGEMHYPNOTHERAPY.CO_") → **reprint #2 RRPP-2026-0543 started 9 Oct**.

## Update ~05:45 UTC
- **Both Lovable builds are done, waiting on Austin's Publish:**
  - **PROOF-TEXT-1:** 18.5 cr, commit 22b4f82c, 69 tests including the HYPNOTHERAPIS and .CO cases.
  - **REPRINT-2:** 21.5 cr, commit ad0666d1, 53 reprints backfilled.
  - PROOF-TEXT-1 leftovers: the backfill on open orders waits on a cost OK; PDFs aren't rasterized before the read; no 30-min hold on check errors.
- **Follow-up rule from this case (Austin):** finished vector art is "separate only", never re-traced. Override `claude/agent-ops/override-2026-10-09-finished-vector-separate-only.md`; build FILE-PASSPORT-1 (`claude/estimating-dept/file-passport/00-status.md`).

## Update ~05:15 UTC (Austin: "add the two letters with the vector engine, new proof, render, package, Hank, Tom checks")
- **Not regenerated with the AI vector engine, on purpose.** The corrected plates already existed: designer-built in Illustrator on 9 Sep, the art Annie approved on 11 Sep. Preflight:
  - 0 fonts and 0 images;
  - one HOLO FOIL separation for all fills (22 front, 72 back); Registration only on the two crop-mark strokes;
  - margins ≥ 5.9 mm inside trim; lines median 0.47 mm, finest serif ~0.13 mm (> 0.1 floor);
  - T and M match the typeface at 1200 dpi.

  Regenerating would only add risk.
- **Proof v2 sent to Annie** on RRPP (cmd `da674dd4`, proof `fc2a9576`, msg `eede3d50`):
  - branded 2D proof JPG + PDF: real logo, front/back holo simulation, "Fixed in this version" with T/M in coral, "Read every line" list;
  - NB Pro render (render 1; render 2 dropped for back-layout drift). The phone is a placeholder in the render (house rule), and the message says so.
  - Message lines up with Francis's holdover offer.
  - Review Desk item `db43b891` (after_send).
- **Thread state found at 05:00:** Annie asked to expedite (04:08). Francis offered 100 flat 16pt matte 4/4 holdovers, 2–4 days (04:26), and she said yes (04:30). **Francis owns the RPP thread.** Orders Autopilot run 142 asked Hank for the earliest air date (production msg 04:57).
- **Holdover files built for Francis** (posted as an internal note on RPP with files):
  - `RRPP-2026-0543_HOLDOVER_{FRONT,BACK}_K-ONLY_v01.pdf`: the same vectors, K100 ground + K22 type on the black plate only (no registration halos), 1/8 in bleed, crop marks inked out, no fonts or images;
  - text read complete.
  - Gotcha found while building them: the corrected T and M sit in content stream 8, which also holds the crop marks. Fill colour is inherited across streams, so deleting "the crop-mark stream" deleted letters. Never drop a content stream from these plates; recolour operators instead.
- **Tom asked to check** plates + holdovers (Gmail `1a11f0fbf53cb16a`, Review Desk grade, "read by Tom"); Taskmaster `b794a736` (due 18:00 UTC, else Aurora; Francis task to key holdovers).
- **Approval gate (Austin):** Hank may make the dies now. The print GO after the die-film photo waits for Annie's approval of proof v2. Default if she is silent by Sat 10 Oct 12:00 UTC: GO anyway (same art as her 11 Sep approval) and tell Austin. Any change → plates v02, re-publish, Hank discards v01. Inbox `ea10b74f` to Orders Autopilot.
- Package v01 (`b5baf0d4`) stays as is: same files, already with Hank (acked 03:42 UTC, est. ship Oct 20 before expedite ask).

## Earlier today (03:00–03:35 UTC)
- Apology sent as Austin on RPP (msg `1d9da5b0`) plus a live chat pointer.
- RRPP created from RPP:
  - proof v1 carried (`273785a3`);
  - `order_reprint_facts` on RPP and RRPP;
  - vendor assigned; package v01 published, vendor emailed;
  - production message `1ccb48ab` (new dies, die-film + finished-card photos, no ship without GO, old-vs-new image, "which dies did you use?").
- Root cause of reprint #1: RPP had no package; the fix lived only in a Drive link; the old plate printed.
- Lovable: PROOF-TEXT-1 + REPRINT-2 sent (send log 9 Oct).
- Rules: `claude/policies/reprints-and-proof-text.md` + override 2026-10-09; curation rows; team brief.

## Pending
- **Annie:** approve proof v2 (default Sat 12:00 UTC).
- **Francis:** key the holdovers, post job # + tracking.
- **Tom:** grade plates + holdovers.
- **Hank:** air date, die-film photo → print GO → finished-card photo → ship GO → photo to Annie.
- **Austin:** publish PROOF-TEXT-1 + REPRINT-2 (both built) and FILE-PASSPORT-1 once built.
- **Orders Autopilot:** audit the 10 open reprints with no own package (policy §3).

## Next step
Orders Autopilot watches RRPP-2026-0543 every run (approval, die photo, GO). Francis ships the holdovers this week.
