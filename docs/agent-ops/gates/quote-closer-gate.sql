-- Quote Closer GATE (STEP 0). Austin 2026-10-14: follow-ups and every reply after the first quote run on Sonnet (Quote Closer);
-- the first quote, requotes and new renders stay on Opus (Quote Autopilot). Read-only.
-- 2026-10-15 (Austin: Closer runs twice a day, 13:09 + 21:09 UTC): safety_due widened from 6 h to 20 h.
-- Run this, then run claude/quote-autopilot/due_followups.sql verbatim (count rows with action in ('send','stage')),
-- then one Gmail search (see the task prompt). FULL RUN if any count below > 0, OR follow-ups due > 0, OR a matching Gmail reply,
-- OR safety_due. Otherwise log a skip row and stop.
-- Scope = quotes whose first quote went out (quoted_at is not null). Quotes with quoted_at null belong to the Quote Autopilot.
-- A reply the Closer hands off (note '🤝 Handoff → quote-autopilot … reply=<id>') drops out here and wakes the Autopilot via its inbox.
-- Rollback: disable the Quote Closer task and restore the 2026-10-13 versions of quote-autopilot-gate.sql and the Autopilot prompt.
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
  coalesce((select last_full from mk) < now() - interval '20 hours', true) as safety_due;
