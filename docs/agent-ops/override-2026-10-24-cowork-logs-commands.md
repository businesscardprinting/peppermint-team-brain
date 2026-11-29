# Override 2026-10-24: Cowork logs Austin's orders in the Command Log

Source: Austin, 23 Oct 2026 voice note (Voice Command Desk chat): log "the voice-to-text instruction, command, or order… that initiated the agentic sequence" so every chain can be measured, debugged ("was Austin's idea wrong? was the information wrong? was the quote number wrong?") and improved, for him first and then the team.
Live since 24 Oct ~06:10 UTC: VOICE-LEDGER-1 migration `0594_voice_ledger_1` is applied (DB live). The `/admin/commands` page waits on Austin's publish; logging does not.

1. When a Cowork chat acts on a customer record (quote, order, ticket) because Austin told it to, its first write is:
   `select public.command_open(p_raw_text := $t$<Austin's message, verbatim>$t$, p_channel := 'cowork', p_input_mode := '<dictated|typed|unknown>', p_record_number := '<QR-/PP-/ST- number, or the bare number he said>', p_goal := '<close|reassure|requote|proof|vendor|fix|internal|other>', p_user_id := '1577f4c6-99f0-48e0-8e20-91d52406a2da');`
   - Verbatim = his words as sent, typos included. Never summarise. Use dollar quoting so apostrophes can't break the SQL.
   - Several customers in one message: one command per customer, each with the whole text.
   - `dictated` when it reads like Wispr dictation (long, spoken rhythm); else `unknown`.
   - A number that doesn't resolve stays as text with no record: that's evidence, don't "fix" it in the log.
2. Put `"command_id": "<id>"` in the payload of every Ops Bus command that serves that order (a trigger links it). Don't put the id in a CTE alongside `command_open` in the same statement: rows inserted in one CTE are invisible to updates in another. Open first, then use the id.
3. At the end: `select public.command_close('<id>', 'done')` (or `'failed'`, with the reason in an internal note on the record).
4. Not logged: scheduled autopilots acting on their own (they aren't a person's order). A chat woken by Austin's own timer logs the text he gave when he set it.
5. Bob logs itself (every top-level Bob request becomes a row automatically; 144 backfilled).
6. Cost: two SQL calls per chat. No AI.
