# CMYK inversion, recurrence 13 Nov 2026 (PP-2026-1027) + vendor-file path · status

Cowork, Austin chat, 13 Nov ~05:30–05:55 UTC. Earlier history: `00-status.md` in this folder.

## Trigger
- Hank, WhatsApp 13 Nov 06:35 Berlin: "Unavailable file, color inversion" on `agent-1793917940987-PP-2026-1027_FRONT_1-CMYK_v02.pdf` (the lion painting came out as a negative). He also asked for the 1032 FRONT_1-CMYK v02 file.
- Francis sent the 1089 zip by WhatsApp because "system cannot publish".

## Root causes (verified)
1. **1027 FRONT_1 v02** (built 5 Nov by Orders Autopilot run 336, in package v1 since 6 Nov) is a DCTDecode Adobe CMYK JPEG with ColorSpace ICCBased N=4 and `/Decode [1 0 …]`. This is the 28 Oct defect. The 28 Oct rule (lossless, no Decode) wasn't followed by that build, and nothing server-side checks image encoding: prf-2 marks such files clean or unchecked. The old CMYK-guard prompt was never sent (no `inverted_cmyk` in the repo).
2. **1032 FRONT_1 v02** is clean (Flate, no Decode). Hank just never got it: production messages e8975f79 and f96e58aa (9 Nov) say "attached" but `file_urls = []`.
3. **1089**: approved 13 Nov 04:31. Plates v02 were uploaded 12 Nov but never registered (only the v01 SVGs are on the card), and there is no package. 7-day publish stats: 40 failed and 15 blocked. Causes: label over 120 characters, phone numbers flagged as BAD_URL_EMAIL, hung workers.
4. **Registry mislabels**: the original_filename doesn't match the object (1032 "FRONT_1-FOIL" = CUT file; 1089 "FRONT_1-FOIL.jpg" = production key; 1027 "BACK_1-SIDEB-FOIL.jpg" = comparison image).

## Done (short term)
- The `files.sign` ops action (agent_commands insert) returned 1 h signed links. That route works for any agent that needs to download plates from storage.
- **1027 FRONT_1-CMYK_v03**: lossless Flate re-embed, ICC colour space kept, no Decode. It renders the same as v02 in Acrobat (mean diff 0.26/255); the Illustrator-style render of v02 was off by 37/255 (inverted). Uploaded to `messages/order-f8bed9d8-…/agent-1794548749520-PP-2026-1027_FRONT_1-CMYK_v03.pdf`. **Not yet registered** (staff-only function).
- Three zips with bilingual READMEs handed to Austin for Hank:
  - `PR_PP-2026-1027_print-ready_v02`: FRONT_1 v03, foil v03 at 0.30 mm with the 0.40 mm v03b as an alternate, deboss v02, cut v02.
  - `PR_PP-2026-1032_print-ready_v04`: card plates, envelope dies, reference.
  - `PR_PP-2026-1089_print-ready_v01`: option B plates v02. The README says **no gloss pattern**: the customer dropped it before approval, but the order line text and Francis's 04:35 file request still say "gloss pattern".
- Every image in every PDF of all three packages was audited: the only defect was 1027 FRONT_1 v02.
- Lovable **VENDOR-FILES-SAFE-1** sent (`umsg_01m79q3xebfx5883vx18pmwgqf`, build only).

## Pending
- [ ] Austin sends the zips to Hank; Hank replies "files open OK".
- [ ] Staff: register 1027 FRONT_1-CMYK_v03 + FOIL v03 as current; register 1089 v02 plates; publish packages so the archive matches what went out (Austin's 28 Oct rule).
- [ ] 1032 envelope: Hank (13 Nov 03:40) says only foil-stamped inside the flap meets the date, at his price for that (see the production thread). Austin decides liner vs foil.
- [ ] My inbox-note insert to Francis/Orders Autopilot was refused by the session's safety check. Austin or Francis relays the two notes above.
- [ ] Austin: publish VENDOR-FILES-SAFE-1 once built; read the backfill counts (`vendor_unsafe_files`, `files_name_mismatch`).
- [ ] Orders Autopilot / Plate Room scripts: all raster plates through `cmyk_image_to_pdf()` (in `claude/prepress/pp_fix_cmyk_jpeg.py`); the server gate is the backstop.

## Next step
Check the Lovable reply for VENDOR-FILES-SAFE-1, then run the backfill and fix every blocked file on open orders.
