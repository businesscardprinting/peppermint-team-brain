# ARCHIVED to Google Drive — stub

This doc was moved out of the project on 2026-10-10 (scheduled housekeeper, run 00:46 UTC) because the project was over its size cap. Nothing was lost: the Drive copy was checked byte-for-byte (5,009 bytes) before this stub replaced it.

- **Original path:** `claude/designer-reviews/2026-10/aurora-0752-cmyk-review-27f56bff-42c5-43c5-8d7d-9bdd339cf910.md`
- **Drive id:** `1lNlsRFY8jo4gbXtexTfMSmYq4DZN8pvs`
- **Drive folder:** Peppermint Project Archive › 06 research, plans and status
- **What it was:** Designer Review Listener capture (6 Oct, 13:3x UTC) of Aurora's PP-2026-0752 Daniel Bitran note 27f56bff: page boxes match the gold v01 plate, overlay aligned, accepts 1/16 in bleed subject to vendor, and the CMYK review PDF names GRACoL 2013 Uncoated (CRPC3) but embeds no ICC. Listener verified: `claude/proofs/pp-2026-0752/build0752_cmyk_v01.py` writes the same OutputIntent with no /DestOutputProfile and no PDF/X version, so the press file has no profile either (House Spec §1 prefers PDF/X-4, which requires it). Refinement log P-26.
- **Lessons kept here:** embed the vendor-approved output profile in press files (PDF/X-4 needs it); consider lossless or q≥95 compression for fine-art press plates (the build uses JPEG q85; no House Spec row covers compression).
- **Open items at archive time:** gold ink code, overprint and vendor checks (P-25 / P-4, Francis); bleed rule conflict (House Spec §1 + AR-1 3 mm vs PREPRESS-LAW §4.5 1/16 in) is Austin's call; Q1 taste question (does the proof v1 print simulation read right next to Daniel's painting?) still unanswered; Daniel's paper photos owed. Order awaiting approval (DB check 10 Oct 00:48 UTC).

To read it: `mcp__Google_Drive__download_file_content` with the id (returns base64). To restore it: decode and `project_write` the full text back to this path. Index: `claude/housekeeping/index-2026-10-10.md`.
