# Override · 17 Nov 2026 · Client replies always go through the quote or order thread

Source: Austin, Cowork chat, 17 Nov 2026, after Lauren @ GP Fund Solutions' 16 Nov email (delivery date + white pens) sat unread for about 26 hours. It had been split into 10 loose tickets.

## Rule
1. **When Austin asks an agent to reply to a client, the reply goes out from the client's open quote or order thread** in the Peppermint admin (`agent_commands` `order.post_message` / the quote message equivalent). The platform email carries the per-thread reply address (`order-<uuid>@inbound…` / `quote-<uuid>@inbound…`), so the client's answer lands back on the same thread, in front of the Reply Responder and the Today board.
2. **Gmail directly is the fallback only**, used when the thread post is blocked (vendor read-back gate, one-voice hold), when there's no quote or order yet, or when an attachment can't go through the thread. When Gmail is used:
   - Reply inside the client's existing Gmail thread.
   - **CC the thread's inbound address** (`order-<order uuid>@inbound.mail.printpeppermint.com`, or `quote-<quote uuid>@…`), so the outgoing copy is logged on the thread and a reply-all comes back to it.
   - Add a one-line internal note on the order or quote with the Gmail message id.
3. **CC everyone the client copied.** Before sending, read the latest inbound message's To/CC and copy every client-side person on it. Check names against addresses; don't trust a name you saw elsewhere. (On 1057, augay@ was Alyona Ugay, not Anastasia; Anastasia is awilliams@.)
4. **Before closing out a client task, sweep for loose tickets**: support_tickets from the client's email or domain with `linked_order_id` null and status `new`. Link them to the order, answer them, then solve them as `answered_elsewhere` with the thread as the ref.

## Why
- Lauren's account email is `lnelson@gpfundsolutions.com`; she writes from `lnelson@gpfs.com`.
- Every email we sent her went straight from Gmail, so her replies had no thread address. The router sent all of them to `ticket-new`: 10 tickets, none linked, none assigned, none answered.
- The 7 Nov to 16 Nov conversation never showed on PP-2026-1057.

## System fix
Lovable prompt INBOX-THREAD-MATCH-1 (`claude/agent-ops/lovable-prompt-INBOX-THREAD-MATCH-1.md`). It teaches the inbound router to attach `ticket-new` mail to the right quote or order by In-Reply-To/References, sender domain and subject, and to flag customer tickets left unanswered.
