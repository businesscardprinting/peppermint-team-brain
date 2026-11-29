# Override 2026-11-03 · Austin's live "send it" means now, and on the quote thread

Austin, 3 Nov (Cowork, Zoe Wolfe / Coastal Carolina Tempo covers, QR-2026-1773):
> "If I send a real-time request, you don't have to wait, only the agent team has those guardrails. If I say, 'Send an email,' I mean do it now."
> "Sometimes when I say 'send an email,' I mean send it as a message on her existing quote. Create the quote object in our database in the Lovable site, and then send any follow-up messages through that thread as well."

## Rule (extends `override-2026-11-02-live-directives-vs-agent-guardrails.md`)
1. **A live customer-send directive from Austin goes out immediately.**
   - The Ops Bus timing guards are for the agent teams only: 10-minute spacing, weekday 09:00–17:30 customer hours, and the 36 h cadence.
   - Never park Austin's message on a timer to wait out a guard.
2. **The channel is the quote thread.**
   - If the customer has no quote yet, create the quote object first, from the consultation or brief, and link the consultation.
   - Then send through the thread, so the message is on the quote page and the record stays in one place.
3. **If a guard blocks `thread.post` on a live directive:**
   - send the same text at once from info@ Gmail (Composio gmail_havel-katik);
   - mirror it onto the quote thread as a non-internal message with `automation='gmail_sync'` and the Gmail ids, so it isn't emailed twice;
   - add an internal audit note.
4. Content guards still apply. Firewall, the "guaranteed + date" block, no vendor names. Only timing guards are skipped.

Worked example, 3 Nov:
- Zoe's payment + vector PDF message was blocked twice, by spacing and then by the hours guard.
- It was sent from Gmail at about 14:12 UTC (msg 1a1a1c329ad32654).
- It was mirrored to QR-2026-1773 (quote_messages 514b1101).
