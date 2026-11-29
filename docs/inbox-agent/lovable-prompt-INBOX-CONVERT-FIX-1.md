# INBOX-CONVERT-FIX-1 · paste-ready Lovable prompt

Written 3 Nov 2026 ~07:35 UTC (Cowork, Austin chat about Binyamin Korn's rigid-box email). The send from Cowork was refused by the session safety check. **Austin pastes it in the Lovable editor** (window 06:00–12:00 UTC). Lovable was busy on CALL-ROUTE-1 at 07:30, so wait for that job to finish. Log the send in `claude/command-center/lovable-send-log-2026-11-03.md` as "sent by Austin (editor)".

## Prompt (send as is)

# INBOX-CONVERT-FIX-1 (BUILD only, no publish, no customer emails)

## Problem
Since 23 Oct 2026 23:23 UTC no support ticket has been auto-converted to a quote and none has received a `quote_suggestion`. Before that: 209 conversions and 76 suggestions. The detector still runs (`support_tickets.quote_detect_at` is stamped on ~555 tickets in the last 7 days), but every result is empty, and nothing raises an error.

Clear example: ST-261102-128 (id d3fe337c-8736-4ffe-a5bd-a018fc373615), subject "Quote request: 100 custom rigid gift boxes with insert + logo (need by ~Nov 20)". It was triaged customer 0.98 at 21:32 UTC on 2 Nov with quote_detect_at set, but quote_suggestion is null, converted_to_quote_id is null and there's no reply. About 10 real customer quote requests since 27 Oct are in the same state (ST-261103-014, ST-261102-117, ST-261102-074, ST-261031-028, ST-261031-005, ST-261030-073, ST-261029-029, ST-261029-002, ST-261027-052).

## Do
1. **Root cause.** Find why quote detection and auto-convert stopped producing output around 23 Oct 23:00 UTC. Check commits from that window, the model call (on 28 Oct Claude rejected tool names containing dots; see BOB-400-FIX-1), API key or model id, the confidence threshold, and any try/catch that swallows errors. Report the cause in plain words.
2. **Fix.** Make it convert again exactly as it did before 23 Oct: same thresholds, same quote fields, files carried over, ticket linked via `source_ticket_id` / `converted_to_quote_id`.
3. **No more silent failure.**
   - Store the detector's error on the ticket (new nullable column is fine).
   - Raise one Needs-you card (owner Austin, lane inbox) when either of these happens: detection errors on 3 tickets in a row, or a UTC day has ≥5 customer-class tickets and 0 suggestions.
4. **Backfill, DRY RUN only.** Re-run detection on customer-class tickets created since 23 Oct 23:00 UTC that have no converted_to_quote_id and no staff reply. Do NOT convert them and do NOT email anyone; some may have been answered from Gmail. Write the list (ticket, email, subject, would-convert yes/no, confidence) to `docs/inbox-convert-fix-1-report.md`.
5. **Tests.** Add tests for the detector on 3 sample texts: the ST-261102-128 body = convert; a vendor RFQ reply = no; a newsletter = no.

## Limits
- Additive migration only, if one is needed.
- No new cron.
- State the per-ticket model and the cost per day at current volume.
- Leave every other behaviour untouched.
