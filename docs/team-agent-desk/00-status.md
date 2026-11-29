# Team Agent Desk · 00-status

Owner: Cowork "Team Agent Desk" chat. Origin: "EMPOWER TEAM WITH AI?" chat (QR-2026-1272 worked example). Goal: Bailey, Francis, Tom and Aurora get Austin-level multi-step AI help inside the admin, at a predictable cost, without Austin in the loop.

## Austin's vision (restated 20 Oct)
One floating assistant for every internal role, reaching the engines we pay for plus our knowledge and Cowork-style workflows. Page-aware: on a quote, order, live chat etc. it suggests what to do next. A light Claude Design-style canvas shows visual results (renders, vector/creative layouts, proofs, print-ready files). Austin worries page-awareness could get "too much and confusing": keep it to a few chips.
**Priorities (Austin, 20 Oct evening):** 1) Recraft, 2) our prepress engine, 3) proofing + print-ready creative design on Claude Opus 5.5, 4) a canvas where the team sees what they're doing. **ElevenLabs is not needed for the team.** Higgsfield later. "It'll be a work in progress; do what you can, send what you can when you can."
**21 Oct (Austin):** likes the floating bubble and chat. Asked what interface is best for the team to examine proofs and print-ready files and give feedback to refine them (in chat? expand/zoom/full screen? the canvas?). Answer and build: the chat holds thumbnail cards; the canvas is the workspace; a full-screen Inspect view handles close checks; pins on the artwork become the revise prompt (STAFF-ASSIST-7).
**21 Oct ~06:55 (Austin):** "the robot assistant is working now". He downloaded the PRFs for 7 sets, but one by one. Francis (testing it) asked for print-ready files as one zip → STAFF-ASSIST-8. Austin restated the lens: UI/UX should make every daily task, for every role, as quick as possible and as error-proof as possible.

## Decisions (Austin)
- 15 Oct: chat on top, recipes underneath.
- 16 Oct: active for Austin, Bailey, Francis, Tom, Aurora (not Michael). Customer/vendor output = drafts only. Engine server-side on our keys.
- 16 Oct: STAFF-ASSIST-2 cost OK (≈30 cr build, est. $50–70/mo): $300/mo team cap (80% alert), Bailey $10/day, Francis/Tom/Aurora $5/day, Austin unlimited.
- 16 Oct: Saturday mornings from 06:00 UTC count as a quiet window for DB builds (agent_inbox_notes 65385ef0).
- 20 Oct: plan approved ("all fine"); send whenever, even before 06:00 UTC. Paid tools under 25¢ run without Go.
- 21 Oct 05:12 UTC: STAFF-ASSIST-4b window exception granted (Austin asked to send instructions). Host `image-provider-status` approved.
- 21 Oct ~06:50 UTC: "start rolling that stuff out now" → STAFF-ASSIST-7 sent.
- 21 Oct ~06:55 UTC: zip download for Francis → STAFF-ASSIST-8 sent ($0 run cost).

## Built (not yet published unless noted)
- STAFF-ASSIST-1 `05c1aa4c`, 1b `8de14235`, 2 `910e7537`, HOTFIX-1 (live since the 17 Oct publishes).
- **STAFF-ASSIST-4** `1b445200` (20 Oct, 32.4 cr): Go resumes the model loop (no raw JSON), 25¢ Go threshold, batched Go, `edge_colo` logging, bleed-aware passport ppi + visual preflight card, `request_files` (File Clinic/Plate Room or named designer), `edit_image` (NBP, internal previews, 100¢/run, 20/day), rasters-only Recraft tools with browser PDF rasterise, `staff_ai_messages` transcripts (panel restores last 30) + reply review on /admin/ai-usage. 108 tests. Smoke: PP-0862 "Ready to print" + bleed note, 294–300 ppi (one 31×28 px icon 269 ppi, real); `request_files` needs Go on customer-tainted records.
- **STAFF-ASSIST-6** `efaa07f5` (20 Oct, 22.9 cr): canvas (pan/zoom, real-size artboards with trim/bleed/safe, compare + slider, preflight overlay, tile actions), `staff_canvas_items` per record + backfill, Opus 5.5 `revise_layout` and `proof_draft` (internal; Review Desk, never `proof.upload`). Canvas opens automatically on a visual result with the chat docked right (phones: Chat button); grid button in the assistant header. Smoke on QR-1477: layout front/back + a revision tile, board persists, 15.5¢.
- **STAFF-ASSIST-4b** `80a4807df` (21 Oct 05:17): Anthropic relay hosted in `image-provider-status` (signature branch first, normal path unchanged, `verify_jwt` unchanged). 20 tests, build green. Smoke: signed Haiku 200 from eu-west-1, bad signature 401, normal call 200. <$0.01. **Relay backend is live now**; the `relayAnthropic()` caller in `src/lib/ai/ai-call.server.ts` goes live with the publish.
- Verified by SQL 21:10 UTC on 20 Oct: `staff_ai_messages` (18 rows), `staff_canvas_items` (7), `staff_ai_runs.pending_state/parent_run_id/edge_colo`.

## Secrets (Lovable, names only)
- Present: `ANTHROPIC_API_KEY`, `Gemini_API_Key`, `ANTHROPIC_RELAY_SECRET` (confirmed again 21 Oct by 4b).
- Missing: **`RECRAFT_API_KEY`** (blocks vectorize / background removal / upscale), `HIGGSFIELD_API_KEY`, `HIGGSFIELD_SECRET`, `ELEVENLABS_API_KEY` (not needed), `OPENAI_API_KEY`, `VECTORIZER_*`.

## In Lovable
- **STAFF-ASSIST-7 · Inspect + pin mark-up** (sent 21 Oct 06:52 UTC, `umsg_01m5ekpxshfbt89safbcdxf48d`, build only; running at 06:57). Chat shows thumbnail cards only (Open on canvas / Inspect). Full-screen Inspect: Fit / Real size / 100–400%, `L` loupe, front/back, overlays, and a PDF Plates list (foil / UV / white / emboss / die, solo or tinted; "none detected" if absent). `P` pins (normalised to the trim box) → "Revise with N notes" → next version of the same tile (V1/V2/V3), "Addressed?" checklist, compare with previous. 👍/👎 + reason chips per version (`feedback_events` source `staff_canvas`). Mobile pinch/tap. Additive: `staff_canvas_pins`, `parent_item_id`/`version`. Prompt: `lovable-prompt-STAFF-ASSIST-7.md`.
- **STAFF-ASSIST-8 · Download all as .zip** (sent 21 Oct ~06:58 UTC, `umsg_01m5em257kf1vtzp15kycz31pv`, build only, queued behind 7). Chat bundle card for ≥2 files with **Download all (.zip)**; "zip them" → $0 `bundle_files` tool; board header **Download print-ready (.zip)** + multi-select bar; Inspect version downloads if 7 landed. Reuses the PRFILES `downloadZip.ts` helper (3 parallel, retries, progress). Zip `PP-…_print-ready_DRAFT_<date>.zip`, a folder per set, latest version only, README.txt manifest (no prices), warning confirm on amber/red files, `MISSING` lines, 500 MB cap, iOS share sheet. Orders: **Add all to Print files (draft)** via `file_clinic_register_version` (never current, never publishes; skipped if the RPC can't do that). No migration, no AI. Prompt: `lovable-prompt-STAFF-ASSIST-8.md`.

## Known gaps
- Layouts use labelled logo placeholders; customer vector marks are not placed yet.
- `proof_draft`, Send to Review Desk and real-admin canvas actions untested (Lovable can't log in as staff).
- Smoke-test rows appear in `staff_ai_runs` / AI Usage from 20 Oct 18:45–19:15 UTC.

## Held
- **STAFF-ASSIST-5 · page-aware** (3 rule-based chips per page, one "next step" line, $0 run cost): waiting for Austin's feedback.
- Engines: Higgsfield (later, needs keys), Drive search for old proofs, Vectorizer.AI (new vendor = Austin). ElevenLabs dropped.

## Pending
- Read the STAFF-ASSIST-7 reply (commit, migration, smoke on QR-1477 + PP-0862 plates, cost), then the STAFF-ASSIST-8 reply (zip name, folders, README, whether §3/§5 built).
- **Austin: one publish of Main** puts 4, 6, 4b's front end, and 7 + 8 if they're done by then, live. Also add `RECRAFT_API_KEY` in Lovable → Secrets.
- After publish, tell Francis: "Several files? Press Download all (.zip). On an order, Add all to Print files puts them straight on the order, then Publish to vendor."
- Francis/Tom retest after publish: PP-0862-style low-DPI ask, "plates from proof N", vectorize a PNG logo, one layout + pins + revision on the canvas, a Chinese→English `edit_image` preview, a 7-set zip download.
- Orders Autopilot lane: rebuild `pp_edge_bleed.py` bleed from a 300+ ppi raster.
- Staff training live artifact after publish; Bailey pilot week.

## Lessons
- Lovable runs one job per message, strictly FIFO; send the urgent job first.
- Tool-schema lint before publish; "tests pass" ≠ "API accepts it"; one live smoke call per path.
- Save the assistant's replies: without them nobody can judge answer quality.
- Our own prepress tricks can trip printers' preflight; check what printers see.
- `proof.upload` notifies the customer: assistant proof drafts must go to the Review Desk, never through it.
- This project can't add new edge functions; plan server pieces inside existing functions.
- Lovable enforces the 06–12 UTC window itself: put the exception line ("exception granted by Austin, scope X") in the prompt for any DB or edge job sent outside it.
- Built-but-unpublished work is invisible to Austin: when he asks "did we start?", lead with what needs his publish.
- Reuse what's already built (PRFILES zip helper, File Clinic register RPC) before adding new libraries; one zip behaviour across the admin.

## 21 Oct ~15:35 UTC · STAFF-ASSIST-9 (Cowork, Austin: "guide Bailey")
- Bailey asked "should it be able to requote for me?" after the assistant refused to add Axel's agreed 70lb/$195 option on QR-1501. Verdict: yes. Two speeds on a quote page: **Change the quote** (before/after card → Apply = Go → reply put in composer, staff sends) and **Requote this quote** (Quote Autopilot on the same QR, staff review). Customer messages stay drafts-only.
- Bug: "Requote from notes" on QR-1520 ran `create_staff_ai_quote` → QR-1525 → closed "Duplicate request" and merged into 1520 at 15:12:36 UTC (78 s); nothing ran. Re-routed by hand (quote-autopilot note `288b1faa`); QR-1501 fallback note `c31a988c` (after 17:00 UTC); Closer told to stop follow-ups on 1501.
- **Sent STAFF-ASSIST-9** `umsg_01m5fhj625f31v1jmsk8qggyjt` (build only, code only, no migration). Prompt: brain repo `docs/team-agent-desk/lovable-prompt-STAFF-ASSIST-9.md`. **Needs Austin's publish.**
- Bailey emailed (Gmail `1a15f198ca456bb2`, cc Austin): answer, steps for both threads, how to use the assistant until 9 is live.
- Next: read the 9 reply (incl. what closed QR-1525) → publish → Bailey retests "Change the quote" on a live thread.

## Next step
Read the STAFF-ASSIST-7 and 8 replies → Austin publishes Main → Francis and Bailey test Inspect + pins + zip on a real order → feedback → STAFF-ASSIST-5 brief.
