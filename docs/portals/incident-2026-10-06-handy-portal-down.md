# STUB: moved to Google Drive (housekeeper, 10 Oct 2026 12:46 UTC run)

**Drive:** `portals__incident-2026-10-06-handy-portal-down.md`, id `1BBwL-paDLVhCE1zUgJFkIrgAPtP2daN5`, folder "06 research, plans and status (closed)" (1Boo9rQYrEC-P6CISirqBri-AFtP-LS17). 3,447 bytes, md5-verified.

**What it was:** 6 Oct incident, RESOLVED 14:56 UTC: Handy's `/vendor` order list came up empty because one `.in("order_id", [...])` lookup over ~750 ids made a 27.8 KB URL → 400. Fix VENDOR-LOGIN-HOTFIX (`b22b11ff`, batches of 100 ids). SCOPE-1b live in the DB (Handy sees 60 days of non-quickship orders + own assignments). Rule: `claude/agent-ops/override-2026-10-06-least-privilege-and-light-portals.md`.

**Lessons kept here:** batch id lookups (URL limit ~20 KB); several admin screens were silently cut at 1,000 rows (fixed in IN-SWEEP-1); reproduce the logged-in path before telling anyone "fixed".

**Open at archive time:** IN-SWEEP-1 (`984d2c9f`) publish + review-request edge function redeploy; Austin: hide 4over ships_direct orders from Handy?, a vendor smoke-test login, reset or leave the QA account `fulfillment@printpeppermint.com` password.

**Restore:** Google Drive `download_file_content` with the id above (base64), decode, `project_write` back to this path. Row: `claude/housekeeping/index-2026-10-10.md` (Run 12:46).
