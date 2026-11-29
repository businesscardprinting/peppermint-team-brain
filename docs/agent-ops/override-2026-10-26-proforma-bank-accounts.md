# Override 2026-10-26 (Austin, Cowork): bank accounts on proformas and terms invoices

Board run: fold into `claude/agent-ops/standing-overrides.md` (pointer + the lines below).

Case: Palram DE PP-2026-0915. Francis reported: "the bank details on the second page is not available now".

Austin, first message: "I guess you can include all three of our bank accounts, or maybe later build a function where we can choose. I actually wouldn't mind giving them our Sparkasse information, but I wouldn't mind giving them our Wise bank account."
Austin, later the same day: "send … the correct invoice … It should be written in German, and it should have my Berliner Sparkasse account … email it to them and CC Amir."

## Rule
1. Every proforma, and every invoice for an order that isn't paid yet (PO, Net terms, bank transfer), carries our bank details. A PAID stamp only appears once the money has actually landed.
2. Which accounts:
   - German B2B customers get a **German invoice (Rechnung) showing Berliner Sparkasse only**.
   - Other EUR customers can get Sparkasse plus Wise EUR ([bank account removed]).
   - USD customers get **Wise USD (ACH/wire)**.
   - Staff may pick any of the three; INVOICE-BANK-1 adds tick boxes for this.
[line removed: personal]
4. Send invoices to the customer's accounts-payable address with the person who ordered in CC. Palram DE uses **invoice.de@palram.com**.
5. Bank details on customer documents are not covered by the firewall. Everything else in the firewall (vendors, costs, routes) still applies.

Status and builds: `claude/finance/invoices/00-status.md`.
