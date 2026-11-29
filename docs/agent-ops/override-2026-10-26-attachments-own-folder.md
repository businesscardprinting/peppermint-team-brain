# Override 2026-10-26 ~18:20 UTC: attachments must live in the quote's own folder

Source: Austin's QR-2026-1618 send failed on approval ("file_path not in this quote's folder"), Cowork chat 26 Oct.

**Rule (all agents, effective now):** every path in `file_paths` for `quote.send`, `quote.resend`, `thread.post` (and order equivalents) must start with `messages/<this quote or order id>/`. When reusing a render from another quote (requotes, duplicates, Francis-opened copies of an older quote), first download it (`files.sign`) and re-upload it with `agent_upload_ticket('quote', <this quote id>, …)`, then pass the new `storage_path`. Never reference another record's folder, even for the same customer.

Why: the worker only checks the folder when the command runs, so a staged send with borrowed paths sits in Needs you looking fine and fails when a human approves it. SEND-FILES-GUARD-1 (`claude/agent-ops/lovable-prompt-SEND-FILES-GUARD-1.md`) moves the check to staging and auto-copies same-customer files; until it is built and published, this rule carries it.

## Applied 26 Oct
- QR-2026-1618 (Bridget @ Bridget Catherine Fine Jewelry): copied the two NB Pro renders from QR-1550's folder into QR-1618's, re-ran the approved send as cmd `9fe9f575` → msg `cf480c9d`, emailed `01a1796a…`, status quoted. Old ask `3b530c7a` dismissed. Follow-up ladder lives on 1618; 1550 stays on hold.
