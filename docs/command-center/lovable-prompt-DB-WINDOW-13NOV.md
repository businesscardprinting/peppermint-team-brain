This message is one job: finish it in this turn and don't pick up other queued work.

# DB-WINDOW-13NOV · Apply every parked migration in `.lovable/pending/` (Austin approved, 06:00–12:00 UTC window)

> **Context.** Austin, 13 Nov 06:40 Berlin: "US is sleeping, great time to kick this off and publish… and any other lingering updates that need to be pushed through." Many builds parked their SQL in `.lovable/pending/` because they finished outside the window. Austin explicitly approves applying them now, including **REVIEW-ZIP-1** (was blocked by a session check on 12 Nov). He will publish right after this job, so the database must match what the code already expects.

**Do not apply anything before 06:00 UTC.** Check the clock first; if it's earlier, wait until 06:00.

## Step 1 · Inventory (report, then continue without waiting)
List every `.sql` file under `.lovable/pending/` (not `applied/`). For each, check the live database: do its tables, columns, functions, triggers, policies and indexes already exist with the same definition? Classify each file:
- **A. Already live** → move the file to `.lovable/pending/applied/` (no SQL run).
- **B. Schema, not yet live** → apply in Step 2.
- **C. Data step** → only the ones named in Step 3.
- **D. Superseded / do not run** → listed below; move to `.lovable/pending/superseded/` with a one-line note at the top.

Known files (there may be more; handle the rest by the same rules): `grid-1.sql`, `bundle-pick-2.sql` (its five columns were already applied last night as `0705_hotfix_bundle_pick_2_columns`; apply only what isn't live), `bundle-pick-2-gate.sql` (the `order_payment_gate` replacement), `bundle-pick-2-qr1977.sql`, `qty-runsize-2.sql`, `qty-runsize-2-data.sql`, `qty-runsize-2-tests.sql`, `review-zip-1.sql`, `ship-split-1.sql`, `ship-split-1-data.sql`, `email-delivery-guard-1.sql`, `perf-ssr-1.sql`, `studio-deadend-2.sql`, `vendor-roster-1.sql`, `vendor-ack-fix-1-report.sql` (read-only), `quote-full-request-1.sql`, `promise-reprint-1.sql`, `handy-truth-1.sql`, and anything parked by LINE-ETA-1 or PAY-GATE-OVERRIDE-1.

## Step 2 · Apply schema files (class B)
- Dependency order (read each file's references; ship-split before line-eta; gates after the columns they read). Each file in **its own transaction**, as a normal numbered migration with a clear name (e.g. `07xx_grid_1`), then move the source to `applied/`.
- Before any file that **replaces an existing function or trigger** (payment gate, status guards, `order_payment_gate`, `mark_quote_paid_offline`, assignment guards): run that feature's own SQL/unit tests first; afterwards run a rolled-back smoke test proving the existing behaviour still holds (an unpaid order is still blocked; a fully paid order still passes; a team override per PAY-GATE-OVERRIDE-1 passes).
- If a file errors: roll it back, don't retry with edits beyond an obvious ordering fix, mark it **FAILED** in the report and continue with files that don't depend on it.
- **Never** run anything destructive (DROP TABLE/COLUMN, DELETE without a WHERE tied to a test row, type narrowing). If a file contains one, skip it and report.
- After all applies: every edge function and server function deployed today must still work against the schema. Specifically re-check `get-public-quote` (QR-2026-1904, QR-2026-1977, QR-2026-2019 return 200), `quote-pay` dry path (create and immediately expire a session on QR-2026-1983, no payment, restore status), the order page load for a recent paid order, and `/ops-grid` RPCs for each role inside a rolled-back test.

## Step 3 · Data steps (class C), only these
- `ship-split-1-data.sql` (PP-2026-0915): run only if its effect isn't already present.
- `qty-runsize-2-data.sql`: only under the condition written in its own header/report (PP-2026-0992 repoint only if nothing fires); otherwise skip and say why.
- `qty-runsize-2-tests.sql`: run inside a rolled-back transaction and report pass/fail.
- `vendor-ack-fix-1-report.sql`: read-only, run and paste the result counts.
- GRID-1: after `grid-1.sql`, run the authenticated hub / press / staff checks listed in `docs/grid-1-report.md` inside rolled-back transactions.

## Class D · do NOT run
- `bundle-pick-2-qr1977.sql` — **superseded.** Austin's rule 12 Nov: small team-set quotes go out as ONE line item, not optional per-person lines; QR-2026-1977 is being re-cut that way by the quote team. Move it to `superseded/`.

## Report
Write `docs/db-window-13nov-report.md`: one row per file → class, migration name applied (or "already live" / "skipped: reason" / "FAILED: error"), smoke-test results, and anything Austin must decide. Also list any edge or server function that reads a column that is still not live after this job.

## Do NOT change
Application code (except moving files between `pending/`, `applied/`, `superseded/` and fixing a test path that points at a moved file), prices, quote content, Stripe, emails. No AI, no cron. **Don't publish** (Austin publishes after this). Run the full build at the end (`bun run build`) and fix only path breakages from the file moves.
