# Precedent archive ("case law"): status

Owner: Austin. Started 2026-10-06 (Cowork, from PP-2026-0754 Manny @ MG Capital).

## Why
Austin: "one of the quickest and best ways we're gonna get smarter … is by using previous orders as precedent." An agent advised a repeat customer against full-logo raised UV without checking that we printed exactly that in March (PP-2026-0048) and he reordered. House minimums are guidelines; precedent and downstream partners' judgment matter more.

## What shipped (2026-10-06)
- **Rules encoded** (standing overrides top block "precedent first"; `curation_knowledge` rows `531d289b` precedent-first, `02f31704` minimums-are-guidelines, `ecfdb6af` UV-on-small-text taste; all `austin_stated`, active).
- **Human feedback captured**: `feedback_events` `08b4899d` (staff, rule_candidate, on PP-2026-0754).
- **Bug fixed**: trigger function `curation_draft_from_feedback` called `btrim(jsonb)`, so every `feedback_events` insert failed (last saved row before the fix: 2026-10-05 19:53 UTC). Hot-patched by SQL 2026-10-06 ~08:30 UTC. Rollback = the previous definition (same body with `btrim(NEW.correction)`); PRECEDENT-1 asks Lovable to capture the fix in a migration. Review Desk / Journal grades made in that window may have been lost: ask graders to re-grade anything from Oct 5 evening–Oct 6 morning.
- **PRECEDENT-1** (Lovable, plan mode, queued 2026-10-06 ~08:35 UTC, msg `umsg_01m485j4nme1hrdvzssbk3ywzd`): `job_precedents` table + backfill + nightly refresh + `find_precedents` / `precedent_set_metrics` / `precedent_set_verdict` RPCs + Precedents card and grading tab. Prompt: `lovable-prompt-PRECEDENT-1.md`.

## Pending
1. Review Lovable's PRECEDENT-1 plan, approve, build (Austin publishes).
2. Until it's live, agents check precedent by hand: `production_files` (bucket `production-files`, category `spot_uv_mask_*`, `foil_mask_*` …) for the customer's past orders, then Drive (job-number folders → "Print Ready Files"; the public-link download works from the cloud workspace).
3. Distill the FSEA "Designer's Guide to Foil Stamping & Embossing" (Drive `1tQglwGkFunJLRiJ_n6SKQ7-cQm5GhhsX`, 750 KB) into **draft guidance** rows: flags and tips only, never hard fails. Austin warned it could make checks too rigid. Confirm with Austin it's the handbook he meant.
4. Recalibrate the line-width guideline from real jobs once precedents carry metrics (Austin + Tom saw ~0.3 mm foil print fine).

## Next step
Read Lovable's plan reply on PRECEDENT-1 and approve or adjust.
