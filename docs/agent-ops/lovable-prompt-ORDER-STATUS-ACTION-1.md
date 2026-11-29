ORDER-STATUS-ACTION-1 (one job): let agents change an order's status through the Ops Bus

Why (Austin, 1 Nov 2026): "why cant agents change order status, they should be able to I think". Today the Ops Bus (`agent_commands`) has no status action, and agents' direct SQL writes to `orders` are blocked on our side, so agents can only ask Francis. Example: PP-2026-0589 (fully refunded $485 on 29 Sep) still shows "proofing".

Do:
1. New Ops Bus action `order.set_status` with payload {actor, status, reason, (optional) tracking}. The worker updates `orders.status` through the same server path staff use, so the existing triggers (`orders_rules26_status_guard`, 50/50 ship gate, `orders_log_status_change`) still apply and the change is logged with the agent as actor.
2. Policy (decision in policy_result, like other actions):
   - allow: moves along the normal flow (proofing → awaiting_approval → approved/production → shipped/partially_shipped → delivered), on_hold ↔ previous, delivered_issue when a customer reports a problem.
   - allow `cancelled` only when the order is fully refunded (sum of refunds ≥ amount paid) or payload.approved_by = Austin's user id; else pending_approval (Needs you).
   - shipped/partially_shipped needs a tracking number (payload or already on the order).
   - never: reopening cancelled/refunded orders, or any money field. pending_approval for anything not listed.
   - reason is required and goes into an internal order note automatically.
3. Idempotent on idempotency_key; dry_run supported like other actions.
4. Then run it once: PP-2026-0589 → cancelled, reason "Fully refunded 29 Sep (re_3U6v4VCaJKTmQmTU0tz67Dsz), client's business changed", actor cowork (Austin chat). Report the result.

Run the full build and fix until it passes. Build only; migrations in the 06:00–12:00 UTC window; Austin publishes.
