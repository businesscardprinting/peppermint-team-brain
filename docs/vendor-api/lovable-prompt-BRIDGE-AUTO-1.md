BRIDGE-AUTO-1 · let agents send a paid, proof-approved order to 4over without a human click (within caps). New job, not a follow-up. BUILD only, do not publish. Server code + a small additive migration if needed. No AI calls.

## Why (Austin, 24 Oct)
He wants the whole path agent-forward: customer quote → quote agent → payment → prepress proof → customer approval → print-ready package → **sent to 4over** → status → tracking → shipping notice, with no staff clicks. Today the vendor bridge (`src/lib/vendor-bridge/bridge.server.ts`) is only reachable from the admin panel (`bridge.functions.ts`, staff auth). `vendor_api_settings.auto_submit` exists but nothing reads it.

## Build
1. **Ops actions** in the agent command engine (`src/lib/ops/registry.server.ts` + `engine.server.ts`, the same path as `proof.upload` / `package.publish` via `agent_commands` → `/api/public/ops-worker`):
   - **`vendor_job.draft`** `{order_id, order_item_id?, recipe?}`: wraps `createDraft` (kind `order`, never `test`).
     - Without `recipe`, prefill from `vendor_product_map` by the item's product slug.
     - With `recipe` (`product_uuid, runsize_uuid, colorspec_uuid, turnaround_uuid, option_uuids, sets`), validate it with `productQuote` first (404 → refuse).
     - Ship-to from the order; ship-from = blind default.
     - Ship service: Ground (`03`) unless the order paid for an air upgrade (map it).
   - **`vendor_job.quote`**: wraps `quoteJob` (with ADDRESS-GUARD-1's `resolveShipTo` if that job has landed; otherwise current behaviour).
   - **`vendor_job.upload`**: wraps `uploadFiles`.
     - Map files from the order's latest **published** package to the vendor's required reasons (`requiredFileReasons`): front → `fr`, back → `bk`, masks by name.
     - Bleed from the vendor requirement, not hard-coded 0.125.
     - Refuse if any preflight is `fail`.
   - **`vendor_job.submit`**: wraps `submitJob` (`skip_conformation` stays true, so there's no 4over preview email to approve).
   - **`vendor_job.status`**: one status/tracking read for a job (reuse the poll's per-job function).
2. **Submit policy** (in the ops policy check; anything failing goes to Needs-you with the reason and a one-tap "Submit anyway" for the owner, never silently):
   - `vendor_api_settings.auto_submit = true`
   - order paid; not cancelled; `is_test` order allowed (it still prints for real when kind = order)
   - the latest proof is **customer-approved** (or staff `approve_on_behalf`)
   - the package is published from that approved proof
   - no preflight `fail`
   - the address is verified/corrected/bypassed (when ADDRESS-GUARD-1 exists)
   - a ship service is chosen
   - cost + ship + tax ≤ `per_job_cap_cents` and today's total ≤ `daily_spend_cap_cents`
   - the agent's submit counts as `submitted_by` = the bot user (add a bot/agent actor field if needed) and `submitter_user_ids` doesn't block agents when the policy passes
3. **Settings (additive, defaults safe):** add `auto_submit_max_job_cents int default 5000` (agents can't auto-submit above this even if the per-job cap is higher) and `auto_submit_products text[]` (empty = any mapped product). Keep `auto_submit` default false. We switch it on deliberately.
4. **Status → order:** on `submitted`, write a timeline entry and set the order stage to production (use the existing stage names). On shipped with tracking, the existing `markShipped` must:
   - insert `shipments`
   - call `notify-order-status`, so the customer gets the shipping email with UPS tracking
   - **not** skip it for `orders.is_test` (only `vendor_api_jobs.is_test` skips)
5. **Poll cadence:** keep cron 1799 (every 2 h). Add a one-off status read about 20 min after a submit (no new cron: schedule it via the existing jobs table or the next poll).
6. **Agent read helper:** extend `agent_order_context` (or add `agent_vendor_job_context`) so an agent sees the job, quote, preflight, status history and tracking for an order.
7. **Tests:**
   - each policy gate refuses with a clear reason
   - draft from map vs recipe
   - upload reason mapping (fr/bk)
   - submit happy path with a mocked vendor
   - shipped → shipments + notify call
   - an `orders.is_test` order still notifies
   - a `vendor_api_jobs.is_test` job does not

Run the automatic build check until clean. Reply with the commit, migration name, new action names + their payload schemas (an agent will call them), and a sample `agent_commands` row for each.
