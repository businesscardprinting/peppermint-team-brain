-- Orders Autopilot GATE (STEP 0). Austin 2026-10-05: tokens are for judgment, code is for repetition.
-- Read-only. FULL RUN if any *_events / new_* count > 0, OR clock_due = true, OR safety_due = true. Otherwise: log a skip row and stop.
-- Markers come from the last agent_runs row with data->>'gate' = 'full' (s = started_at, f = finished_at).
-- Messages between s and f count only when not sent under Austin's id (the autopilot posts as Austin); anything after f counts.
-- clock_due relies on every FULL run writing data.next_clock_at = the earliest upcoming clock (nudge, 72 h line, Aurora deadline,
-- a proof still to build...). Missing next_clock_at = clock_due true (safe default).
-- 2026-10-06 run 86: + new_legacy_msgs. The standing override (2026-10-06 ~03:15 "no paid order goes quiet") puts EVERY paid,
-- unshipped order in scope, but this gate only watched orders created >= Oct 1, so customer replies on legacy orders
-- (0638 Ella, 0645 Holly approval, 0661 Brittany on 6 Oct) never woke a run. Counts customer-visible, non-staff messages only
-- (system stall/owner notes are internal and don't count).
-- 2026-10-12 run 195: inside the s..f window, internal sender-less robot echoes of our own sends (source text_check / file_clinic,
-- fired by proof.upload) no longer count. Run 195 woke FULL on exactly three of those (0784 text check timeout, 0784 file clinic,
-- 0792 text check) with nothing to do. Anything after f still counts, whatever its source.
-- 2026-10-12 run 196: legacy now includes reprints (is_reprint) even with payment_date null ($0 reprints have none).
-- Misha @ Luminar's GO on RPP-2026-0537 (00:36 UTC, source 'collaborator') woke nothing; run 196 only found it via the info@ sweep.
-- Tested against the run 195 marker: new_legacy_msgs 0 → 1.
-- 2026-10-12 run 212: legacy now also includes SHIPPED orders created in the last 120 days. Three customer messages on shipped
-- orders sat unseen: Megan PP-2026-0624 (quality case, Sun 21:06 UTC, ~22 h), Andrew "1 approved" on old PP-2026-0228 (meant for
-- RPP-2026-0228), Ella PP-2026-0638 (URL typo on delivered cards). Tested against the run 211 marker: new_legacy_msgs 0 → 2.
-- 2026-10-13 run 222: + new_sms. Google Voice texts land in support_tickets (triage_class 'sms'), never in order_messages.
-- Andre @ Curtiss PP-2026-0781 texted 5x on 12 Oct 18:54-19:56 UTC (proof v5 feedback) and nobody saw it for ~10 h.
-- Counts SMS tickets of customers with a live order (scope or legacy, by linked_order_id or user_id) whose last customer text is
-- after the marker start. Our GV replies (sent by email) don't set last_staff_message_at, so compare against the marker only.
-- Tested 13 Oct against a 12 Oct 18:00 marker: 3 tickets (0781 Andre, 0794 Andy Z box RFQ, 0797 Daniel Munzing).
-- 2026-10-14 run 247: + new_vendor_msgs. Vendors (Hank) also write in the vendor portal (production_messages), and Hank stopped
-- answering email on 13 Oct. Three portal notes on 14 Oct 01:57-02:35 UTC (0597 RUSH "red foil diamond positioned lower",
-- 0726 "new file same as old", 0739 "No PRF") woke nothing and runs 244-246 reported "Hank silent" for ~6 h.
-- Counts non-staff production_messages on live orders after the marker start. Tested against the 01:55 run-243 marker: 3.
-- 2026-10-20 run 276: new_files now counts customer uploads after the marker START (not finish), excluding uploads under
-- Austin's id. Michael @ Yeoman PP-2026-0865 uploaded 2 PNGs at 19 Oct 22:34 UTC, inside run 274's s..f window, 3 min after
-- run 274 asked for them; run 275 never saw them and proof v1 sat ~13 h. Tested against the run 274 marker: new_files 0 → 2.
with lf as (select started_at s, finished_at f, data from agent_runs
  where agent_name='orders-autopilot' and data->>'gate'='full' order by started_at desc limit 1),
mk as (select coalesce((select s from lf), now()-interval '2 hours') s,
              coalesce((select f from lf), now()-interval '2 hours') f,
              (select (data->>'next_clock_at')::timestamptz from lf) next_clock),
scope as (select o.id from orders o where o.payment_date is not null and o.created_at >= '2026-10-01'
  and o.deleted_at is null and o.archived_at is null and coalesce(o.safety_gates_exempt,false)=false
  and (o.status in ('awaiting_approval','proofing','revision_requested','production') or o.updated_at > now()-interval '3 days')),
legacy as (select o.id from orders o where (o.payment_date is not null or coalesce(o.is_reprint,false))
  and o.deleted_at is null and o.archived_at is null
  and o.id not in (select id from scope)
  and (coalesce(o.status,'') not in ('shipped','delivered','completed','cancelled','refunded')
       or (o.status = 'shipped' and o.created_at > now() - interval '120 days'))),
live as (select id from scope union select id from legacy)
select (select s from mk) marker_start, (select f from mk) marker_finish, (select next_clock from mk) next_clock_at,
  (select count(*) from order_messages m, mk where m.order_id in (select id from scope)
     and (m.created_at > mk.f or (m.created_at > mk.s and m.sender_id is distinct from '1577f4c6-99f0-48e0-8e20-91d52406a2da'
          and not (m.is_internal and m.sender_id is null and coalesce(m.source,'') in ('text_check','file_clinic'))))) new_msgs,
  (select count(*) from order_messages m, mk where m.order_id in (select id from legacy) and not m.is_internal
     and m.created_at > mk.s and m.sender_id is distinct from '1577f4c6-99f0-48e0-8e20-91d52406a2da'
     and (m.sender_id is null or not exists (select 1 from user_roles r where r.user_id = m.sender_id
          and r.role in ('admin','order_processor','designer','owner')))) new_legacy_msgs,
  (select count(*) from support_tickets t, mk where t.triage_class = 'sms' and t.deleted_at is null
     and t.last_customer_message_at > mk.s
     and (t.linked_order_id in (select id from live)
          or t.user_id in (select o.user_id from orders o where o.id in (select id from live)))) new_sms,
  (select count(*) from production_messages pm, mk where pm.order_id in (select id from live)
     and pm.created_at > mk.s and pm.sender_id is distinct from '1577f4c6-99f0-48e0-8e20-91d52406a2da'
     and (pm.sender_id is null or not exists (select 1 from user_roles r where r.user_id = pm.sender_id
          and r.role in ('admin','order_processor','designer','owner')))) new_vendor_msgs,
  (select count(*) from orders o, mk where o.payment_date > mk.s and o.created_at >= '2026-10-01' and o.deleted_at is null) new_paid,
  (select count(*) from proofs p, mk where p.order_id in (select id from scope) and (p.created_at > mk.f or p.approved_at > mk.s)) proof_events,
  (select count(*) from production_packages k, mk where k.order_id in (select id from scope) and greatest(k.created_at, k.updated_at, k.published_at) > mk.f) package_events,
  (select count(*) from order_item_vendor_assignments a, mk where a.order_id in (select id from scope) and greatest(a.created_at, a.acknowledged_at) > mk.f) vendor_events,
  (select count(*) from order_source_files sf, mk where sf.order_id in (select id from scope)
     and (sf.created_at > mk.f or (sf.created_at > mk.s and sf.uploaded_by is distinct from '1577f4c6-99f0-48e0-8e20-91d52406a2da'))) new_files,
  (select count(*) from agent_todo t, mk where t.agent_name='orders-autopilot' and t.created_at > mk.s) new_todo,
  coalesce((select next_clock from mk) <= now() + interval '60 minutes', true) clock_due,
  coalesce((select s from lf) < now() - interval '6 hours', true) safety_due;
