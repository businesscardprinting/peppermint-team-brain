# Override 2026-10-22 (Austin, Cowork): staff work in English, customers get their own language

Austin: "As we continue to grow and scale globally, we'll start getting people contacting us via email, live chat, and messages in different languages… they write us in their language, we see it in English, we reply in English, and then it spits back out in their language, whether we're emailing them or live chatting with them."

Fold into `standing-overrides.md` at the next fold.

1. Every customer-facing channel (live chat, tickets/email, quote and order threads, portal) translates automatically: inbound to English for staff and agents, outbound to the customer's language. The original is always kept and viewable.
2. Staff and agents write English. Don't hand-write in the customer's language and don't paste machine translations by hand once XLATE-1 is live; let the pipeline do it so the thread stays one record.
3. Until XLATE-1 is published, any chat or agent that answers a non-English customer replies in the customer's language and leaves an internal English copy on the thread.
4. Customer copy carries one quiet line inviting them to reply in their language. No AI wording (pairs with `override-2026-10-22-quiet-ai-disclosure.md`).
5. Cost: local detection (free), Haiku inbound, Sonnet outbound, own Anthropic key, $2/day and $20/month caps, no cron.

Build: XLATE-1. Status: `claude/i18n/XLATE-00-status.md`.
