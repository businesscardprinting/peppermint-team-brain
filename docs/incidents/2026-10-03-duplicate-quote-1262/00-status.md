# Incident 2026-10-03: duplicate quote QR-2026-1262 (William Heilman, Between Tracks)

Owner: Cowork (Austin asked "is this an agent loop?" ~14:40 UTC).

## Verdict
Not an agent loop. The customer made the duplicate himself.
- **03:22 UTC:** QR-2026-1261, from the homepage brief, with 0 files. `storage.objects` shows nothing uploaded for that submit, so he didn't attach anything; the site didn't drop his files.
- **03:28:** Quote Autopilot quoted 1261 ($395/$445/$595) and asked for his files. That message told him "our uploader dropped them on our end", which was wrong.
- **03:30:** he submitted QR-2026-1262: same brief, 8 attached files, and a ChatGPT-written note ("please treat this as a follow-up… sorry for the duplicate request"). He had no way to add files to 1261, so he made a new quote.
- The old BriefField uploaded 14 objects (8 PNG, 6 PDF) but attached only the 8 PNGs. The 6 PDF originals were orphaned. That is the UPL-1 bug, fixed in commit 970b57185.
- **04:32:** Autopilot flagged 1262 as a DUPLICATE and did the preflight on 1261, but only *recommended* archiving 1262. Nothing archived it, so it sat as "New".
- **07:28:** preflight + layout proof resent on 1261 ("I've folded them into your original quote"). The customer is fully answered.

## Fixed (14:52 UTC)
- QR-2026-1261: 1262's 8 PNG URLs added to `file_urls`; all 14 uploads (incl. the 6 recovered PDFs) registered in `files`, tagged `recovered`, `from:QR-2026-1262`; internal note telling designers to use the PDFs for the vector rebuild.
- QR-2026-1262: closed ("Duplicate request") and archived, with an internal note. No customer email.
- Sweep: one other stranded duplicate, QR-2026-1241 (Ellis & Thomas, duplicate of QR-2026-1209), closed and archived.

## Prevention
- `claude/agent-ops/standing-overrides.md`: autopilots now merge duplicates themselves, and must check storage before blaming the uploader.
- **DUP-1** (Lovable, sent ~14:55 UTC, done ~16:10 UTC, commit 0557ead34d55f97e7a5635a75eb841d032d5cc9c, 23.6 credits).
  - **Live now:**
    - migrations 0185/0186: columns `related_quote_id` and `merged_into_quote_id`, trigger `link_possible_duplicate_quote_after_insert`, functions `merge_quote_into` and `dismiss_possible_duplicate_quote`;
    - Ops Bus action `quote.merge`;
    - edge function `submit-quote`.
  - **Needs Austin's publish:**
    - "Add files to this request" on the confirmation screen and quote page;
    - the "you already have a request" prompt on the intake forms;
    - the possible-duplicate banner and Merge / Not a duplicate buttons in the admin.
  - **Tests:**
    - desktop and iPhone: adding a PDF and an .ai to the same quote passed;
    - SQL merge passed, and a merge onto a quote with an order was refused.
  - **Backfill:** 0 merged. Linked 1208→1199 and 1158→1156 for staff to judge, plus 1270→1268 (Nadia, separate incident).
- **DUP-1b** (Lovable, sent ~16:20 UTC, done ~17:45 UTC, commit fefd3cb0a110ad8a03a40e27aaef01f6fe5e6921, 10.2 credits).
  - "Add to QR-XXXX" from the public form now works without the private link. It submits as a new request, and the server merges it only when the email matches and the target is open with no order.
  - Public-form additions stay staff-only on the target, so nothing becomes visible to the customer from a stranger's submission.
  - House @printpeppermint.com addresses are excluded from duplicate flagging.
  - **Tests:**
    - desktop: adding to an open QA quote merged it and closed the new one, and the file showed on the target as staff-only;
    - iPhone: a target with an order produced a normal linked new request, no merge;
    - QA data cleaned up.
  - **Verified in the DB 17:49 UTC:**
    - 1177/1178/1180 `related_quote_id` cleared;
    - the trigger excludes printpeppermint;
    - 0 open QA quotes;
    - 1261 quoted, and 1262/1241 archived.

## Open
- [ ] Austin publishes (DUP-1 + DUP-1b frontend)
- [ ] After publish, autopilots use `quote.merge` (already in the overrides)
