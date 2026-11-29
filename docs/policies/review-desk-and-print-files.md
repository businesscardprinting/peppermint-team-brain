# Review Desk + print files from proof v1 (canonical policy)

Owner: Austin. Written 2026-10-05 (Cowork, after Tom's PP-2026-0740 escalation went nowhere). This beats older prepress docs where they disagree, but sits under `claude/agent-ops/standing-overrides.md`.

Austin's words: "Go forward with the intention that the first version proof is going to be accepted. Proactively make the vector press-ready files so that when the client gives his approval, we can ship the package over to the vendor and not have any delay in order submission." And: "We need to make it super quick, super efficient and super intuitive for the humans to grade all the work… If we don't make that convenient… they will start to skip things."

## 1. Print files are built with proof v1, not after approval
- Every proof the Orders Autopilot / Prepress Desk / a Cowork prepress session sends comes with its **press-ready plates** (PREPRESS-LAW v1: SVG master, PDF for the vendor, K100 masks, one file per ink and per finish). Build them in the same pass as the proof, assuming v1 gets approved.
- The proof and the plates come from **one source of truth**. When the proof changes, the plates are rebuilt in the same run. A proof version and its plates always share a version number (proof v3 ↔ plates v03).
- After approval the vendor packet goes straight out. A designer has already graded the plates on the Review Desk, so there is no second build or wait. The "designer checks the print-ready plates before the vendor" step is satisfied by that grade. If the latest plates have no Pass, the vendor packet waits for it, and the Taskmaster chases the designer.

## 2. Nothing raster in a plate
- No raster images in press plates. That includes logos, headlines and QR codes that arrived as pixels in the customer's file. Rebuild them as vector:
  - type is set in the identified font and outlined;
  - marks are redrawn as geometry, or traced and then trued up;
  - QR codes are rebuilt module by module from the decoded code or matrix, with square modules and the same destination.
- If the customer's rasters can't be rebuilt faithfully, say so on the proof and ask. Never pass them silently. PP-2026-0740 v02 preflight I3 passed them "unchanged"; that check is now a **fail**.
- **Micro-detail inside QR codes or seals** (anything under about 4 pt type, or hairlines under 0.1 mm in 4-colour): simplify it and tell the customer in one line. Keep the brand mark; drop unreadable lettering.

## 3. Every `proof.upload` hands the desk a complete package
Call `proof.upload` with `review` on and include all of the following, so the three panes and the text check fill:
- `original_file`: the customer's source (her PDF/AI/EPS on the quote or order thread; cross-check `order_source_files`, which can hold an unrelated old file).
- `file_paths`: the proof JPG first, then the proof PDF, then the **master SVG** (the first `.svg` becomes `master_svg`).
- `review.files`: the other plates (`layer_svg` for the other SVGs, `package_file` for the vendor PDFs).
- `review.text_check`: `[{field, source, proof}]` for every line of copy (name, title, phone, email, web, address, QR destination).
- `review.pressman_report`: verdict, summary, a `changes` list (what we changed and why), and machine `checks` (images in plates = 0, live fonts = 0, colour space, QR decode).
- The message carries the fine print `<small>Assisted by AI</small>`, or the policy blocks it.

Worked example: PP-2026-0740 proof v3 (agent_commands `22729af4`, review `7f05fa3c`), all seven roles present.

## 4. Designers grade; escalations get answered
- Tom (Aurora as backup) grades every proof **and its plates** on `/admin/prepress-review` within 24 h of the send. Pass / Fix & pass / Send back / Escalate.
- **Escalations:** until PRR-2 ships, the Escalate button notifies nobody. Every agent run (Orders Autopilot, Taskmaster) checks:
  ```sql
  select id, order_id, version, escalated_at, escalated_note from prepress_reviews where escalated_at is not null and decided_at is null;
  ```
  Answer from precedent where possible: fix it, post a new version, close the old review with the answer in `verdict_note`, and email the designer. Only what needs Austin goes to Needs you, in the one-ask format.
- Designers' questions in email replies are answered by the Taskmaster. Austin and Francis are often asleep while Tom (Brazil) works.
- A designer's catch is credited to them: close the old review as `sent_back` with their reason chips, so their grader record shows it.

## 5. Build history
- PRR-1 / PRR-1b (4 Oct): desk, send-now, 24 h grading, reminders.
- **PRR-2** (sent 5 Oct 17:4x UTC, `umsg_01m46j9mwmee89pc5w3p91ndj9`): escalations route to agent + Needs you + designer; superseded status; source/master fallbacks; PDFs rendered as images; raster-in-plate auto check; pinch zoom, linked panes, loupe, 1:1; keyboard verdicts and auto-advance; mobile one-pane layout; a "Print files" strip and an order badge. Prompt: `claude/user-feedback/lovable-prompt-PRR-2-review-desk-fixes.md`.
