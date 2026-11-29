# Agent gate functions (DB, created by Cowork 14 Oct 2026)

Live in the Lovable DB. Mirror of the STEP 0 gates. Edit here AND in the DB together.

```sql
-- AGENT WAKE gates (Cowork, 2026-10-14). Read-only gate functions that mirror the Claude tasks' STEP 0 SQL
-- (claude/agent-ops/gates/*.sql and claude/quote-autopilot/due_followups.sql). One source of truth for both:
-- the Claude tasks call agent_gate('<lane>') in STEP 0, and the server-side waker fires the task only when needs_claude.
-- Rollback: drop function public.agent_gate(text), public.agent_gate_orders_autopilot(), public.agent_gate_quote_autopilot(),
--           public.agent_gate_quote_closer(), public.agent_gate_plate_room();

create or replace function public.agent_gate_orders_autopilot() returns jsonb
language sql stable set search_path = public as $gate$
select to_jsonb(g) from (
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
  (select count(*) from order_source_files sf, mk where sf.order_id in (select id from scope) and sf.created_at > mk.f) new_files,
  (select count(*) from agent_todo t, mk where t.agent_name='orders-autopilot' and t.created_at > mk.s) new_todo,
  coalesce((select next_clock from mk) <= now() + interval '60 minutes', true) clock_due,
  coalesce((select s from lf) < now() - interval '6 hours', true) safety_due
) g
$gate$;

create or replace function public.agent_gate_quote_autopilot() returns jsonb
language sql stable set search_path = public as $gate$
select to_jsonb(g) from (
with staff as (select distinct user_id from user_roles where role in ('admin','order_processor','designer','owner')),
mk as (select coalesce(
         (select max(started_at) from agent_runs where agent_name='quote-autopilot' and data->>'gate'='full'),
         (select max(started_at) from agent_runs where agent_name='quote-autopilot'),
         now() - interval '2 hours') as m,
       (select max(started_at) from agent_runs where agent_name='quote-autopilot' and data->>'gate'='full') as last_full),
new_quotes as (select count(*) n from quote_requests q
  where q.status='new' and q.deleted_at is null and q.archived_at is null and q.created_at > now()-interval '7 days'
    and q.email not ilike '%printpeppermint%' and coalesce(q.project_type,'')<>'invoice'
    and q.last_staff_message_at is null and q.quoted_at is null
    and coalesce(q.internal_notes,'') not ilike '%agent desk E2E test%'
    and not exists (select 1 from quote_messages m where m.quote_id=q.id and m.is_internal and m.message ilike '%Quote autopilot%')
    and coalesce((select h.message not like '🤖 Thread hold: released%' from quote_messages h where h.quote_id=q.id and h.is_internal
                  and h.message like '🤖 Thread hold:%' order by h.created_at desc limit 1), false) = false),
stuck_new_claims as (select count(*) n from quote_requests q
  where q.status='new' and q.deleted_at is null and q.archived_at is null and q.created_at > now()-interval '7 days'
    and q.email not ilike '%printpeppermint%' and coalesce(q.project_type,'')<>'invoice' and q.quoted_at is null
    and exists (select 1 from quote_messages m where m.quote_id=q.id and m.is_internal and m.message ilike '🤖 Quote autopilot: working%'
                and m.created_at < now()-interval '60 minutes')
    and not exists (select 1 from quote_messages m where m.quote_id=q.id and not m.is_internal and m.sender_id in (select user_id from staff))
    and coalesce((select h.message not like '🤖 Thread hold: released%' from quote_messages h where h.quote_id=q.id and h.is_internal
                  and h.message like '🤖 Thread hold:%' order by h.created_at desc limit 1), false) = false),
last_cust as (select m.quote_id, max(m.created_at) at from quote_messages m
  where not m.is_internal and coalesce(m.source,'')<>'system' and (m.sender_id is null or m.sender_id not in (select user_id from staff)) group by m.quote_id),
last_staff as (select m.quote_id, max(m.created_at) at from quote_messages m
  where not m.is_internal and m.sender_id in (select user_id from staff) group by m.quote_id),
handled as (select m.quote_id, max(m.created_at) at from quote_messages m
  where m.is_internal and (m.message like '🤖 Autopilot reply:%' or m.message like '🤖 Follow-up: RESOLVED%' or m.message like '🤖 Follow-up: IGNORE%' or m.message like '🤖 MAYDAY%') group by m.quote_id),
open_replies as (select count(*) n from quote_requests q join last_cust lc on lc.quote_id=q.id
  left join last_staff ls on ls.quote_id=q.id left join handled h on h.quote_id=q.id
  where q.deleted_at is null and q.archived_at is null and q.status not in ('closed','expired','cancelled')
    and q.quoted_at is null
    and q.email not ilike '%printpeppermint%' and lc.at > now()-interval '21 days'
    and (ls.at is null or ls.at < lc.at) and (h.at is null or h.at < lc.at) and lc.at < now()-interval '5 minutes'
    and coalesce((select h2.message not like '🤖 Thread hold: released%' from quote_messages h2 where h2.quote_id=q.id and h2.is_internal
                  and h2.message like '🤖 Thread hold:%' order by h2.created_at desc limit 1), false) = false),
foreign_sender_replies as (select count(*) n from quote_messages m join quote_requests q on q.id=m.quote_id
  where m.is_internal and m.sender_id is null and m.source='email' and m.external_sender_kind is not null
    and m.created_at > now()-interval '21 days' and q.deleted_at is null and q.quoted_at is null
    and not exists (select 1 from quote_messages h where h.quote_id=m.quote_id and h.is_internal and h.created_at > m.created_at
                    and h.message like '%'||m.id::text||'%')),
merged_dup_replies as (select count(*) n from quote_requests d join quote_requests t on t.id = d.merged_into_quote_id
  join quote_messages m on m.quote_id = d.id and not m.is_internal and coalesce(m.source,'') <> 'system'
    and (m.sender_id is null or m.sender_id not in (select user_id from staff)) and m.created_at > d.closed_at + interval '2 minutes'
  where d.deleted_at is null and m.created_at > '2026-10-12'
    and not exists (select 1 from quote_messages h where h.quote_id = d.id and h.is_internal and h.message like '%' || m.id::text || '%')),
wrong_thread as (select count(*) n from quote_requests q
  join orders o on o.quote_id=q.id and o.payment_date is not null and coalesce(o.status,'')<>'cancelled'
  join quote_messages m on m.quote_id=q.id and not m.is_internal and coalesce(m.source,'')<>'system'
    and (m.sender_id is null or m.sender_id not in (select user_id from staff)) and m.created_at > o.payment_date + interval '10 minutes'
  where q.deleted_at is null and m.created_at > '2026-10-04'
    and not exists (select 1 from quote_messages h where h.quote_id=q.id and h.is_internal and h.message like '%'||m.id::text||'%')),
archive_due as (select count(*) n from quote_requests q
  join orders o on o.quote_id=q.id and o.payment_date is not null and coalesce(o.status,'')<>'cancelled'
  where q.deleted_at is null and q.archived_at is null and o.created_at >= '2026-10-01'),
ik as (select m.quote_id,
    max(m.created_at) filter (where m.message like '🤖 Intake: nudge #1 sent%') n1,
    bool_or(m.message like '🤖 Intake: nudge #2 sent%' or m.message like '🤖 Intake: STOP%' or m.message like '🤖 Intake: RESOLVED%') done
  from quote_messages m where m.is_internal and (m.message like '🤖 Intake:%' or m.message ilike '%clarifying reply SENT%') group by m.quote_id),
intake_due as (select count(*) n from quote_requests q join ik on ik.quote_id=q.id join last_staff ls on ls.quote_id=q.id
  left join last_cust lc on lc.quote_id=q.id
  where q.status='new' and q.deleted_at is null and q.archived_at is null and not ik.done
    and (lc.at is null or lc.at < ls.at)
    and not exists (select 1 from orders o where o.quote_id=q.id and coalesce(o.status,'')<>'cancelled')
    and ls.at > now()-interval '14 days'
    and (case when ik.n1 is null then ls.at + interval '24 hours' else ls.at + interval '48 hours' end) <= now()),
closer_handoffs as (select count(*) n from agent_inbox_notes i, mk where i.to_agent='quote-autopilot' and i.read_at is null and i.created_at > mk.m - interval '1 hour'),
todo as (select count(*) n from agent_todo t, mk where t.agent_name='quote-autopilot' and t.created_at > mk.m),
vendor as (select count(*) n from vendor_quote_requests v, mk where greatest(v.vendor_responded_at, v.cost_entered_at) > mk.m)
select (select m from mk) as marker, (select last_full from mk) as last_full,
  (select n from new_quotes) new_quotes, (select n from stuck_new_claims) stuck_new_claims, (select n from open_replies) open_replies,
  (select n from foreign_sender_replies) foreign_sender_replies, (select n from merged_dup_replies) merged_dup_replies,
  (select n from wrong_thread) wrong_thread,
  (select n from archive_due) archive_due, (select n from intake_due) intake_due,
  (select n from closer_handoffs) closer_handoffs,
  (select n from todo) new_todo, (select n from vendor) vendor_answers,
  coalesce((select last_full from mk) < now() - interval '6 hours', true) as safety_due
) g
$gate$;
create or replace function public.agent_due_followups_count() returns integer
language sql stable set search_path = public as $gate$
select count(*)::int from (
with params as (
  select timestamptz '2026-09-30 00:00:00+00' as go_live, 999999999::numeric as stage_above_cents
),
staff as (select distinct user_id from user_roles where role in ('admin','order_processor','designer','owner')),
cand as (
  select q.id, q.email, q.user_id, q.quoted_amount, q.quoted_at
  from quote_requests q, params p
  where q.status = 'quoted' and q.deleted_at is null and q.archived_at is null
    and coalesce(q.intent, 'proposal') = 'proposal' and coalesce(q.quote_origin, '') <> 'invoice'
    and q.quoted_at >= p.go_live and q.quoted_at <= now() - interval '11 hours'
    and q.email not ilike '%printpeppermint%'
),
fu as (
  select m.quote_id,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #1 sent%') as s1,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #2 sent%') as s2,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #3 sent%') as s3,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #4 sent%') as s4,
    max(m.created_at) filter (where m.message ~ '^🤖 Follow-up #[1-4] claim') as last_claim,
    max(m.created_at) filter (where m.message ~ '^🤖 Follow-up #[1-4] STAGED') as last_staged,
    string_agg(substring(m.message from 'msg=([0-9a-f-]{36})'), ',') filter (where m.message ~ '^🤖 Follow-up #[1-4] sent') as bot_msg_ids,
    string_agg(substring(m.message from 'msg=([0-9a-f-]{36})'), ',') filter (where m.message like '🤖 Follow-up: IGNORE%') as ignored_msg_ids,
    bool_or(m.message like '🤖 Follow-up: STOP%' or m.message like '🤖 Follow-up: RESOLVED%' or m.message like '🤖 Follow-up: nudge%') as manual_stop
  from quote_messages m join cand c on c.id = m.quote_id
  where m.is_internal and m.message like '🤖 Follow-up%'
  group by m.quote_id
),
flags as (
  select c.*, fu.s1, fu.s2, fu.s3, fu.s4, fu.last_claim, fu.last_staged, coalesce(fu.manual_stop, false) as manual_stop,
    exists (select 1 from quote_messages m where m.quote_id = c.id and not m.is_internal and m.created_at > c.quoted_at
              and coalesce(m.source, '') <> 'system' and (m.sender_id is null or m.sender_id not in (select user_id from staff))
              and position(m.id::text in coalesce(fu.ignored_msg_ids, '')) = 0) as customer_replied,
    exists (select 1 from quote_messages m where m.quote_id = c.id and not m.is_internal
              and m.created_at > c.quoted_at + interval '10 minutes' and m.sender_id in (select user_id from staff)
              and position(m.id::text in coalesce(fu.bot_msg_ids, '')) = 0) as staff_messaged,
    exists (select 1 from orders o where o.quote_id = c.id and coalesce(o.status, '') <> 'cancelled') as has_order,
    exists (select 1 from orders o where o.created_at > c.quoted_at and coalesce(o.status, '') <> 'cancelled'
              and ((c.user_id is not null and o.user_id = c.user_id)
                   or o.quote_id in (select q2.id from quote_requests q2 where lower(q2.email) = lower(c.email)))) as customer_ordered,
    exists (select 1 from quote_requests q2 where lower(q2.email) = lower(c.email) and q2.id <> c.id and q2.deleted_at is null
              and q2.status = 'quoted' and q2.quoted_at > c.quoted_at) as has_newer_sibling,
    exists (select 1 from consultations k where lower(k.customer_email) = lower(c.email) and k.created_at > c.quoted_at
              and coalesce(k.status, '') <> 'cancelled') as booked_call,
    exists (select 1 from suppressed_emails s where lower(s.email) = lower(c.email)) as suppressed,
    exists (select 1 from quote_events e where e.quote_id = c.id and e.event_type = 'reminder_sent' and e.created_at > c.quoted_at) as legacy_reminder
  from cand c left join fu on fu.quote_id = c.id
),
nxt as (select f.*, case when s1 is null then 1 when s2 is null then 2 when s3 is null then 3 when s4 is null then 4 end as next_n from flags f),
due as (
  select n.*, case next_n
      when 1 then quoted_at + interval '12 hours'
      when 2 then greatest(quoted_at + interval '24 hours', s1 + interval '8 hours')
      when 3 then greatest(quoted_at + interval '84 hours', s2 + interval '36 hours')
      when 4 then s3 + interval '84 hours' end as due_at
  from nxt n
)
select id from due
where next_n is not null and due_at <= now()
  and not (next_n = 1 and quoted_at < now() - interval '72 hours')
  and not (manual_stop or customer_replied or staff_messaged or has_order or customer_ordered or has_newer_sibling
           or booked_call or suppressed or legacy_reminder)
  and (last_claim is null or last_claim < now() - interval '90 minutes' or last_claim < coalesce(greatest(s1, s2, s3, s4), 'epoch'::timestamptz))
  and (last_staged is null or last_staged < coalesce(greatest(s1, s2, s3, s4), 'epoch'::timestamptz))
) x
$gate$;

create or replace function public.agent_gate_quote_closer() returns jsonb
language sql stable set search_path = public as $gate$
select to_jsonb(g) || jsonb_build_object('followups_due', public.agent_due_followups_count()) from (
with staff as (select distinct user_id from user_roles where role in ('admin','order_processor','designer','owner')),
mk as (select coalesce(
         (select max(started_at) from agent_runs where agent_name='quote-closer' and data->>'gate'='full'),
         now() - interval '6 hours') as m,
       (select max(started_at) from agent_runs where agent_name='quote-closer' and data->>'gate'='full') as last_full),
scope as (select q.id from quote_requests q
  where q.deleted_at is null and q.archived_at is null and q.merged_into_quote_id is null
    and q.quoted_at is not null and q.status not in ('closed','expired','cancelled','converted','declined')
    and q.email not ilike '%printpeppermint%'
    and not exists (select 1 from orders o where o.quote_id=q.id and o.payment_date is not null and coalesce(o.status,'')<>'cancelled')),
last_cust as (select m.quote_id, max(m.created_at) at from quote_messages m join scope s on s.id=m.quote_id
  where not m.is_internal and coalesce(m.source,'')<>'system' and (m.sender_id is null or m.sender_id not in (select user_id from staff)) group by m.quote_id),
last_staff as (select m.quote_id, max(m.created_at) at from quote_messages m join scope s on s.id=m.quote_id
  where not m.is_internal and m.sender_id in (select user_id from staff) group by m.quote_id),
handled as (select m.quote_id, max(m.created_at) at from quote_messages m join scope s on s.id=m.quote_id
  where m.is_internal and (m.message like '🤖 Autopilot reply:%' or m.message like '🤖 Closer reply%' or m.message like '🤖 Follow-up: RESOLVED%'
     or m.message like '🤖 Follow-up: IGNORE%' or m.message like '🤖 MAYDAY%' or m.message like '🤝 Handoff → quote-autopilot%') group by m.quote_id),
open_replies as (select count(*) n from last_cust lc
  left join last_staff ls on ls.quote_id=lc.quote_id left join handled h on h.quote_id=lc.quote_id
  where lc.at > now()-interval '21 days' and lc.at < now()-interval '5 minutes'
    and (ls.at is null or ls.at < lc.at) and (h.at is null or h.at < lc.at)
    and coalesce((select h2.message not like '🤖 Thread hold: released%' and h2.message not like '🤖 Thread hold: quote-closer%'
                   from quote_messages h2 where h2.quote_id=lc.quote_id and h2.is_internal and h2.message like '🤖 Thread hold:%'
                   order by h2.created_at desc limit 1), false) = false),
foreign_sender_replies as (select count(*) n from quote_messages m join scope s on s.id=m.quote_id
  where m.is_internal and m.sender_id is null and m.source='email' and m.external_sender_kind is not null
    and m.created_at > now()-interval '21 days'
    and not exists (select 1 from quote_messages h where h.quote_id=m.quote_id and h.is_internal and h.created_at > m.created_at
                    and h.message like '%'||m.id::text||'%')),
stuck_claims as (select count(*) n from quote_messages c
  where c.is_internal and c.message ~ '^🤖 Follow-up #[1-4] claim' and c.created_at < now()-interval '20 minutes' and c.created_at > now()-interval '7 days'
    and not exists (select 1 from quote_messages s where s.quote_id=c.quote_id and s.is_internal
      and s.message like '🤖 Follow-up #'||substring(c.message from '#([1-4])')||' sent%' and s.created_at > c.created_at)),
inbox as (select count(*) n from agent_inbox_notes i, mk where i.to_agent='quote-closer' and i.read_at is null and i.created_at > mk.m - interval '1 hour')
select (select m from mk) marker, (select last_full from mk) last_full,
  (select n from open_replies) open_replies, (select n from foreign_sender_replies) foreign_sender_replies,
  (select n from stuck_claims) stuck_claims, (select n from inbox) inbox,
  coalesce((select last_full from mk) < now() - interval '6 hours', true) as safety_due
) g
$gate$;

create or replace function public.agent_gate_plate_room() returns jsonb
language sql stable set search_path = public as $gate$
select jsonb_build_object('queued',
  (select count(*) from file_clinic_tickets where status='queued' and not coalesce(is_test,false)))
$gate$;

-- One entry point. needs_claude = the same rule the Claude task's STEP 0 uses today.
create or replace function public.agent_gate(p_lane text) returns jsonb
language plpgsql stable set search_path = public as $fn$
declare g jsonb; need boolean := false; k text;
begin
  if p_lane = 'orders-autopilot' then
    g := agent_gate_orders_autopilot();
    foreach k in array array['new_msgs','new_legacy_msgs','new_sms','new_vendor_msgs','new_paid','proof_events','package_events','vendor_events','new_files','new_todo'] loop
      need := need or coalesce((g->>k)::int,0) > 0;
    end loop;
    need := need or coalesce((g->>'clock_due')::boolean,true) or coalesce((g->>'safety_due')::boolean,true);
  elsif p_lane = 'quote-autopilot' then
    g := agent_gate_quote_autopilot();
    foreach k in array array['new_quotes','stuck_new_claims','open_replies','foreign_sender_replies','merged_dup_replies','wrong_thread','archive_due','intake_due','closer_handoffs','new_todo','vendor_answers'] loop
      need := need or coalesce((g->>k)::int,0) > 0;
    end loop;
    need := need or coalesce((g->>'safety_due')::boolean,true);
  elsif p_lane = 'quote-closer' then
    g := agent_gate_quote_closer();
    foreach k in array array['open_replies','foreign_sender_replies','stuck_claims','inbox','followups_due'] loop
      need := need or coalesce((g->>k)::int,0) > 0;
    end loop;
    need := need or coalesce((g->>'safety_due')::boolean,true);
  elsif p_lane = 'plate-room' then
    g := agent_gate_plate_room();
    need := coalesce((g->>'queued')::int,0) > 0;
  else
    return jsonb_build_object('lane', p_lane, 'error', 'unknown lane', 'needs_claude', true);
  end if;
  return g || jsonb_build_object('lane', p_lane, 'needs_claude', need, 'checked_at', now());
exception when others then
  return jsonb_build_object('lane', p_lane, 'error', sqlerrm, 'needs_claude', true, 'checked_at', now());
end
$fn$;

revoke all on function public.agent_gate(text), public.agent_gate_orders_autopilot(), public.agent_gate_quote_autopilot(),
  public.agent_gate_quote_closer(), public.agent_gate_plate_room(), public.agent_due_followups_count() from public, anon, authenticated;
```
