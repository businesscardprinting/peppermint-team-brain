# INBOX-LEAD-GUARD-1 · Lovable prompt (BUILD only, Austin publishes)

Written 17 Nov 2026 by Cowork after Lori Sharp @ Admarc (repeat customer since 2019) emailed a reorder three times (11, 12, 13 Nov) and got no reply for 6 days. Quote QR-2026-2085 was set up by hand on 17 Nov.

## Prompt (send as is)

# INBOX-LEAD-GUARD-1

Three bugs together let a real customer's reorder sit for 6 days. Fix all four items below. BUILD only, no publish. Write a short report to `docs/inbox-lead-guard-1-report.md`.

1. **Sender rules must never bury a known customer.**
   - In `src/lib/inbox-agent/core/rules.ts`, `systemMailVerdict()` runs `matchRule()` before any known-sender check. The seed rule `inbox_sender_rules` pattern `dmarc` (match_type `contains`, verdict `system`) matches `lori@admarc.com`, because "admarc" contains "dmarc". Her emails on 12 and 13 Nov (ST-261112-115, ST-261113-085) were auto-filed as system mail.
   - Fix A: `contains` rules match against the local part, or as a whole token (split on `@ . - _ +`), never as a raw substring of the whole address. `dmarc` should still catch `dmarcreport@microsoft.com`, `noreply-dmarc-support@google.com`, `*@dmarc.yahoo.com`, `*@fastmaildmarc.com`. It must not catch `lori@admarc.com`.
   - Fix B: if the sender is known (has `user_id`, a past order, or a past quote, the same check as `knownSender`), the sysmail guard returns null unless the match is an exact `email` rule. Known customers always reach People.
   - Add tests for both cases.

2. **Zendesk-sourced tickets skip quote detection.**
   - Customers still email the old `support@printpeppermint.zendesk.com` address. Those tickets get `source='zendesk'` and never get `quote_detect_at`. Lori's first email (ST-261111-117, known customer, a clear reorder with specs and quantities) was never looked at. 0 of the 6 Zendesk tickets in the last 14 days were detected.
   - Run every customer-class ticket through the detector, whatever its `source`. Pull the Zendesk attachments into storage the same way the Gmail path does, so files land on the ticket (today they show "Available in Zendesk").

3. **The quote detector has been nearly silent since 8 Nov.**
   - `ai_call_ledger` role `inbox_extract`: 253 calls on 7 Nov, then 7, 2, 7, 6, 1, 1, and none after 13 Nov. `inbox_convert`: last call 8 Nov. `inbox_triage_decisions` dropped from 20–60 a day to 1–3. The `inbox-triage-5min` cron and its lease still run every 5 minutes and report success.
   - Find what changed around 8–9 Nov (a filter, a budget gate, a lease or a query) and restore detection. The route must return counts (`scanned`, `detected`, `converted`, `skipped_by_reason`) so a silent stall is visible.
   - Backfill: run detection once over every customer-class ticket from the last 21 days that has `quote_detect_at is null`, no `converted_to_quote_id`, and no staff reply. Suggest only, no auto-convert on the backfill. List them in the report.

4. **Watchdog: no customer email sits unanswered.**
   - A cron every 30 minutes, inside the app, with no LLM. Flag any ticket that is customer-class (or from a known sender, whatever class it was filed under), has no staff or agent reply, no linked quote or order, and is older than 2 business hours. Raise it on the Today board (Bailey lane) and in `/admin/agents` → Needs you.
   - Also flag any known customer whose ticket was auto-filed (system, marketing, vendor, spam). That's the case that hid Lori.
   - The existing `inbox_watchdog_runs` Gmail watchdog has reported `source: unavailable` since October. Either fix it or retire it; say which in the report.

5. **Quote send fails for inbox customers (same bug class as ADMIN-THREAD-FIX-1).**
   - In `src/lib/messages/translation.server.ts`, `threadLanguage()` queries `quote_messages.sender_type` for quote threads. That column doesn't exist. Any customer whose language was auto-detected (`customer_message_languages.source = 'detected'`, which is every inbound-email customer) gets `quote.send` failing with "Customer language evidence unavailable". It failed twice on QR-2026-2085 today.
   - Fix it the way order threads were fixed: identify customer rows by `sender_id` (quote owner) or by inbound source with no staff sender. Add a test. Check `agent_commands` for other `quote.send` / `thread.post` failures with that error in the last 14 days and list them in the report.

Out of scope: no changes to the pricing, the margin guard or the customer-facing pages.
