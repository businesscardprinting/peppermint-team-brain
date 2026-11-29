## 2026-10-12 ~17:05 UTC (Austin, Cowork, on Antwan @ Advon/Torch QR-2026-1336: "make sure that error doesn't happen again in the future with other projects"): **a merged quote never looks closed to the customer; replies follow the merge**

What happened: Antwan's two emails became QR-1335 and QR-1336; the merge closed 1336. His 1336 link showed "closed", he replied there (the live quote never saw it), and a staff question meant to be internal ("Why did this quote get closed?") went to him as a customer message. Austin apologised; 1336 was reopened and quoted, 1335 closed as superseded.

1. **Customer side:** a merged duplicate redirects to its live target quote (portal and link). It never shows "Closed".
2. **Replies follow the merge:** any customer message saved on a merged quote is moved to the live target (`resolve_live_quote_id`), which gets `last_customer_message_at`.
3. **Admin side:** merged quotes carry a "Merged into QR-…" banner; the composer defaults to Internal note; any customer-visible send on a closed, archived or merged quote needs a confirm.
4. **Every agent and human, now:** never post a customer-visible message on a closed, archived or merged quote unless you are deliberately reopening it. Team questions go in internal notes.
5. **Build:** MERGE-SAFE-1 (Lovable `umsg_01m4rgs0dter1rzk7cagg645aj`, sent 12 Oct ~17:03 UTC, BUILD only, needs Austin's publish).
6. **Until it is live:** Quote Autopilot runs the merged-duplicate sweep every run (SQL in `agent_inbox_notes` 8aaa8feb, to quote-autopilot): move the reply to the target, note `↪ … · reply=<msg_id>` on the duplicate, answer on the target. Orders Autopilot told the same send rule (7fdf2fec).
7. Backfill check 12 Oct: no other customer had written on a merged duplicate; Antwan was the only case.

Fold this block into the top of `standing-overrides.md` at the next board run.
