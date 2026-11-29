# STUB — archived to Google Drive (housekeeper, 2026-10-05 17:44 UTC)

**Was:** QR-2026-1182 Noa / NDC Studios → Northstar NV: invoice reissued and sent 2 Oct 17:34 UTC (35 metal NFC/QR cards, 25 Northstar + 10 Horizon, EUR 880 net, 0% VAT intra-Community reverse charge; Bill To = Northstar NV via Noa's `invoice_settings` row; card or Wise transfer, ref QR-2026-1182; post-payment plan for Orders Autopilot).

**Drive:** `quotes__qr-2026-1182-northstar-invoice-2026-10-02.md`, id `1IB7SP2VF00P6RGusqMhVRcS4WcjIRC3W`, folder "04 proofs, builds and quote drafts" (15IJcrZxKC-XWbdeLDCJSDn4gDr4YZd5u). Verified md5/byte-for-byte (3,645 bytes) before this stub replaced it.

**Open items at archive time (as of 2 Oct; may be resolved):**
- Our EU VAT ID isn't on the proforma PDF (reverse-charge invoices normally need it) — add to `quoteDocumentPdf.ts` companyLines or confirm the invoicing entity.
- Bank transfer is manual: when Noa's Wise transfer lands, "Record offline payment" on the quote creates the order; Orders Autopilot then proofs.
- `invoice_settings` for Noa's user bills Northstar NV on every future invoice unless edited.
- Noa to confirm the 35 QR URLs; metal vendor cost still unconfirmed (quotes due after Oct 8).
- PDF quirk: totals jump to page 2 (ensure(126,true)).

**Restore:** `mcp__Google_Drive__download_file_content` with the id above, base64-decode, write back to this path. Index row: `claude/housekeeping/index-2026-10-05.md`, Run 16:47.
