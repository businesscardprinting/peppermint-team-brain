# Standing override, 7 Oct 2026: guests must give an email to start a live chat

**Austin (Cowork, 7 Oct ~01:00 Berlin):** "I think we really need to force an email address in order to initiate a conversation. That way, I can reach out, send quotes, follow-ups."

- Overrides LC-8's "no pre-chat gate, message first" decision (6 Oct). Guests now enter an email (required) and optionally a first name before their first message or upload. Signed-in customers and devices with a remembered email skip it.
- Staff always see the full customer email in the desk (never masked). Agents and cover drafts never ask a visitor for an email the conversation already has.
- Build: LC-9 (`claude/livechat/lovable-prompt-LC-9-email-gate-desk-fix.md`). Watch `prechat_abandoned` after publish; if the gate visibly costs conversations, bring the numbers to Austin rather than removing it.
