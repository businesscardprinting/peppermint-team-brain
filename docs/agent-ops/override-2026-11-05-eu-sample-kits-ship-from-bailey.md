# Override 2026-11-05 · EU sample kits ship from Bailey, not Handy

Austin, 5 Nov 2026 (chat on PP-2026-1020): "Pretty much all our European sample packs will be fulfilled by her, or by me as a backup, but mostly by her. I don't have time." Mailing them from the US costs a fortune.

## Rule
1. Any sample kit (paid or comped) going to the EU, the UK, Ireland, Switzerland, Norway, Iceland, Liechtenstein, the European microstates or the Western Balkans ships from **Bailey in Lisbon**. Austin is backup only. Handy never ships these.
2. On the order: `fulfillment_origin = 'de_eu'` (takes it out of Handy's pipeline) + `hub_note` saying Bailey ships.
3. Bailey gets an `ops_tasks` row (bell + push + My tasks) and an email with the address and order link. Non-EU destinations (CH, GB, NO…) get a customs-form line.
4. Bailey posts the tracking and marks the order shipped on the admin order page; that sends the customer's tracking email.
5. Not shipped after 1 business day → reminder to Bailey; after 3 → Austin gets it in Needs you.
6. Kits only. Mixed orders (kit + real job) follow the normal production route.

## Until EU-KIT-ROUTE-1 is published
Any agent that sees a new kit order with a European address does steps 2–3 by SQL (template: `claude/orders/eu-sample-kits/00-status.md`). Check `hub_sheet_rows` too: if Handy's sheet already has the row, ask Austin or Francis to tell Handy to skip it (the agent email to Handy was refused by the session safety check on 5 Nov).

Code: EU-KIT-ROUTE-1 (`umsg_01m6najd58fp5akb2r7xtb0v92`). Board run: fold into standing-overrides.
