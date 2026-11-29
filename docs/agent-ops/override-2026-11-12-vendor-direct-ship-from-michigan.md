# Override · 12 Nov 2026 · Any US vendor shipping direct to a client ships blind from Peppermint, Clinton Township MI

Source: Austin, Cowork chat (PP-2026-1057 Lauren @ GP Fund Solutions, Gold Image envelopes): "Make sure they ship it blind with our company information and Handy's Clinton Township, Michigan return address. If that's not logged in our system, let's get it in there." Same chat: "It's fine if they mail it to the Flower Mound address, but it's better if it goes to the Handy address."

## Rules
1. **Every US vendor that ships straight to our client ships blind.** This covers 4over, Gold Image, Axiom and any other US trade printer. Blind means:
   - no vendor name, invoice or pricing on the label or in the box;
   - sender = our company and the hub return address.
2. **Ship-from / return address on the label:**
   ```
   Peppermint
   23170 Giacoma Court
   Clinton Township, MI 48036
   United States
   ```
   Never write "Handy Bindery" on a label or in anything customer-facing. Fulfillment partners stay firewalled. Phone optional for US-to-US (override 2026-10-29).
3. **Client-facing paperwork** (invoices, receipts, formal documents) uses the same Peppermint + Clinton Township address as our business address. Don't use Austin's Flower Mound legal address on client documents. That address stays for legal and vendor forms (`topics/business-entity` in memory).
4. **Overseas vendors** still ship to the hub, never direct (`claude/policies/overseas-vendors-ship-via-hub.md`). This rule is only for US vendors already allowed to ship direct.
5. **Trade-program white-label orders** keep the member's own ship-from (`orders.blind_ship_from`). Don't set `blind_ship_enabled` on our own client orders just to record this: that flag means white-label for a trade member, and it strips our branding.
6. **When placing a vendor order** (email, web or API), write the blind instruction and this ship-from into the order every time. Check the vendor's tracking page shows Peppermint as sender before sending tracking to the client (override 2026-11-02).
7. **Two sides, kept separate** (Austin, 12 Nov):
   - Sell side: Peppermint invoices the client.
   - Buy side: we buy from the vendor on a **trade / reseller account** with a discount and blind drop-ship to our client.
   - When a vendor's reseller sign-up asks for a resale certificate, it's fine to **let them charge us state sales tax** instead, and still ask for trade pricing.
   - Example: Gold Image, 12 Nov, msg 1a1d153fc79ab7f5.

Generalises rule 8 of `override-2026-10-17-4over-scope.md` (4over only) to all US vendors.
Fold into `claude/agent-ops/standing-overrides.md` on the next board run.
