# File Clinic: status

Owner: Austin (asked 7 Oct 2026 in Cowork). Rules: `claude/agent-ops/override-2026-10-07-file-clinic-and-clean-vectors.md` and `claude/agent-ops/override-2026-10-07-vendor-alerts-and-team-engine.md`.

## Why
- **12:15 UTC:** Francis couldn't tell if the PP-2026-0765 plates were clean or "meant to look like that", and had no way to ask about them or get them rebuilt except through Austin.
- **~16:00 UTC:** Francis asked why Hank "didn't see the PRF files I dragged in the production ZIP". Austin wants every teammate to be able to prompt the AI engine directly, with a designer always available as the other choice, for print-ready files, plate fixes and proof revisions.

## Design (decided)
- **Where:** a Print files card on the order and quote pages, the `/admin/file-clinic` queue, and the vendor portal. One shared component set.
- **Versions:** kept in the `files` registry (`lineage_key`, `version`, `replaces_file_id`, `is_latest_version`, `build_notes`, `made_by`). Nothing is ever overwritten. Staff make a version current; a new version never becomes current on its own.
- **Requests (FILE-CLINIC-2):**
  - Kinds: question, change, build_print_ready, proof_revision, proof_and_files.
  - Maker: the AI engine or a named designer. Rush is available.
  - Proof revisions are drafts, and staff send them.
  - "Publish to vendor" builds the package from the current versions.
- **Engine:** the Plate Room worker, `trig_01UDsqfz4CGCXgjzcotQqgs3`.
  - Runs hourly at :56 since 7 Oct 16:29 UTC (was every 2 h). A gate query runs first; at most ~$3 per run; Opus.
  - The prompt was updated for the new kinds and points to the 0750 worked example.
  - Later: a server-side Plate Room using the Claude API code-execution tool.
- **Vendor alerts (FILE-CLINIC-2):**
  - Email + bell on publish, on supersede, on our production messages (10-min debounce) and on assignment. All logged.
  - "Got it" acks.
  - `file_urls` chips that re-sign the link on click.

## Shipped
- 7 Oct ~12:55 UTC: **FILE-CLINIC-1** sent (`umsg_01m4b6ynave2fr3btrhdsetzge`), built 13:22, not yet published.
- 7 Oct: PP-2026-0765 v03 rebuilt by hand (`claude/proofs/pp-2026-0765-between-tracks/00-status.md`).
- 7 Oct ~16:20 UTC, diagnosis of "Hank didn't see the PRF":
  - Publishing notifies nobody.
  - Drops create drafts.
  - 0742 and 0708 were assigned with no package; their plates exist only as message links, and the vendor page never renders those.
  - Francis's 6 packages from today are published and visible.
- 7 Oct ~16:27 UTC: **PP-2026-0750 print-ready v01** built.
  - Status doc: `claude/proofs/pp-2026-0750-tatcha/00-status.md`.
  - Registered in `files`. Internal note posted.
  - Emailed to Francis, cc Austin (Gmail `1a11739fb6c87d3c`), together with the diagnosis.
- 7 Oct ~16:36 UTC: **FILE-CLINIC-2** sent (`umsg_01m4bkg14rftm9mnf9qk029p90`), BUILD only.
  - Prompt: `lovable-prompt-FILE-CLINIC-2.md`.
  - Includes the training article "Print files, File Clinic & the AI engine" with 6 illustrations.
- Explainer and mockups page for Austin: artifact "Print Files Engine" (https://claude.ai/artifact/PjSvWtX9svHNQH9AUgD7fj). The illustration PNGs are embedded there and attached to the Lovable message.

## Pending / next
1. Read the FILE-CLINIC-2 report: Part 0, the Resend path for site routes, tests a–g.
2. Austin publishes in this order: RESILIENCE-1 → FILE-CLINIC-1 → FILE-CLINIC-2 → GROUPQTY-1.
3. Francis: package and publish **0742** and **0708**. Until FILE-CLINIC-2 is live, follow every publish with a one-line vendor message.
4. 0750: Alec's type check (the thread promise), then Francis publishes and assigns Hank. Ship window due Fri 9.
5. Smoke tests after publish:
   - Francis requests print-ready files on a test order (AI and designer).
   - Publish to vendor on a QA vendor.
   - Hank's "Got it".
6. Tell Francis, Bailey, Tom and Aurora: point them to Admin → Training → "Print files, File Clinic & the AI engine".
7. Spec the server-side Plate Room (Claude API code execution + Files API) once the queue has real traffic.
