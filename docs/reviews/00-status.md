# Reviews & UGC engine ("Client Notes"): status

Updated 2026-10-16 ~06:50 UTC. Owner: Reviews chat. Rules: `claude/agent-ops/override-2026-10-08-review-requests.md` + the 16 Oct block in `claude/command-center/inbox/2026-10-16-review-system-audit.md` (to fold into standing-overrides; it supersedes the 8 Oct timing and back-catalogue items). Sends: `claude/command-center/lovable-send-log-2026-10-16.md`.

## 16 Oct 2026: full audit (Austin: "something is broken in the review chain")
**Found**
- REV-FIX-1 is live and the 15:00 UTC cron works: 125 asks 8–15 Oct. **0 notes submitted.** 10 customers opened /review; 7 hit a 406 (the page reads `review_requests`, `orders`, `order_items`, `proofs` with the anon key; RLS blocks them, so no order card or photo, and the page looks generic). 1 submit attempt failed to fetch.
- No reminders sent yet (Oct 9 batch misses the +6 d cutoff by seconds at 15:00).
- Asks hit customers still waiting on items/reprints: PP-2026-0542, 0557, 0551.
- `delivered_at` is never set on platform orders (0 of 241 in 60 days), so carrier-delivered timing never applies.
- Only 3 live approved notes on the whole site. Public /reviews is noindex and renders 0 notes in server HTML.
- PP-2026-0633 said she "wrote a nice review": nothing on our site, likely Google. No `google_review_url` on file.

**Done**
- `review_requests_enabled` → false (asks and reminders paused until REV-FIX-2 is published). Re-enable: `update studio_tuning_overrides set value='{"enabled":true}' where key='review_requests_enabled';`
- Paused requests on PP-2026-0542, 0557, 0551 (`feedback_paused_at`).
- **Legacy import: 776 real notes** into `reviews` (status approved, `source='legacy_import'`, `admin_notes LIKE 'LEGACY-IMPORT-2026-10-16%'`), 2015-11 to 2022-08, avg 4.81 (5★ 693, 4★ 50, 3★ 16, 2★ 4, 1★ 13). Sources: 2019 CollectReviews-era export, OPS order-feedback sheet, Sept 2022 CollectReviews backup (the 2023 Shopify sheet is the same 993 rows). Dropped 698: 315 duplicates, **380 rows from six 2015 staff accounts (launch seeding: Austin, Taro, Nat C., Josh M., Wendy T., Mike A.)**, 3 held eKomi rows. No photos in any source. Some OPS bodies are cut at 255 chars in the source. Rollback: `update reviews set deleted_at=now() where admin_notes like 'LEGACY-IMPORT-2026-10-16%';`. Working files (clean/dropped CSVs, SQL) are in the chat workspace; raw downloads contain customer emails and stay local.
- Needs-you card `fc3512b9` (publish, Google review link, Eric C. 1★).
- Lovable: REV-FIX-2 and REV-B1 resent ~06:4x UTC after the window/URL-map holds (send log). Queued behind SHIP-UP-1.

**Decisions (this chat, from Austin's brief)**
- Timing: first tracking + 5 d US/CA, +12 d intl, delivered +2 d. No carrier polling. Never while anything is owed (partial shipment, open reprint, open quality case, unanswered message).
- Bulk: wave 1 = platform orders since 1 Mar 2026 without an ask (~230), 60/day after publish. Wave 2 = legacy `SP-` customers (~6,800) inside the email lane's 9 Nov re-permission flow, not a separate blast.
- Aspects: quality, service, design guidance (public); value, timing "compared with what we told you" (internal until Austin says).
- Reward 5/10/15% unchanged; display editorial, no star walls; schema only on Product pages with 3+ matching notes; none on Organization.

## Open for Austin
- **Publish** REV-FIX-2 + REV-B1 once built.
- Google Business Profile review link → `studio_tuning_overrides.google_review_url`.
- Eric C. 1★ (June, 20pt ordered / 16pt received): approve with a public reply? Default approve + reply Mon 19 Oct.
- 33 legacy notes at 3★ or lower are now public (2015–2021): public replies on the worst? Default: reply to the 1★ ones in founder voice ("that was the old shop; here's what changed").
- Confirm dropping the 380 seeded 2015 staff reviews (default: stay dropped).

## Next (Reviews lane)
1. Read REV-FIX-2 / REV-B1 results; check the e2e test and the preview /review and /client-notes on a phone.
2. After Austin publishes: re-enable the cron, set `review_backfill_since`='2026-03-01' and `review_max_per_run`=60, confirm the first run in `email_send_log`, watch the funnel card for submissions.
3. Hand wave 2 to the email lane (inbox note filed).
4. Later: Google review sync, reply-to-note capture, Merchant Center feed registration (Austin).
