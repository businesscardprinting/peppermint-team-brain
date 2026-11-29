# Standing override, 7 Oct 2026: adding a person = access grant AND CC row

**Source:** Austin (Cowork), after PP-2026-0770. Max asked on 6 Oct to add Grayson to the order emails; the Orders Autopilot ran `mint_access_grant` only, told Max "done", and Grayson received nothing for 27 h until Max texted again.

**Rule (all agents, all lanes):**
1. When a customer asks to loop someone in (client, boss, accounts), do BOTH: mint/reuse the collaborator grant AND insert `object_cc_contacts` (object_type, object_id, email, name, added_by='admin', added_by_user_id=Austin `1577f4c6-…`). If they want that person on everything, also insert `customer_default_ccs`.
2. Only tell the customer "done" after `email_send_log` shows a `access-grant-copy` (or welcome) email **sent** to the new person. Send a short catch-up on the thread so the new person isn't starting cold.
3. If the address isn't in the thread, check the customer's emails (raw_html mailto), signatures and the art files (business-card backs carry contact lines) before asking. Ask the customer once only if it's nowhere.
4. Once CC-1 ships, use `add_object_person(...)` instead; it does all of the above in one call.

**Customer-facing direction (Austin):** customers should be able to loop in decision makers themselves on quote requests, quotes, orders and Studio concepts. Lovable job CC-1 (sent 7 Oct, build only).
