# RFQ-SHEET-1 · Make the Ops Grid Quotes tab the one place for every vendor RFQ

Written 17 Nov 2026 ~21:00 UTC (Cowork, Austin chat). Queued for the 06:00 UTC window on 18 Nov (no-dev-outside-window rule). Log the send in `claude/command-center/lovable-send-log-2026-11-18.md`.

## Prompt (send as is)

# RFQ-SHEET-1 (BUILD only, no publish)

## Why
Austin, 17 Nov: "When I make RFQs to vendors, they get spread out all over the place and WhatsApp, whatever. I add them continually to the sheet from Claude or from our site or from email, doesn't matter. Then I just ping the vendor and say, 'Hey, there's a new quote on the sheet. Please answer it.'"

GRID-3 built the Quotes tab (staff + press views, New RFQ, price paste, award check) but it isn't release-ready, and GRID-FINISH-1 tied it to the order handoff, which is still incomplete. **Split the RFQ part out and make it shippable on its own.** The award → order handoff stays a manual step for now (staff use the existing assign flow); don't block this job on it.

## State to start from (verify, don't rebuild)
- Tables: `vendor_quote_requests` (≈583 `pending`, oldest Mar 2026; 112 created in the last 7 days), `vendor_rfq_rounds`, `vendor_rfq_recipients`. Quotes tab UI from GRID-3 (migrations 0741–0744), 0747 from GRID-FINISH-1.
- Ops Bus `vendor.request_quote`: last 14 days 6 done, **14 failed `worker_timeout`**, 3 `blocked_by_policy` ("Selling prices or margins in vendor request"). Agents can't reliably put RFQs on the sheet today.
- Read `docs/grid-3-report.md` and `docs/grid-finish-1-report.md` first.

## Do
1. **One intake function, every door.** One server function `rfq_create(...)` (job/quote link optional, vendor(s), spec text, quantities/tiers, files, due-by, source) that every path calls:
   - **Staff:** "+ New RFQ" on the Quotes tab, and an "RFQ this" button on the admin quote page (pre-fills spec + files from the quote).
   - **Agents / Claude:** make Ops Bus `vendor.request_quote` call `rfq_create` and return within the worker limit (no `worker_timeout`; do slow work like file copying async). Keep the firewall check, but it must only block selling prices / margins / customer contact, with the exact field named in the error.
   - **Email:** an email to info@ from staff whose subject starts with `RFQ:` (or forwarded with `RFQ` + vendor name in the subject) becomes a **draft** RFQ (spec = body, attachments = files, vendor guessed from the subject) for a person to confirm in one click. A vendor reply whose subject contains `VQR-YYYY-NNNN` is logged on that RFQ (status `answered`, `vendor_responded_at`, body + attachments) instead of sitting in the inbox.
   - **WhatsApp / anything else:** "Paste a vendor answer" on the RFQ row (text + images), parsed for price/tier/lead time where it's obvious, stored as the vendor's answer with source `whatsapp_paste`.
2. **The vendor answers in the sheet.** Press view → Quotes tab shows only that vendor's open RFQs, in their language, newest first, with a clear "Waiting for your price" count. They enter price per tier, freight, lead time and a note. Hank (中文) and Handy must work on a phone.
3. **Ping the vendor (the main ask).**
   - A **"Ping vendor"** button on the staff Quotes tab, per vendor: "N new quotes waiting". It sends one short message in the vendor's language with a deep link to their Quotes tab (`/ops-grid?tab=quotes`), by email (existing vendor email path) and offers a **WhatsApp share link** (wa.me with the text prefilled) for staff to send from their phone. No WhatsApp API.
   - Log `pinged_at` / `pinged_by` per RFQ; show "Pinged 2 h ago" on the row. Max one auto-email per vendor per day; manual pings any time.
   - Text (EN source): "Hi {vendor}, there's {n} new quote request(s) on the Peppermint sheet. Please add your prices here: {link}. Thanks!"
4. **Clean the backlog so the sheet is usable.** Don't delete. RFQs `pending` older than 30 days → `stale` (one-click restore), hidden from the default view behind a "Show stale" toggle. Report the counts per vendor before/after.
5. **Staff view essentials:** filter by vendor / status (draft, sent, pinged, answered, awarded, stale); linked QR/PP number; best landed price + fastest per tier; "Open quote" link. Money columns owner-only (existing rule).
6. **Firewall:** vendors never see customer names/contacts, selling prices, margins or other vendors' answers.

## Limits
- Additive migrations only; no new cron unless needed for the daily ping digest (then state runs/day and cost; no AI).
- No changes to orders, customer pages, Stripe, pricing.
- Award → order handoff not in scope.

## Tests
- Same RFQ created via each door (UI, Ops Bus, email draft, WhatsApp paste) appears once on the right vendor's tab.
- Ops Bus `vendor.request_quote` completes under the worker limit with 5 files attached.
- Vendor sees only own rows; no forbidden fields in RPC output.
- Ping: email sent once, WhatsApp link correct per language, `pinged_at` logged.
- A vendor email reply with `VQR-` in the subject attaches to the right RFQ.

Report: what's live after publish, the Ops Bus payload example for agents, the email subject format for Austin, backlog counts, and a one-line rollback. Run the full build and fix until it passes. BUILD only, do not publish.
