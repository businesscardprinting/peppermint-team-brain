# Customer quote page down, 15 Nov ~12:00 → 16 Nov ~01:20 UTC: FIXED. Follow-ups 16 Nov 01:30–02:10 and 08:00–08:55 UTC. STABILIZE-1 built; awaiting Austin publish.

**Symptom.** Every `/quote/QR-…?t=…` page showed "This is taking longer than it should" after ~20 s. Nobody could view or check out a quote (QR-2049, QR-1994, QR-2059 and others).

**Root cause.** `get-public-quote` (MARGIN-GUARD-2 code, saved 15 Nov ~11:55) selected `quote_requests.checkout_mode`; its migration was parked at 12:20 (outside the 06–12 window). Edge functions go live on save, so every call 500'd (42703). Same class as AUTH-LOCKOUT (6 Oct).

**Fix 1 (01:20 UTC, Quote Autopilot).** Added the 4 checkout columns only (additive). Verified 200 on QR-2059/2019/2060.

## 16 Nov early follow-ups (Cowork, on Austin's "run all 1–5 now, I'll publish after")

### 1. `quote.set_options` ("Could not find function quote_set_option_routes"): FIXED
- Applied `price-book-all-1-rpc-fixes.sql` (vendor_a_find / vendor_a_landed) and `qty-runsize-2.sql` (table `quote_option_routes`, storage trigger, `quote_set_option_routes`, runsize guard).
- Backfill moved vendor refs out of customer-readable options on **44 quotes** (84 route rows) — a firewall leak closed. 0 left.

### 2. Platform email `[email-enqueue-failed]`: ROOT CAUSE FIXED
- Statement timeouts in `enqueue_email` from cron `attention-sweep-15min` (missing index on `admin_notifications.dedupe_key`) and `today_board_read`. Indexes + INBOUND-NO-LOSS-1 part 1. 0 enqueue failures since (re-checked 08:55).

### 3. Quote reply bounce (Justin @ Massey, 13 Nov): NOT REPRODUCIBLE ON OUR SIDE (inbox `0f7c9a01` to the Closer).

### 4. MARGIN-GUARD-2 core: INSTALLED, ENFORCEMENT HELD for Austin
- Quote/route/cost triggers DISABLED; order-paid trigger passive (snapshot only). Turn-on SQL in the function comment. 2b / activation NOT applied.

### 5. SCHEMA-DRIFT-GUARD-1 sent to Lovable (built, needs publish).

## 16 Nov morning stabilization (08:00–08:55 UTC, Quote Autopilot session, Austin live: "fix this immediately … make sure it doesn't happen again")

Agent team: schema-drift auditor (read-only) + end-to-end money-path smoke tester (Playwright, no payment) + this session applying fixes.

| # | Found | Impact | Fix (live) | Rollback |
|---|---|---|---|---|
| A | Live Ops code calls `margin_check_quote(... p_discount)`; DB had only the 7-arg version | **Every quote.set_options / quote.send failed** ("Margin check unavailable") since 15 Nov ~11:55: no new prices on quote pages | 8-arg overload delegating to the 7-arg check (discount not yet evaluated; 2b replaces it) | `drop function public.margin_check_quote(uuid,jsonb,text,uuid,text,jsonb,boolean,jsonb)` |
| B | With A fixed, every Ops save recorded `checkout_mode='call_first'` from the MG2 evaluator (its "non-card" classifier flags business-card reorders too) | Would have locked checkout on most quotes as they were touched (enforcement Austin had held) | 7-arg `margin_check_quote` only writes checkout_mode while trigger `zz_margin2_quote_guard` is ENABLED (Austin's single switch); otherwise records the check and returns `checkout_mode: open`. QR-2026-2063 reset to open. 0 quotes call_first. | Re-create the previous body (same minus the `enforce` branch) |
| C | `shipping_upgrade_quote` (STABLE) → `estimate_ship_weight` (STABLE) both INSERT | Cart 2nd Day / Next Day prices never loaded (400) since ≥9 Nov | Both marked VOLATILE; verified as anon: 2nd Day 250 cards $19. Scan: no other STABLE/IMMUTABLE public function writes. | `ALTER FUNCTION … STABLE` |
| D | `record_terms_acceptance` never existed (PGRST202) | No terms-acceptance evidence for any checkout since ≥9 Nov (payments unaffected) | Table `terms_acceptances` + RPC (13 args incl `p_user_id`; anon/authenticated/service_role). Verified: rows landing (3 in the hour to 08:54). | drop function + table |
| E | `get_admin_badges` ~20 s (lead_watchdog_pending over 657 old items, 430 KB) | Admin header 500 on every page load (~100/day) | `lead_watchdog_cache` + cron `lead-watchdog-cache-10m` (SQL only, $0 AI); badges read the cache: 0.14 s | Restore `'waiting_customers', public.lead_watchdog_view(false)`; unschedule cron; drop table |

**Verified after fixes (smoke test 08:20 UTC + recheck 08:55):** quote pages 200 with options (QR-2059, 2057, 1914, 2019, 2061, 2062, 2063; prices render, no "taking longer"); quote checkout reaches Stripe Checkout (live session left unpaid, test quote QR-2026-1914 reset to quoted + internal note); signed-in cart checkout working (22 cart payments in 7 days, last 05:42 today); email enqueue failures 0; 0 quotes call_first; enforcement trigger still disabled.

**Payments dip:** quote-link payments stopped 14 Nov 17:07 → page outage + weekend + broken quote sends. Cart payments continued. Expect recovery from today; watch `payment_log` by source.

**Still open (low risk):** cron `dash-refresh-snapshot` times out ~6% of runs (dashboard numbers occasionally stale). Full test suite has 70 older unrelated failures (build and focused tests green).

## Prevention: STABILIZE-1 (Lovable `umsg_01m7hq7evdfbaaqparjfcrhw98`, built 08:5x, commit `69aa5b8`, 13.3 credits, $0 AI)
- Migrations 0726 (mirror of the A–E hotfixes), 0727 (admin-only gaps: invoice capture columns + review RPC, margin settings columns, quote_temperature without triggers; canary history table), 0728 (cron `money-canary-hourly` at :17).
- Pending hygiene: 5 applied files moved to `.lovable/pending/applied/`; `bundle-pick-2-gate.SUPERSEDED-do-not-apply.sql` (it would wipe the margin release_hold wrapper); hazard headers on margin-guard-2b (drop the 7-arg check in the same transaction) and invoice-recon-1 (param names).
- SCHEMA-DRIFT-GUARD-2: 5,180 files scanned, RPC argument names + overload ambiguity; 0 new drift; 78 reasoned entries in `scripts/schema-drift-allow.json`; CI fails on new drift.
- Money-path canary (internal quote QR-2026-CANARY, excluded from agent queues by its printpeppermint email): runs 08:37 and 08:53 passed 6/6 (quote page, shipping upgrade, terms, Ops set_options dry-run, Stripe checkout left unpaid, quote reset). Failures go to Needs you + admin alarm; last 24 runs on Agents → Health.
- Front end (needs publish): cart/zone copy now "ships by UPS from the US/EU" (no city or facility), signed-out cart checkout returns to the page with the cart open, cookie banner padded off the pay button, React #418 fixed on /notecards + custom edge page.
- Verified: the diff touches none of create-checkout-session, quote-pay, stripe-webhook, get-public-quote, send-quote-message or the Ops engine; all A–E hotfixes intact after the build.
- Law: `claude/agent-ops/override-2026-11-16-money-path-stability.md`.

## Next
- **Austin: publish** (STABILIZE-1 front-end fixes + production canary route; SCHEMA-DRIFT-GUARD-1 rides along). Then purge the Cloudflare cache and glance at Agents → Health after the next :17 run.
- Margin enforcement stays off until the "non-card" classifier stops flagging business cards.
- Watch: canary runs, `client_issues` for rpc 4xx/5xx, quote-link payments by source.
- Related, other chats: CUSTOM-LADDER-1, ADMIN-THREAD-FIX-1, REORDER-ZERO-1 (`claude/incidents/admin-bugs-2026-11-16/00-status.md`), all queued in Lovable behind STABILIZE-1, all need publish.
