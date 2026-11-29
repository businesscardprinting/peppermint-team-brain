# DRAFT override (activate when `command_ledger` is live): Cowork logs Austin's orders

Status: DRAFT. Becomes `claude/agent-ops/override-2026-10-2X-cowork-logs-commands.md` once VOICE-LEDGER-1 is built and published (the table and `command_open` exist). Until then, do nothing.

Source: Austin, 23 Oct 2026 voice note: log "the voice-to-text instruction, command, or order… that initiated the agentic sequence" so the team and the agents can be measured and improved.

1. When a Cowork chat acts on a customer record (quote, order, ticket) because Austin told it to, its first write is:
   `select public.command_open(p_raw_text := '<Austin''s message, verbatim>', p_channel := 'cowork', p_input_mode := '<dictated|typed|unknown>', p_record_number := '<QR-/PP-/ST- number or the number he said>', p_goal := '<close|reassure|requote|proof|vendor|fix|internal|other>', p_user_id := '1577f4c6-99f0-48e0-8e20-91d52406a2da');`
   - Verbatim means his words as sent, typos included. Don't summarise. If it's very long and covers several customers, open one command per customer with the whole text.
   - `dictated` when the message reads like Wispr dictation (long, spoken rhythm); otherwise `unknown`.
2. Put `"command_id": "<id>"` in the payload of every Ops Bus command that serves that order. The trigger links it.
3. At the end: `select public.command_close('<id>', 'done')` (or `failed` with the reason in an internal note).
4. Scheduled autopilots don't open commands (they aren't a person's order); a chat woken by Austin's own timer does, using the text he gave when he set it.
5. Cost: two SQL calls per chat. No AI.
