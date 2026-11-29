# VENDOR-ROSTER-1b · Apply the parked roster migration (live VQRs are broken) + CLF stays a manual backup

**Status:** drafted 29 Oct ~06:20 UTC, held then for Austin's go on the live migration. **Austin gave the go at 29 Oct ~17:45 UTC** ("scheduled for our morning dev tomorrow when the traffic is low"; `claude/agent-ops/override-2026-10-29-morning-dev-vqr-vat-cta.md`). Queued for Fri 30 Oct ~06:17 UTC by timer, first of three morning jobs. Re-checked 29 Oct 17:40 UTC: `vendor_quote_requests` still lacks `rfq_round_id`, `directory_id` and `recipient_email`, and `vendor_id` is still NOT NULL.

## Why it's urgent
Every `vendor.request_quote` since VENDOR-ROSTER-1 went live fails with "Could not find the 'rfq_round_id' column of 'vendor_quote_requests' in the schema cache". Last success: 28 Oct 20:33 UTC. First failure seen: 29 Oct 06:1x UTC (cowork, PP-2026-0922 to Hank). The live code expects the columns from `.lovable/pending/vendor-roster-1.sql`, which was parked and never applied. Until it is, Ask vendor, Bob and the agent VQRs are all down. Fallback: Gmail RFQs.

## Prompt (send as is)
We are inside the 06:00–12:00 UTC migration window. BUILD only, do not publish. No AI, no cron.

1. URGENT: live "Ask vendor", Bob and agent vendor quote requests fail with "Could not find the 'rfq_round_id' column of 'vendor_quote_requests' in the schema cache". Apply `.lovable/pending/vendor-roster-1.sql` now, with the one change in point 2. Reload the PostgREST schema cache. Confirm read-only that `vendor_quote_requests` has `directory_id`, `recipient_email` and `rfq_round_id`, and that `vendor_id` is nullable.
2. Austin, 29 Oct: CLF stays available as a manual backup ("leave CLF in there, just in case, as a backup … not going to be our automatic metal hybrid NFC vendor anymore").
   - Do NOT set CLF to finish_only; keep lifecycle 'active'.
   - DO delete the three CLF `vendor_product_mappings` rows (Metal, Wood, NFC). Put the deleted rows in the reply and in the rollback.
   - Remove the hard-coded CLF fallback in `vendorLifecycle()` (FINISH_ONLY_VENDOR_ID / FINISH_ONLY_COMPANY_ID).
   - In every staff picker, CLF is listed last as "CLF · backup, manual only". It is never suggested, auto-assigned, pre-selected, or put in routing hints or agent vendor suggestions.
   - Keep the finish_only/retired mechanism for future vendors.
   - Update `eligibleProductionVendors()` (VENDOR-PICKER-FIX-1) and its tests.
3. Fix the pre-existing failing `roster.test.ts` (RFQ confirmation), or explain why it fails.

Reply with: the migration applied (time), the column check, the deleted rows, the files changed, and a rolled-back dry run of one `vendor.request_quote` against Hank. Run the full build and fix until it passes.
