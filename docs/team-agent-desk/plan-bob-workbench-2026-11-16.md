# Plan + status · Bob Workbench (variable data + any file job the team asks for) · 16–17 Nov 2026

Trigger: Austin, after Cowork built PP-2026-0924's 152 guest-addressed envelope fronts. He wants designers and order processors to run jobs like this through Bob (our Claude API connection), not through his Cowork. (Team Agent Desk initiative; this file is the Workbench lane's status. `00-status.md` should carry a pointer to it on the next full rewrite.)

## Status (17 Nov ~06:30 UTC)
- **Sent WORKBENCH-1** `umsg_01m7m2rsx9e09rppb98pjpqreb` (06:25 UTC, BUILD only, one additive migration, no new edge function), queued behind OPS-HOURS-OFF-1. Prompt: `claude/team-agent-desk/lovable-prompt-WORKBENCH-1.md`. Logged in `claude/command-center/lovable-send-log-2026-11-17.md`.
- **Code check before sending:** BOB-SEE-1 tools are in the code (`view_files`, `make_dieline`, `register_file`, `publish_print_package`, `draft_vendor_message`), and so are BOB-400-FIX-1's `sanitizeTools()` guard and name test. No code-execution wiring exists yet. Publish state not checked: Austin publishes.
- **Recipe #1 built:** `variable-data-envelopes-v1.zip` (887 KB, sha256 `74ea37881f5f547354b3725f1b78f832a6841f0605234a4ab57036206934badd`), attached to the Lovable message for smoke only and delivered to Austin to upload in /admin/workbench after publish.
  - Contents: SKILL.md; `measure_master.py` (reads the designer's live-text master → job.json; on Tom's master it reproduced 32.3797 / 17.9887 pt, 1.2 leading, 28.204 gap, CMYK 69.4/20.4/40/3.5); `make_envelopes.py`; `package.py` (contact sheets, QC overlay, README, ZIP); `shaper.py` (pure-Python liga + GPOS pair kerning); vendored pure-Python fontTools (4.9 MB).
  - Uses only the API container's preinstalled libraries (openpyxl, reportlab, pypdf, pypdfium2, pdfplumber, pillow). No HarfBuzz or PyMuPDF.
  - **Verified:** the shaper matches HarfBuzz on all 1,426 lines in both fonts; the PP-0924 rebuild is pixel-identical to Cowork's released v01 on all 152 pages (0 px diff at 100 dpi); the PDF holds 0 font objects.
- **Unknowns the smoke test settles:** whether PDF/TTF/OTF inputs upload directly or need the base64 fallback (the docs list CSV/Excel/JSON/XML/images/text), and the exact Skills API upload form.

## Next steps
1. Read the WORKBENCH-1 reply (Part 0 findings, runtime pattern, smoke results) into this file.
2. Austin publishes (BOB-SEE-1 + BOB-400-FIX-1 + WORKBENCH-1).
3. Austin (owner) uploads the recipe zip in /admin/workbench → Recipes. Tom uploads Charcuterie Engraved + Civane Norm with a licence note → Fonts.
4. Eval: Tom asks Bob on PP-2026-0924, "make the guest envelope fronts from Georgia's sheet using my Envelope Front.pdf". Compare with Cowork's v01 (target: same 152 pages, about $0.50, under 5 minutes).

## Why Bob couldn't do it
- Bob's tools run inside our Lovable server functions. They can call Claude, look at images and call fixed tools, but they can't run Python or font/PDF tooling the way Cowork's sandbox does.
- BOB-SEE-1 gives Bob the write-back half (`view_files`, `register_file`, `publish_print_package`, `draft_vendor_message`). WORKBENCH-1 adds the "do the work" half.

## The approach
1. **Workbench = Claude API code execution + Agent Skills + Files API.** `run_workbench_job` starts an Anthropic-hosted sandbox (no network, no pip) with the job's inputs. Claude runs the recipe and the outputs come back into the order's storage.
2. **Recipes = our custom Skills, uploaded once.** #1 `variable-data-envelopes`. Later: die lines, place/escort cards, table numbers, numbered tickets, multi-name card sets, plates from an approved proof.
3. **Font vault**: private bucket + table, licence note required, company-licensed fonts only.
4. **Write-back through BOB-SEE-1's tools**: Bob runs as the signed-in staff member, so production plan / assign / publish are normal staff actions.
5. **QC in every recipe**: overlay against the master, manifest flags, contact sheets on the canvas; a human looks before publishing.
6. **Promote what repeats** into plain server code ($0 tokens).

## Cost (estimate)
- Recipe job on Sonnet: about $0.30–1.00 in tokens. Container time is billed per hour with a monthly free allowance per org, so effectively cents. Open-ended jobs: $1–3. Inside the team's $300/month cap; per-user daily caps stay.
- Build: one Lovable job, est. 25–40 credits.
