FILE-GUARD-SIG-1 · Email signature images must not block agent replies

BUILD only. Do not publish. New job, not a follow-up to anything in the queue.

## Problem
The Ops Bus blocks a customer-facing send (thread.post, order.post_message, quote.send) with the reason "Customer sent files the agent hasn't opened: …" while any file on the customer's latest message is unopened. Most of those "files" are email signature images: logos, social icons and banners inline in the email footer (`image001.png` … `image007.png`, `img-<uuid>.png` from a `cid:` reference). On 23 Oct this held three ready buyers for 5–13 hours (one had replied "Confirmed"). 8 Quote Closer sends were blocked this way in 9 days. Opening a real file is a good rule; tripping on signature logos is not.

## Do this
1. **Find the guard.** Search for the reason text "Customer sent files the agent hasn't opened" and the code that builds its file list (JOURNAL-1 `unopened_input` trace steps / the Ops Bus policy). Change nothing about how real files are handled.
2. **Classify inbound email attachments at ingest** (the inbound email router that writes `quote_messages` / `order_messages` `file_urls`). Mark an attachment `kind = 'signature'` when ANY of these is true:
   - it is an inline image referenced by `cid:` in the HTML part and sits inside the quoted signature/footer block, or after the last sign-off line;
   - its file name matches `^image0\d{2}\.(png|jpe?g|gif)$` or `^img-[0-9a-f-]{36}\.(png|jpe?g|gif)$` AND it is under 60 KB or both sides are under 400 px;
   - the same bytes (sha256) arrived from the same sender on an earlier message.
   Store the kind wherever attachment metadata lives today (add a small `attachment_kinds jsonb` or equivalent; no large-table rewrite). Backfill only messages from the last 14 days.
3. **The guard ignores `signature` attachments.** They still show in the admin thread (collapsed under "Signature images (n)"), and agents can still open them, but they never block a send.
4. **Opening a file clears it.** When an agent gets a file through `files.sign`, the context views' signed URLs or a ready preview, mark the matching `unopened_input` as opened for that agent (same columns the JOURNAL `saw` step sets). `agent_trace_resolve` currently refuses SQL callers; give agents a SECURITY DEFINER path that only flips `opened` for files on that entity.
5. **Blocked-by-files sends retry themselves.** When the only policy reason on a `blocked_by_policy` command was unopened files, and those files are now opened or reclassified as signature, re-queue it once with a fresh idempotency key (the old row `superseded`), so a ready reply goes out without waiting for the next agent run. Any other reason (money, banned word, firewall) still blocks.
6. Admin: on the Needs you card for a files block, show the thumbnails and which ones count as signature, so staff can see at a glance why it held.

## Don't touch
Pricing, Stripe, publish, customer portal, the send paths' message content, RLS on `agent_commands`.

## Tests + reply
- Unit tests for the classifier: signature cid logo → signature; a 2 MB PNG named image001.png → NOT signature; a PDF → never signature; repeated sender logo → signature by hash.
- Guard test: a message with only signature images doesn't block; one real file + signatures blocks until the real file is opened.
- Retry test: a files-only block re-queues once after the file is opened; a money block does not.
- Run the full `bun run build` until it exits 0.
- Reply with: files changed, migration name, how many of the last 14 days' blocked sends would have passed, and a one-line rollback.
