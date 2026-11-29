# PP-2026-0860 · Krissy (Kristen Snow) @ Honeysuckle & Hellfire · tone-on-tone name too dark

Updated 5 Nov 2026 ~07:15 UTC · Cowork (Austin chat). Internal only.

## What happened
500 square 2.5 in cards, 20pt soft touch, blackberry flood, raised gold H&H, name "tone on tone", QR in ink. $283.50 paid 19 Oct. Proof v2 approved 20 Oct, shipped 30 Oct (UPS 1Z241Y710307412117). 3 Nov: name too dark to see. 4 Nov: 5 daylight photos; run matches the file.

## Verdict (5 Nov)
**Ours.** Our prepress set the name C44 M84 Y44 K65 on a K97 flood with no soft-touch warning; renders read clearer than print. Austin agreed: should have been caught by agents and humans. $0 reprint, no whoops invoice (none was ever sent). Austin also asked for a cleaner raised-foil mask (v02 edges jagged).

## Shipped 5 Nov
- Rules: `override-2026-11-05-reprint-fault-and-whoops.md`, `override-2026-11-05-contrast-check.md` (softened to warn-only, ~2:1 threshold), `override-2026-11-05-clean-mask-perimeters.md`. Script: `claude/prepress/clean_mask_perimeter.py`.
- Lovable: REPRINT-FAULT-1 + CONTRAST-CHECK-1 (`umsg_01m6n61pjfed4sea20sj04vs60`) and the amendment (warn-only contrast + MASK-EDGE-1, `umsg_01m6n7xzrjf9rrhtyb95pth2m8`). Build only; Austin publishes.
- Raised gold H&H plate rebuilt clean: FRONT_2-RF-SCX-GOLD-K100 v04 (bites closed, stems straightened, curves smoothed, IoU 0.975 vs v02, same registration).
- **Proof v4 sent to Krissy** 06:56 UTC, email delivered (proof `66d92fcf`, message `5e96ae45`, Review Desk `6bf27c10`): A cream ink (~16:1), B honeysuckle red ink (~3.9:1), C raised gold foil name at 1.6× (our pick). Asks her to reply A, B or C. Plates on PP-2026-0860: FRONT_1-CMYK v04A/B/C, FRONT_2 v04 (A/B) and v04C (C). Back v01 unchanged.
- **Reprint order RPP-2026-0860 created** (`408f2e1b`): 500, $0, `order_reprint_facts` attribution + fault_verdict = ours, price_preset free, UPS 2nd Day, status proofing, **release_hold on** until her pick. Production notes list the file pair per option.
- Handoff inbox note to orders-autopilot (`d9da8c85`): on her pick, confirm on the thread, carry the proof, publish the chosen pair + back, lift the hold, ping Francis to submit. Austin: submit as soon as she approves. Francis is prepped.

## Pending
- Krissy picks A/B/C (reply on PP-2026-0860).
- Orders Autopilot publishes the RPP package and lifts the hold; Francis submits on the same raised-foil line and posts the job #.
- Austin publishes the two Lovable builds once reported.

## Next step
Orders Autopilot nudges proof v4 at 12 h if silent (~19:00 UTC 5 Nov); no price talk on this thread.
