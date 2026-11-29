-- Quote Follow-Up Engine: which follow-ups are due right now (read-only SELECT).
-- One row per quote that should get its next follow-up in THIS hourly run.
-- Updated 2026-10-03 evening (Austin: Estimating Department, holds loosened):
--   * follow-ups never stage (stage_above_cents is effectively off), any amount auto-sends;
--   * no quiet hours (standing override 2026-10-03), so in_window is always true.
-- Rows with action = 'send' go out now. 'stage' / 'wait_quiet_hours' should no longer appear;
-- if one does, treat it as 'send'.
with params as (
  select timestamptz '2026-09-30 00:00:00+00' as go_live,     -- only quotes quoted on/after this
         999999999::numeric                  as stage_above_cents -- effectively off: follow-ups never stage
),
staff as (
  select distinct user_id from user_roles
  where role in ('admin','order_processor','designer','owner')
),
us_state_tz(code, name, tz) as (values
  ('AL','ALABAMA','America/Chicago'),('AK','ALASKA','America/Anchorage'),('AZ','ARIZONA','America/Phoenix'),
  ('AR','ARKANSAS','America/Chicago'),('CA','CALIFORNIA','America/Los_Angeles'),('CO','COLORADO','America/Denver'),
  ('CT','CONNECTICUT','America/New_York'),('DE','DELAWARE','America/New_York'),('DC','DISTRICT OF COLUMBIA','America/New_York'),
  ('FL','FLORIDA','America/New_York'),('GA','GEORGIA','America/New_York'),('HI','HAWAII','Pacific/Honolulu'),
  ('ID','IDAHO','America/Boise'),('IL','ILLINOIS','America/Chicago'),('IN','INDIANA','America/Indiana/Indianapolis'),
  ('IA','IOWA','America/Chicago'),('KS','KANSAS','America/Chicago'),('KY','KENTUCKY','America/New_York'),
  ('LA','LOUISIANA','America/Chicago'),('ME','MAINE','America/New_York'),('MD','MARYLAND','America/New_York'),
  ('MA','MASSACHUSETTS','America/New_York'),('MI','MICHIGAN','America/Detroit'),('MN','MINNESOTA','America/Chicago'),
  ('MS','MISSISSIPPI','America/Chicago'),('MO','MISSOURI','America/Chicago'),('MT','MONTANA','America/Denver'),
  ('NE','NEBRASKA','America/Chicago'),('NV','NEVADA','America/Los_Angeles'),('NH','NEW HAMPSHIRE','America/New_York'),
  ('NJ','NEW JERSEY','America/New_York'),('NM','NEW MEXICO','America/Denver'),('NY','NEW YORK','America/New_York'),
  ('NC','NORTH CAROLINA','America/New_York'),('ND','NORTH DAKOTA','America/Chicago'),('OH','OHIO','America/New_York'),
  ('OK','OKLAHOMA','America/Chicago'),('OR','OREGON','America/Los_Angeles'),('PA','PENNSYLVANIA','America/New_York'),
  ('RI','RHODE ISLAND','America/New_York'),('SC','SOUTH CAROLINA','America/New_York'),('SD','SOUTH DAKOTA','America/Chicago'),
  ('TN','TENNESSEE','America/Chicago'),('TX','TEXAS','America/Chicago'),('UT','UTAH','America/Denver'),
  ('VT','VERMONT','America/New_York'),('VA','VIRGINIA','America/New_York'),('WA','WASHINGTON','America/Los_Angeles'),
  ('WV','WEST VIRGINIA','America/New_York'),('WI','WISCONSIN','America/Chicago'),('WY','WYOMING','America/Denver'),
  ('PR','PUERTO RICO','America/Puerto_Rico')
),
cand as (
  select q.id, q.quote_number, q.name, q.email, q.user_id, q.title, q.quantity, q.timeline,
         q.options, q.quoted_amount, q.quoted_at, q.quote_origin
  from quote_requests q, params p
  where q.status = 'quoted'
    and q.deleted_at is null and q.archived_at is null
    and coalesce(q.intent, 'proposal') = 'proposal'
    and coalesce(q.quote_origin, '') <> 'invoice'
    and q.quoted_at >= p.go_live
    and q.quoted_at <= now() - interval '11 hours'
    and q.email not ilike '%printpeppermint%'
),
fu as (  -- the engine's own internal notes, per quote
  select m.quote_id,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #1 sent%') as s1,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #2 sent%') as s2,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #3 sent%') as s3,
    max(m.created_at) filter (where m.message like '🤖 Follow-up #4 sent%') as s4,
    max(m.created_at) filter (where m.message ~ '^🤖 Follow-up #[1-4] claim') as last_claim,
    max(m.created_at) filter (where m.message ~ '^🤖 Follow-up #[1-4] STAGED') as last_staged,
    string_agg(substring(m.message from 'msg=([0-9a-f-]{36})'), ',')
      filter (where m.message ~ '^🤖 Follow-up #[1-4] sent') as bot_msg_ids,        -- our own customer messages
    string_agg(substring(m.message from 'msg=([0-9a-f-]{36})'), ',')
      filter (where m.message like '🤖 Follow-up: IGNORE%') as ignored_msg_ids,       -- out-of-office / bounce replies
    bool_or(m.message like '🤖 Follow-up: STOP%'
         or m.message like '🤖 Follow-up: RESOLVED%'
         or m.message like '🤖 Follow-up: nudge%') as manual_stop   -- 'nudge' = old Follow-up Drafter owns it
  from quote_messages m
  join cand c on c.id = m.quote_id
  where m.is_internal and m.message like '🤖 Follow-up%'
  group by m.quote_id
),
flags as (
  select c.*, fu.s1, fu.s2, fu.s3, fu.s4, fu.last_claim, fu.last_staged, fu.bot_msg_ids, fu.ignored_msg_ids, coalesce(fu.manual_stop, false) as manual_stop,
    -- STOP 1: customer wrote anything after the quote (portal, email reply, their AI agent, a CC collaborator)
    exists (select 1 from quote_messages m
            where m.quote_id = c.id and not m.is_internal and m.created_at > c.quoted_at
              and coalesce(m.source, '') <> 'system'
              and (m.sender_id is null or m.sender_id not in (select user_id from staff))
              and position(m.id::text in coalesce(fu.ignored_msg_ids, '')) = 0) as customer_replied,
    -- STOP 2: a human staff message after the quote (anything not registered as one of our follow-ups)
    exists (select 1 from quote_messages m
            where m.quote_id = c.id and not m.is_internal
              and m.created_at > c.quoted_at + interval '10 minutes'
              and m.sender_id in (select user_id from staff)
              and position(m.id::text in coalesce(fu.bot_msg_ids, '')) = 0) as staff_messaged,
    -- STOP 3: payment / checkout started (any non-cancelled order; pending_payment included)
    exists (select 1 from orders o where o.quote_id = c.id and coalesce(o.status, '') <> 'cancelled') as has_order,
    -- STOP 3b: the same customer ordered anything since this quote (another quote, a reorder, the shop)
    exists (select 1 from orders o
            where o.created_at > c.quoted_at and coalesce(o.status, '') <> 'cancelled'
              and ((c.user_id is not null and o.user_id = c.user_id)
                   or o.quote_id in (select q2.id from quote_requests q2 where lower(q2.email) = lower(c.email)))) as customer_ordered,
    -- STOP 3c: one sequence per customer. A newer quoted quote for the same email wins; this one goes quiet.
    exists (select 1 from quote_requests q2
            where lower(q2.email) = lower(c.email) and q2.id <> c.id and q2.deleted_at is null
              and q2.status = 'quoted' and q2.quoted_at > c.quoted_at) as has_newer_sibling,
    -- STOP 4: booked a call after the quote
    exists (select 1 from consultations k
            where lower(k.customer_email) = lower(c.email) and k.created_at > c.quoted_at
              and coalesce(k.status, '') <> 'cancelled') as booked_call,
    -- STOP 5: suppressed / unsubscribed address
    exists (select 1 from suppressed_emails s where lower(s.email) = lower(c.email)) as suppressed,
    -- STOP 6: the legacy send-reminders cron emailed this quote (it is dormant today; see rollout.md)
    exists (select 1 from quote_events e
            where e.quote_id = c.id and e.event_type = 'reminder_sent' and e.created_at > c.quoted_at) as legacy_reminder,
    -- customer's likely timezone (kept for the sent-note log line)
    coalesce(
      (select k.customer_timezone from consultations k
        where lower(k.customer_email) = lower(c.email) and k.customer_timezone is not null
        order by k.created_at desc limit 1),
      (select st.tz from addresses a
         join us_state_tz st on upper(trim(a.state)) in (st.code, st.name)
        where a.user_id = c.user_id and coalesce(a.is_return_address, false) = false
        order by a.is_default_shipping desc nulls last, a.updated_at desc limit 1)
    ) as tz
  from cand c
  left join fu on fu.quote_id = c.id
),
nxt as (
  select f.*,
    case when s1 is null then 1 when s2 is null then 2 when s3 is null then 3 when s4 is null then 4 end as next_n
  from flags f
),
due as (
  select n.*,
    case next_n
      when 1 then quoted_at + interval '12 hours'
      when 2 then greatest(quoted_at + interval '24 hours', s1 + interval '8 hours')
      when 3 then greatest(quoted_at + interval '84 hours', s2 + interval '36 hours')
      when 4 then s3 + interval '84 hours'
    end as due_at,
    true as in_window   -- no quiet hours (Austin, 2026-10-03)
  from nxt n
)
select id, quote_number, name, email, title, quote_origin, quoted_amount, quoted_at,
       next_n, due_at, coalesce(tz, 'unknown') as tz,
       to_char(now() at time zone coalesce(tz, 'America/New_York'), 'Dy HH24:MI') as local_now,
       case
         when not in_window then 'wait_quiet_hours'
         when quoted_amount > (select stage_above_cents from params) then 'stage'
         else 'send'
       end as action
from due
where next_n is not null
  and due_at <= now()
  -- never *start* a sequence late: if #1 hasn't gone out within 72 h of the quote, it belongs to the revival track
  and not (next_n = 1 and quoted_at < now() - interval '72 hours')
  and not (manual_stop or customer_replied or staff_messaged or has_order or customer_ordered or has_newer_sibling
           or booked_call or suppressed or legacy_reminder)
  -- in-flight claim from a parallel/crashed run: wait 90 min, then reconcile (section 11.4) before retrying
  and (last_claim is null or last_claim < now() - interval '90 minutes'
       or last_claim < coalesce(greatest(s1, s2, s3, s4), 'epoch'::timestamptz))
  -- an old staged draft is never re-staged; the lead sends it fresh (see standing overrides 2026-10-03 evening)
  and (last_staged is null or last_staged < coalesce(greatest(s1, s2, s3, s4), 'epoch'::timestamptz))
order by due_at;
