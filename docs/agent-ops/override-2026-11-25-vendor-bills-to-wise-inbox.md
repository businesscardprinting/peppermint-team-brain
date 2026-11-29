# Override 2026-11-25 (Austin, Cowork): every vendor invoice to pay is forwarded to the Wise bills inbox

Board run: fold into `claude/agent-ops/standing-overrides.md` (pointer + the lines below).

Austin: "peppermint-2650@inbox.wise.com … Anytime we have an invoice from a vendor to pay, it gets forwarded into Wise, and we can review it in there and test it later."

## Rule
1. **Wise bills inbox: `peppermint-2650@inbox.wise.com`** (Print Peppermint business profile 102347468).
2. Any vendor invoice we owe goes there: Hank, Handy, CLF, Vigor, EU partners, freight, contractors' invoices. It doesn't matter how it arrived (Drive folder, email, WhatsApp, upload to /admin/vendor-invoices). Forward it **as soon as it's checked and approved to pay**. If it's still under review, still forward it, and put HOLD in the subject.
3. **One email per invoice**, original PDF attached (a JPEG only if the vendor sent an image), sent from info@printpeppermint.com.
   - Subject: `<Vendor> (<Wise recipient name>) <invoice no.> – <CCY> <amount>`, plus ` – HOLD` if not approved.
   - Body: vendor, invoice number, amount, payment reference to use.
4. **Paying stays Austin-only** (money hard gate). Agents forward and prepare; Austin reviews and approves inside Wise. Partial pays: forward only the ones Austin chose, and note the rest in the review doc.
5. Log each forward (Gmail message id) in that vendor's invoice review doc and in `claude/finance/vendor-invoices/00-status.md`. After Wise pays it, set `vendor_invoices.paid_at` and run the realised-margin check (MARGIN-WATCH-1).
6. Firewall unaffected: this is our own inbox, never customer-facing.

## First use
25 Nov: Hank INVOICE 9.11 ($6,355, Gmail `1a2129f72b0361ab`) and INVOICE 9.28 ($4,570, Gmail `1a2129f7beb11338`) forwarded. INVOICE-October ($10,697) held by Austin's choice ("oldest first, not all").
