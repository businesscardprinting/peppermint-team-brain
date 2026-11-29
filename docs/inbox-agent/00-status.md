# Inbox integrity: status

## 2026-10-09 ~00:20 UTC · INBOX-ANSWER-GUARD-1 sent (+ Gmail mirror), QUOTE-EMAIL-FIX-1 sent
**Trigger:** Austin asked how to reply to Ridge Dyal's trade/reseller email (info@, 8 Oct 23:10 UTC) and how to automate replies like it.

**Finding:** it was already handled end to end. ST-261008-158 → Inbox Agent auto-converted (92%) → **QR-2026-1349** → Quote Autopilot replied 23:36 UTC (26 min): trade invite to /trade (application does have `tax_id_or_resale_cert` + `resale_cert_file_url`), public-ladder prices for raised gold foil / raised spot gloss / soft touch at 250/500/1,000 with US shipping, 4–8 business days, digital proof, 14-day reprint guarantee, US blind ship, $8 kit. Ridge replied 23:43 (dropship business for contractors, realtors, local SMBs; will review the application); autopilot answered 23:58 and corrected the email footer's "3 weeks". Thread owner: Quote Autopilot. No Gmail reply needed.

**Gaps it showed:**
1. Gmail info@ still shows the thread as unanswered (replies go out from the quote thread), so humans may double-reply. Gmail's own "Suggested reply" offered off-policy copy.
2. Ticket went `solved` at conversion with no ticket-thread reply. Legit here, but the same pattern hid Melissa's emails.
3. Quote email template: "Hi dyalridge299" greeting; hard-coded "about 3 weeks" footer; two "Best value" badges per option.

**Sent (BUILD only, need Austin's publish):**
- `umsg_01m4f26katenqvy4emshp0vvej` **INBOX-ANSWER-GUARD-1**: Parts 1–4 below + Part 5 (conversion = answered only once the quote/order thread is answered; QR-1349 is the must-not-alert test) + Part 6 (Gmail mirror: `PP/Answered` label + mark read, archive optional OFF, behind `agent_settings.gmail_mirror_enabled`; no new OAuth; may need a `gmail.modify` secret, Austin-only key step).
- `umsg_01m4f26wwwfrr93zt69cty8b43` **QUOTE-EMAIL-FIX-1**: greeting, footer built from options, one "Best value" badge.
- Log: `claude/command-center/lovable-send-log-2026-10-09.md`.

**Next**
1. Read both Lovable results; if Part 6 waits on a secret, raise it as a Needs-you item for Austin (secret name, scope, default: leave mirror off).
2. After publish: confirm QR-1349 raises no card; count of `actioned` → `needs_human` flips; sweep the cards that appear.
3. Side ideas filed in `claude/command-center/inbox/2026-10-09-inbox-guard-ridge-trade.md` (event-triggered autopilot, situation playbooks, reseller lead type, Gmail suggested-reply off, flat 500/1,000 per-card ladder).

## 2026-10-08 ~17:30 UTC · Melissa Keel @ Engineering Partners (Las Vegas), QR-2026-1016
**Complaint (live chat, Austin present):** 3 follow-ups unanswered, "undeliverable" errors, proof/revision trail lost.

**Findings**
- Her Sep 15, Sep 18 and Oct 5 emails all reached info@ AND became tickets (ST-260915-060, ST-260918-066, ST-261005-178). Zero staff replies, never read. The two Sept tickets were set `solved` (Sep 20, Sep 25) with no reply. The Oct 5 one was triaged `proof_feedback` / `support_intent_state='actioned'` but nothing happened (no quote link, no reply, no task).
- Her Oct 7 email to info@ is nowhere: not in Gmail (incl. spam/trash), not in `inbound_email_log`. It was rejected before Google delivered it, or sent to another address. **Not yet proven which.** Need her bounce text (Austin asked).
- DNS is fine: printpeppermint.com MX = Google (aspmx + alt1–4). Inbound pipeline healthy: ~960 inbound rows in 5 days, no errors, last one minutes ago. No DNS or mail-server change made (nothing proven broken).
- The proof + her revision request are not on the platform (quote thread only has "quote sent" Aug 28 and an internal print-ready Drive link from Michael Payos, Sep 7). Austin/Francis to confirm where the proof went out from.
- Quote: Soft touch + raised spot UV both sides; Melissa, Charmaine, Gio, Manny, Sherri ×100; Nimr, Eli ×250; $920.

**Done**
- 17:2x UTC: replied in her Oct 5 Gmail thread from info@ as Austin (apology, her emails did reach us, asked for revision notes, bounce text, ship-to confirm, call at [phone removed]). Gmail msg `1a11c839d9ba7356`.
- ST-261005-178 priority → high (still `new`).

[line removed: personal]

**Prevention (INBOX-ANSWER-GUARD-1, sent 2026-10-09, see top block):**
1. A customer ticket can't go `solved` with no outbound reply unless a reason is picked (answered elsewhere / spam / vendor / duplicate), recorded with who.
2. `support_intent_state='actioned'` only when a real artefact exists (reply sent, quote/order linked, task created); otherwise `needs_human`.
3. Hourly server cron: customer ticket with no staff reply after 4 business hours → Needs-you card + red on /admin/support; follow `quote_requests.email` to link tickets to open quotes automatically (Melissa's had an open quote by the same email).
4. Vendor-domain mail (vendor_* tables, known factory domains) never classed `customer`.

**Side idea:** give agents read access to Google Workspace Email Log Search (Admin SDK Reports API) so rejected-at-edge mail can be traced without the customer forwarding the bounce.

**Open from 8 Oct**
1. Melissa's bounce text → trace (Workspace Email Log Search: recipient info@, sender epinc.pro, Oct 7).
2. Her revision notes → designer on proof v2 (Orders Autopilot / Austin).
3. Sweep the 32 `actioned` tickets (owner: Reply Responder / Order Concierge; one voice per thread).
