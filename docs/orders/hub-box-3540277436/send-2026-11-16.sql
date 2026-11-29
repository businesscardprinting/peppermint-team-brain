-- Hub box DHL 3540277436: one personal update per order (Austin, 16 Nov). Run via Lovable query_database, project 29d6005c-819c-4a6e-8805-422ccd239572.
-- Ryan (0839) and Ken (0648) already messaged 16 Nov; excluded. Customer-hours guard: run at/after 17:05 UTC.
insert into agent_commands (agent_name, acting_user_id, order_id, action, payload, idempotency_key)
select 'cowork-austin','1577f4c6-99f0-48e0-8e20-91d52406a2da', o.id, 'order.post_message',
 jsonb_build_object('actor','cowork-austin','internal',false,'message',
  '<p>' || v.greet || ', an update on your order.</p>'
  || '<p>Your order is finished. It left production in a box with a dozen other customers'' orders, headed to our shipping department, and that box has been misplaced in transit. We''re working with the shipping provider to find it right now.</p>'
  || '<p>The moment it''s back with us, your order goes straight out and the tracking number goes up here. We''re sorry for the wait, and we''ll update you as soon as we know more.</p>'
  || '<p>The Peppermint Team</p>'),
 'cowork-austin-hubbox-' || o.order_number || '-20261116'
from (values
 ('PP-2026-0646','Hi Laura'),('PP-2026-0671','Hi Derek'),('PP-2026-0720','Hi Elizabeth'),
 ('PP-2026-0832','Hi Stephanie'),('PP-2026-0838','Hi Stephanie'),('PP-2026-0879','Hi John'),
 ('PP-2026-0886','Hi there'),('PP-2026-0894','Hi Jason'),('PP-2026-0901','Hi Dora'),
 ('PP-2026-0905','Hi Edwin'),('PP-2026-0909','Hi Edward')
) v(order_number, greet)
join orders o on o.order_number = v.order_number
returning id, order_id;
-- Then check: select o.order_number, c.status, c.error from agent_commands c join orders o on o.id=c.order_id where c.idempotency_key like 'cowork-austin-hubbox-%-20261116';
