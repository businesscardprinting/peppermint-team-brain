# INBOX-CONVERT-FIX-1 v2 · paste-ready Lovable prompt (7 Nov 2026). Supersedes v1 (`lovable-prompt-INBOX-CONVERT-FIX-1.md`).

v2 adds the vendor-misclass guard after Bill Young's holiday-card email (ST-261107-003) was classed `vendor`. Both Cowork sends (3 Nov and 7 Nov) were refused by the session safety check, so **Austin pastes this in the Lovable editor** (window 06:00–12:00 UTC), then publishes once it reports green.

## Prompt (send as is)

# INBOX-CONVERT-FIX-1 (BUILD only, no publish, no customer emails)

## Problem
Since 23 Oct 2026 23:23 UTC no support ticket has been auto-converted to a quote and none has received a `quote_suggestion`. Before that: 209 conversions and 76 suggestions. The detector still runs (`support_tickets.quote_detect_at` is stamped on every ticket), but every result is empty, and nothing raises an error. Confirmed again on 7 Nov: 0 suggestions and 0 conversions on every day from 30 Oct to 7 Nov (~760 tickets).

Examples: ST-261102-128 (rigid gift boxes) and ST-261106-093 (Room to Rise, RUSH 250 cards): both customer class, quote_detect_at set, quote_suggestion null, converted_to_quote_id null.

Second bug, triage: ST-261107-003 ("Custom holiday cards", from wwyoung1@gmail.com, a plain customer quote request) was classed `vendor` with confidence 1.000. A free-mail sender that isn't in vendor_directory / vendor_rfq_recipients must never be classed vendor.

## Do
1. **Root cause.** Find why quote detection and auto-convert stopped producing output around 23 Oct 23:00 UTC. Check commits from that window, the model call (on 28 Oct Claude rejected tool names containing dots; see BOB-400-FIX-1), API key or model id, the confidence threshold, and any try/catch that swallows errors. Report the cause in plain words.
2. **Fix.** Make it convert again exactly as it did before 23 Oct: same thresholds, same quote fields, files carried over, ticket linked via `source_ticket_id` / `converted_to_quote_id`.
3. **Vendor misclass guard.** At triage, `vendor` requires the sender's domain to be in `vendor_directory` or `vendor_rfq_recipients`, or a known vendor-system sender. Otherwise free-mail senders (gmail, yahoo, outlook, icloud, hotmail, aol) whose text asks for pricing or a product fall back to `customer`.
4. **No more silent failure.**
   - Store the detector's error on the ticket (a new nullable column is fine).
   - Raise one Needs-you card (owner Austin, lane inbox) when either of these happens: detection errors on 3 tickets in a row, or a UTC day has ≥5 customer-class tickets and 0 suggestions.
5. **Backfill, DRY RUN only.** Re-run detection on customer-class tickets created since 23 Oct 23:00 UTC that have no converted_to_quote_id and no staff reply. Do NOT convert them and do NOT email anyone; some may have been answered from Gmail. Write the list (ticket, email, subject, would-convert yes/no, confidence) to `docs/inbox-convert-fix-1-report.md`.
6. **Tests.** Add detector tests on 4 sample texts:
   - the ST-261102-128 body = convert;
   - the ST-261107-003 body (gmail sender, holiday card request) = customer + convert;
   - a vendor RFQ reply = no;
   - a newsletter = no.

## Limits
- Additive migration only, if one is needed.
- No new cron.
- State the per-ticket model and the cost per day at current volume.
- Leave every other behaviour untouched.

Run the full build and fix until it passes.
