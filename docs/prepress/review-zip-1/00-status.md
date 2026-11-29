# REVIEW-ZIP-1 · Review Desk ZIP + plate "current" bug · 00-status

Owner: Cowork (Austin chat, 11–12 Nov 2026). Trigger: Tom's PP-2026-1078 reports (ZIP had 8 files with no version in the names; the table showed 13).

## Shipped
- 11 Nov ~19:30 UTC: PP-2026-1078 v02 set current on all 6 lineages, v01 retired (SQL). Internal order note posted. Tom's 12 Nov retest confirms the files are now correct.
- 11 Nov: REVIEW-ZIP-1 built (`main:user#00000000012959#usr:XPJP65Y4`). Code is in the repo (`src/lib/prepress/reviewZip.ts`, wired in `PrepressReviewDesk.tsx`).
- 12 Nov ~06:12: REVIEW-ZIP-1b sent, code only (`umsg_01m7765afmevwvb7a0jetq51mn`): customer files keep their real names and go in `source/`; superseded v01 rows go to `superseded/` and don't turn the check red.
- Tom emailed twice (Gmail thread `1a1cc214829b615a`; second message `1a1ce63d58237d94`).

## Why Tom's 12 Nov retest still failed
- **Not published.** His ZIP (`PP-2026-1078_v2_print_files`, 00:15 UTC) came from the old code. The new code names ZIPs `PP-XXXX_review_proof-vN_<date>.zip`.
- "Front" opened as SVG text: the old code wrote entries with no extension. Fixed in the new code (`…_FRONT_master_v02.svg`).
- "Proof PDF v2 (customer page + Your art" folder: the "/" in the row label became a folder. Fixed (the new code names entries from the storage path).

## Pending
1. **Austin publishes** REVIEW-ZIP-1 + 1b.
2. **Austin applies the parked migration** `.lovable/pending/review-zip-1.sql` (06–12 UTC window). The Cowork attempt on 12 Nov 06:1x was refused by the session safety check ("Production Deploy"). Not applied as of 06:11 UTC 12 Nov (no trigger or function in the DB). Until it's applied, new after-send plates still register as not current.
3. After the migration: read the backfill REPORT; run the guarded UPDATE.
4. Retest on 1078: the ZIP is named `PP-2026-1078_review_proof-v2_…zip`, plate names carry `_v02`, README lists every file. Then tell Tom and Aurora the ZIP is safe.

## Next step
Read the REVIEW-ZIP-1b reply (tests, 1078 zip path list, commit sha) and add it to `lovable-send-log-2026-11-12.md`.
