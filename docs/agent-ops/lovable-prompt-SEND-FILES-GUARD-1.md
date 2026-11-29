# SEND-FILES-GUARD-1 · Lovable prompt (BUILD only, no publish)

Status: written 26 Oct 2026 ~18:20 UTC, **held for the 06:00–12:00 UTC window** (touches the Ops Bus worker = live edge function).

---

Fix one Ops Bus problem: a staged customer send that points at files in another quote's folder fails only when a human approves it, hours later, with a raw path in the toast.

**What happened (QR-2026-1618, 26 Oct).** The quote autopilot staged `quote.send` 2754a473 at 14:59 UTC as `pending_approval` (staff-review window). Its `file_paths` were two renders in the customer's older quote folder (`messages/706e3e65…/` = QR-2026-1550, same customer, same email). Nothing checked the paths at staging. At 18:10 Austin pressed approve and the worker failed with `file_path not in this quote's folder: messages/706e3e65…/agent-…_hero.jpg`. The customer got nothing until a human copied the files by hand.

**Please change:**

1. **Check file paths when the command is inserted, not only when it runs.** For `quote.send`, `quote.resend`, `thread.post` and any other action that takes `file_paths`, run the same folder check in the insert/policy step. If it fails, set the command to `failed` right away with a plain error, so the agent sees it in the same run and a human never approves a send that can't go.
2. **Same-customer files: copy, don't fail.** If a path is in another quote's (or order's) folder and that record belongs to the same customer (same normalised email, or linked as duplicate/merge/requote, or same order lineage), copy the object server-side into `messages/<this quote id>/` (keep the `agent-<ts>-<name>` naming), swap the path in the payload, record the swap in `result.copied_files`, and continue. Different customer → fail as today (firewall: never send one customer's files to another).
3. **Human-readable failure.** When a send fails after a human approval, the toast and the Needs-you card say it in words, e.g. "Couldn't send: 2 attachments belong to QR-2026-1550, not this quote. Copy them here or remove them." Keep the raw path in the command's `error` for agents.
4. **Tests:** same-folder path passes; same-customer other-quote path is copied and the send goes; other-customer path fails at insert; pending_approval with a bad path never reaches approval; existing quote.send tests still pass.

No migration unless needed for the check; no AI; no cron; no price changes. Run the full build and fix until it passes. BUILD only, do not publish.
