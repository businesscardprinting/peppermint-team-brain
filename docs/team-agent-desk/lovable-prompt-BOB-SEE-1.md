# BOB-SEE-1 · Bob sees every file on the record, makes die lines, stores and publishes plates

BUILD only, do NOT publish (Austin publishes). One job. Code + at most one small migration (window open until 12:00 UTC). New Claude tool names in snake_case only (dots break the API; Ops Bus action names keep their dots).

## Why
Austin's goal: Bob (the staff assistant, bottom-right of every admin page; engine in the staff AI assistant code, runs logged in `staff_ai_runs`) should have as much power as Austin's own Cowork agent, so any team member can get the job done when Austin isn't around, with token guardrails.
Worked example, 5 Nov, PP-2026-1002 (La Gravinese document wallet): the vendor asked for a die line. Cowork opened the customer's 6 wallet photos on the order, measured the wallet, built CUT + CREASE plates and a dimensioned drawing, registered them, published print package version 3 and emailed the vendor. Bob could do none of it: he only sees images pasted into his chat, has no die-line tool, and cannot register or publish plates. A human looking at the order page sees every upload; Bob must too.

## Part 0 · Audit first (report in docs/bob-see-1-report.md)
List every tool Bob has today (name, what it reads/writes, model, Go card or not). Confirm what `get_record` returns for files today. Note anything below that already exists so you reuse it rather than duplicating.

## Part 1 · Bob sees every file (the core of this job)
1. `get_record` adds a `files` section for the record (quote or order, plus the linked quote's files on an order): every row in `files` for that context, grouped as customer uploads / our renders and proofs / print plates / packages. Per file: id, name, category, who uploaded it (customer/staff/agent/vendor), when, which message it came with, size, version and current flag. Text only, cheap.
2. New tool `view_files(file_ids[], detail: "thumb"|"full")`: returns the actual images to the model as image content blocks.
   - Images (jpg/png/webp/heic): downscale server-side, thumb ≈ 512 px long edge, full ≈ 1568 px.
   - PDF: rasterize page by page (cap 6 pages per call, say which pages were skipped). SVG: render to PNG.
   - Any bucket the record uses (quote-attachments, production-files, proofs); staff-only, signed server-side, nothing exposed to the browser.
   - Cap: max 12 images per call, max 30 per run; over the cap Bob asks which ones.
3. Customer files are opened by default: when a run starts on a record, Bob calls `view_files` on the customer's own uploads at thumb size (newest 8) before answering a production, proof, spec or pricing question. Our house rule: look at everything the customer sent, the way a human would.
4. Images pasted into Bob's chat keep working as today.

## Part 2 · `make_dieline` (server code, no AI)
Parametric generator, first template `folder_tuck_wallet` (tri-fold wallet with glued pocket and curved tuck slit, like PP-2026-1002). Inputs (inches): closed_w, closed_h, pocket_h, cover_h, tab_w (default 0.5), pocket_inset (default 1/16), slit_span, slit_wing_d, slit_arc_d (distances from the bottom fold), board_mm. Reference geometry for PP-2026-1002: 9 × 4.5 closed, pocket 2.75, back 4.5, cover 3.6, tabs 0.5 with 0.125 end + 0.375 chamfer, slit 1.75 wide, wings 0.75 and arc top 1.20 from the bottom fold.
Outputs, stored on the order through Part 3:
- `<ORDER>_<PIECE>-DIE_1-CUT_vNN.pdf`: 1:1, stroked lines only, ONE spot colour named CUT, no text (the publish preflight rejects text and two spots in one die file: DIE_HAS_ART).
- `<ORDER>_<PIECE>-DIE_2-CREASE_vNN.pdf`: same origin, spot CREASE only.
- SVG twins of both.
- `<ORDER>_<PIECE>-DIE_drawing_vNN.jpg`: dimensioned drawing (inches + mm), panel labels, foil/print plate position if a plate is given, assembly steps in English and Simplified Chinese (CJK as outlined paths or an embedded font, never a missing font).
Structure the code so more templates can be added later (pocket folder 9×12, sleeve, belly band, tuck box).

## Part 3 · Store and publish like a human prepress person
- `register_file(path, lineage_key, filename, category, build_notes)`: wraps `file_clinic_register_version` so Bob's output lands on the order's Print files card as a versioned plate. No Go card.
- `publish_print_package(order, files[], label, note, warning_ack_note, notify_vendor)`: same server path as the Ops Bus `order.publish_print_package` (same preflight, same package versioning). Default = all current plates + the new files. **Go card required** (it releases files to the vendor).

## Part 4 · Vendor email draft
`draft_vendor_message(order, vendor, files[], body)`: a DRAFT for staff to send, never auto-sent. Subject starts with the order number and says what it is ("PP-2026-1002 FOLDER DIE LINE"), one job per email. Body in English plus the vendor's language (Hank: Simplified Chinese). Attach the chosen package files. Firewall lint as on customer drafts, in reverse: no customer contact details go to vendors.

## Guardrails (token cost)
- Default model stays as today; vision calls use the same model. Escalate to Opus only for die/spec judgment steps, max 1 Opus step per run.
- Images count against the existing daily budget in Bob's header; log images viewed per run in `staff_ai_runs` (new field or in the existing tool-call log).
- Expected extra cost: ~3–6¢ per run that views 6–10 images. Show it in the run cost as today.

## Training
Add a short "Bob can see the files" + "Make a die line" section to the AI Assistant tab on /admin/training (what to ask, e.g. "On PP-2026-1002 the vendor needs the wallet die line; build it from her photos, add it to the package and draft the email to Hank").

## Tests and finish
- Unit: tool names match ^[a-zA-Z0-9_-]{1,64}$; `make_dieline` with the PP-2026-1002 inputs produces CUT and CREASE PDFs that pass the package preflight (no DIE_HAS_ART) and match the reference dimensions within 0.01 in.
- `view_files` caps and page limits.
- Report: files changed, migration (if any) + rollback, commit, credits, what you could not smoke-test live (staff sign-in).
- Run the full build and fix until it passes.
