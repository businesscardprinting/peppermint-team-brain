# RFQ Desk (RFQ-DESK-1) · status

Austin, 22 Oct 2026: "create a request for quote section… eight vendors replying to one project… analyze their offers… empowers us, the humans, to make executive, very quick, and effective decisions on which vendor is most appropriate."

## State
- Prompt written: `claude/vendor-rfq/rfq-desk/lovable-prompt-RFQ-DESK-1.md` (brain repo copy `docs/vendor-rfq/rfq-desk/`).
- **NOT SENT**: Lovable workspace out of credits at ~13:58 UTC 22 Oct. Adding credits is Austin's (money gate). Then send the prompt as-is, ideally inside the 06–12 UTC window so the migration applies directly (outside it, the prompt parks the migration in `.lovable/pending/rfq-desk-1.sql`).
- Lovable thread was idle; last job STAFF-ASSIST-10 ended with typecheck errors in `src/lib/staff-assist/closing.server.ts` (the prompt asks to fix only if they still break the build).

## What it builds
- `/admin/rfqs` list + `/admin/rfqs/$code` comparison board: tier and freight switchers, landed total and per unit (same formula as the quote page incl. $30), in-hand date, sell ÷ landed chips, cheapest / fastest / best-value badges, Compare 2–4, phone cards.
- One-tap Shortlist / Award / Decline / Follow-up (draft). Award writes `cost_observations`; non-owner awards on prospects or red multiples become Needs-you cards; agent awards are proposals only.
- New `vendor_rfq_offers` (structured tiers, freight, incoterm, duty, days, currency + FX, raw text) and `vendor_rfq_events` (decision log); staff-only RLS via `vendor_hub_staff()`.
- Agent actions `rfq.round_create`, `rfq.record_offer`, `rfq.shortlist`, `rfq.decline`, `rfq.follow_up_logged`, `rfq.award` (propose), `rfq.get_round`, `rfq_board(code)`.
- Quote page RFQ card + "New RFQ round"; price check falls back to the awarded offer.
- Fixture preview `/desk-preview?view=rfq` with PP-CCB-2026-10.

## Gaps found in today's data
- Only 4 of 425 recipients have `landed_total_cents`; 167 are `unknown`; 13 of 20 rounds lack sent/reply-by/capability.
- No CNY/HKD/MXN in `currency_rates` (FX stored per offer instead).
- Directory vendors can't get VQRs (`vendor_quote_requests.vendor_id` = portal user).
- Only 5 directory vendors link to `vendor_companies` (cost book).
- `markup_floors.packaging_volume` = 1.4×.

## Next
1. Austin adds Lovable credits → send RFQ-DESK-1 → review → publish.
2. Backfill PP-CCB-2026-10 offers as they arrive (24–26 Oct).
3. RFQ-DESK-2 ideas: NNN signed flag per vendor, platform-sent RFQs with reply-to tokens (Supplier Desk spec), auto-parse vendor replies into offers.
