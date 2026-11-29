# EU sample kits → Bailey (Lisbon) · 00-status

Started 5 Nov 2026 (Cowork, Austin: "European sample pack order just came in; Bailey fulfills, not the US"). Rule: `claude/agent-ops/override-2026-11-05-eu-sample-kits-ship-from-bailey.md`.

## Shipped (5 Nov, ~07:40 UTC)
- **PP-2026-1020** Dirk Niemtschke, Schönfelder Straße 15a, 01099 Dresden, DE ([phone removed]). Studio Sample Kit, paid €9.81 at 07:30 UTC. Not yet on Handy's sheet.
- **PP-2026-0916** Jana Michel, Echo Agentur/FE Agentur, Zürichstrasse 131, 8600 Dübendorf, CH. Comped kit from 26 Oct, never shipped (the 27 Oct board said "Bailey ships from Lisbon"; nothing happened). **Was pushed to Handy's Sample Kits tab at 05:36 UTC today** (hub_sheet_rows ba2d3f97), Handy hadn't acted as of 07:45.
- Both orders: `fulfillment_origin='de_eu'`, `hub_note` set; `order_in_handy_pipeline` now false for both.
- Bailey ops_tasks: a48510ef (1020), ecde7c24 (0916), due 6 Nov 07:40 UTC. Admin bell notifications created.
- Email to Bailey (baileykingdesign@gmail.com) from Gmail, msg `1a1aaa74e648c1b1`: both addresses, order links, ship + post tracking + mark shipped, customs note for CH, asks her to flag low kit stock.
- EU-KIT-ROUTE-1 sent to Lovable (`umsg_01m6najd58fp5akb2r7xtb0v92`, build only).

## Blocked / pending
- **Bailey's phone push was dropped** ("quiet hours", 07:40 Lisbon, she starts 09:00). Quiet-hours pushes are discarded, not deferred: fixed in EU-KIT-ROUTE-1 §3. A one-off pg_cron re-fire at 09:05 was refused by the session safety check; she'll still see the bell, My tasks and the email.
- **Handy skip note for 0916** (email to nichole@handybindery.com) refused by the session safety check. Austin or Francis to tell Handy: "Don't ship PP-2026-0916, it ships from our EU office." Low risk if missed (~$30 duplicate kit).
- Bailey's kit stock in Lisbon unknown. Asked in her email.
- VAT question (does Lisbon-shipped kit fit `de_eu` for `_vat_berlin_orders`?) asked of Lovable in the build; don't change until answered.

## Interim SQL (until the build is published)
```sql
update orders set fulfillment_origin='de_eu', hub_note='EU sample kit: ships from Bailey (Lisbon), NOT Handy.' where order_number='PP-…';
insert into ops_tasks (assignee_user_id, created_by_agent, title, why, context_type, context_id, context_number, due_at, priority, source)
values ('96ce2722-1875-4448-a48d-99d632495b2c','cowork','Ship EU sample kit PP-… (name, city)','<address + phone>; post tracking and mark shipped','order','<order id>','PP-…', now()+interval '1 day', 1, 'manual');
```

## Next
1. Read the EU-KIT-ROUTE-1 reply; Austin publishes.
2. Check both orders show tracking by Fri 6 Nov; if not, nudge Bailey.
3. After publish, run one test (DE address comped kit) and confirm routing + push at work start.
