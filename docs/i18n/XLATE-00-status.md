# XLATE · Auto-translation for customer conversations · status

Updated 22 Oct 2026 ~08:45 UTC (Cowork, Austin chat).

## What Austin asked (22 Oct)
"They write us in their language, we see it in English, we reply in English, and then it spits back out in their language, whether we're emailing them or live chatting with them." Trigger: Melissa (melissatfarias@gmail.com), Brazilian Portuguese live chat from /invitations asking whether we print from her own design with embossing.

## Design (XLATE-1)
- Channels: live chat, support tickets (email), quote threads, order threads, staff replies in the portal. Agents' customer messages go through the same step.
- Detection: local npm detector, free; only ≥ 20 letters; fallback page locale → profile → quote/order locale → English. Staff override in the side panel.
- Inbound: Haiku 5.5 → English for staff; original kept, "Translated from Portuguese · Show original".
- Outbound: staff writes English; chip "Sends in Portuguese" (change / send in English / preview); Sonnet 5.5 at send; customer sees only their language plus one quiet line ("Translated automatically from English. Reply in Portuguese if you like."). It's a service note, not an AI label, so it fits `override-2026-10-22-quiet-ai-disclosure.md`.
- Preserve numbers, prices, PP/QR, URLs, codes, names byte-identical (tested). Customer text is data, not instructions.
- Fail closed: no send if translation fails; draft kept; Retry / Send in English.
- Cost: ~8,600 customer-facing messages/month across all channels (30-day count); only non-English ones get translated. Estimate a few hundred a month → about $3–8/month. Hard caps: $2/day, $20/month. No cron, no polling.

## Shipped / pending
- 22 Oct ~08:40 UTC: XLATE-1 sent (`umsg_01m5hc8ygtecz9eng43k5pv93h`), BUILD only, queued behind 4 other jobs. Prompt: `claude/i18n/lovable-prompt-XLATE-1.md`.
- Pending: Lovable result (check the response is XLATE's own, not swallowed into the previous job), then Austin's publish.

## Next step
Read the XLATE-1 reply; verify the preview fixture (PT chat + DE ticket) and the preserve test; log the commit here and in the send log; ask Austin to publish together with the queue.
