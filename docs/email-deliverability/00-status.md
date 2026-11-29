# Email deliverability: status (30 Oct 2026, ~06:55 UTC)

Owner: Cowork (Austin chat: Alexandra @ Tatcha / email block list). Rule: `claude/agent-ops/override-2026-10-29-email-delivery-guard.md` (block list is MANUAL-ONLY; every customer message gets emailed).

## Verdict
Our sending reputation is healthy: 30 days = 16,413 delivered, 10 hard bounces (0.06%), 73 soft, 1 complaint. The problems were **self-inflicted silent drops inside our own platform**, not inbox providers:
1. **Automatic block list** (fixed live 30 Oct ~05:15 UTC): 2,156 auto-blocks deleted (2,117 from a 9 Oct `resend_backfill` with no bounce detail, plus 39 from the bounce webhook / bounce notices / campaign invalids). Backup `suppressed_emails_backup_20261030`. `is_email_suppressed()` transactional = manual only. Trigger `trg_suppressed_emails_manual_only` blocks future auto-adds.
   - Writer: `supabase/functions/resend-engagement-webhook/index.ts`, commit `75f19d6b` (9 Oct 11:53 UTC, email programme lane).
   - The 9 Oct backfill rows have no writer in the repo or functions. Most likely a one-off SQL run by an agent, never approved by Austin.
2. **"24h collapse"** (still live until EMAIL-NO-COLLAPSE-1 is published): `notify-order-message` skips the customer email when one went out in the previous 24 h.
   - 30 days: 100 skipped emails, 55 customers. 14 days: 37 order messages on 29 orders never reached the inbox, mostly "proof vN is up".
   - Flagged 15 Oct after the 0681 chargeback; never fixed.
   - **Customers waiting on a proof they were never emailed about:** Beau Spilker PP-2026-0959 (v2, 29 Oct), Tom Franciskato 0951, Bridget McIver 0927 (v3), Victor 0926 (v4), Amir Hudson 0915 (v1), Mac Goldman 0933 (v2, revision).

## DNS (read-only, 30 Oct; DNS on Cloudflare)
| Record | Value | Note |
|---|---|---|
| MX root | Google Workspace (aspmx + alt1–4) | OK |
| SPF root | `v=spf1 include:_spf.google.com ~all` (1 lookup) | OK. Resend uses its own return-path subdomains |
| SPF send.printpeppermint.com / send.mail.printpeppermint.com | `include:amazonses.com ~all` + MX feedback-smtp SES | OK (Resend bounce domains; relaxed alignment passes) |
| DKIM | google._domainkey (2048), resend._domainkey (root), resend._domainkey.mail | OK, all present |
| DMARC root | `p=none; rua=mailto:info@printpeppermint.com` | Reports land in the info@ inbox as noise, and nobody reads them |
| DMARC mail. | `p=none; pct=100; rua=mailto:dmarcreports@lovable.dev` | Reports go to Lovable; we never see them |
| inbound.mail | MX → SES inbound | OK (Resend inbound) |
| BIMI / MTA-STS / TLS-RPT | none | optional, later |

## Pipeline
- `email_send_log` "pending" (2,737 in 30 d) is a queue state only. Every pending row has a final row; nothing stuck.
- Failures in 30 d: 5 magic-link "Failed to enqueue", 2 Resend 429s (rate limit, not retried), 1 DLQ "Emails disabled for this project".
- Inbound (`inbound_email_log`, 30 d): ~5,300 processed. 1,441 auto-filed/blocked = system mail only (newsletters, our own notify, Zendesk, Wise, Stripe…); no customer address found among them.
  - Errors: 16 Calendar "Accepted" notices (harmless); 12 Oct statement timeouts still created tickets.
  - `email_unmatched` backlog = 0.
- `unemailed_customer_messages` overstates: quote emails reach Resend without an `email_send_log` row (730/742 delivered), and `migrated_from_quote` copies are counted. EMAIL-NO-COLLAPSE-1 fixes the view.
- Gmail Postmaster Tools: not reachable from here.

## Lovable
- EMAIL-DELIVERY-GUARD-1 (29 Oct) + 1b (`umsg_01m65kjhaafvktg532d4zge6j9`, commit `1be5bad1`, 59 tests): built, not published. The rewritten SQL is parked at `.lovable/pending/email-delivery-guard-1.sql` (alerts/history + owner manual block).
  - Bailey and Francis have Telegram enabled but no linked chat IDs, so their alert copies won't arrive.
- EMAIL-NO-COLLAPSE-1 (`umsg_01m65r6bqhf2kafkc8rxhgqqm0`): sent 30 Oct ~06:50 UTC, build only. Every customer-visible message gets emailed (3-min batch, never skip), 429 retry, emailed ✓/✗ per message, true unemailed view.

## Next (Austin)
1. Publish GUARD-1 + 1b + NO-COLLAPSE-1 once NO-COLLAPSE builds. The parked SQL goes in inside 06–12 UTC with that publish.
2. Catch-up emails to the 6 proof customers above (default: Orders Autopilot sends the proof link from info@ today).
3. DNS (needs go): point both DMARC `rua` at a dedicated reports inbox/aggregator; add our address to mail.'s DMARC. Keep `p=none` until 2–4 weeks of clean reports, then `p=quarantine`.
4. Sign up Gmail Postmaster Tools for printpeppermint.com and mail.printpeppermint.com (5 min, TXT verify).
5. Link Bailey's and Francis's Telegram chats so the "customer can't hear us" alerts reach them.
