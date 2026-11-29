-- Quote Autopilot GATE (STEP 0). Austin 2026-10-05: tokens are for judgment, code is for repetition.
-- Read-only. FULL RUN if any count below > 0, OR safety_due = true. Otherwise: log a skip row and stop.
-- 2026-10-14 (Cowork, Austin: "the first one can be Opus, the rest can be Sonnet"): follow-ups #1–#4 and every customer reply on a
--   quote whose first quote already went out (quoted_at is not null) belong to the Quote Closer (Sonnet, its own gate
--   claude/agent-ops/gates/quote-closer-gate.sql). This gate no longer runs due_followups.sql and no longer counts follow-ups due.
--   open_replies and foreign_sender_replies only count quotes with quoted_at null (intake / first quote). The Closer hands
--   requotes, new renders and new specs back to the Autopilot through agent_inbox_notes (to_agent 'quote-autopilot'): new
--   closer_handoffs count. Rollback: restore the 2026-10-13 text (Drive archive / brain repo) and re-add follow-ups to the prompt.
-- Marker = started_at of the last agent_runs row with data->>'gate' = 'full'. Skip rows never move it.
-- The CTEs mirror the playbook queries (section 1, 1b, v2.5 D, 11.1) and standing overrides (archive on payment, wrong-thread sweep).
-- If you change one of those queries in a playbook, change it here too.
-- 2026-10-06 (quote-autopilot, after QR-2026-1306): new_quotes skips quotes whose latest '🤖 Thread hold:' note is not a release.
--   A full run must ALSO re-check holds on every thread right before each write (options, notes, sends), not only at claim time.
-- 2026-10-10 (quote-autopilot, after QR-2026-1356): open_replies skips held threads the same way. A held thread is the holder's
--   to answer, and full runs skip it anyway; counting it forced a token-burning full run every hour (18:24 Oct 9 → 04:24 Oct 10)
--   with nothing to do. safety_due (6 h) still guarantees a periodic full look. Rollback: delete the hold line in open_replies.
-- 2026-10-11 (quote-autopilot, after QR-2026-1378): new stuck_new_claims count. A run died after writing its
--   '🤖 Quote autopilot: working on this' claim (08:26) and before sending or logging, so new_quotes hid the quote and the
--   09:24 run skipped it; it sat ~2.5 h unanswered. A claim older than 60 min on a status-new quote with no staff customer
--   message now forces a full run; the full run reclaims it (new claim note naming the stale one) and quotes it.
--   Rollback: delete the stuck_new_claims CTE and its select column.
-- 2026-10-11 16:40 UTC (quote-autopilot, after QR-2026-1367 + QR-2026-1255): new foreign_sender_replies count. Since ~9 Oct the
--   inbound email router files a reply from an address that differs from quote_requests.email as is_internal=true with
--   external_sender_kind='other'. A FULL run treats every row this CTE finds as a customer reply (section 1b): read it, confirm it's
--   the customer (signature, domain, quoted thread), answer it, and post an internal note containing `reply=<that message id>`, which
--   drops it from the count. If it's NOT the customer (vendor, spam), post `🤖 Autopilot reply: IGNORE foreign sender · reply=<id> · <why>`.
--   (Since 2026-10-14 only for quotes not yet quoted; the Closer's gate counts the rest.)
--   Durable fix asked of the router: command-center inbox 2026-10-11-foreign-sender-replies-hidden.md.
-- 2026-10-12 17:40 UTC (quote-autopilot, after Antwan @ Advon/Torch QR-2026-1336): new merged_dup_replies count. A customer reply
--   on a merged duplicate (closed) is invisible to open_replies, so a quiet-hour gate would skip it. Same SQL as the standing
--   sweep in agent_inbox_notes 8aaa8feb / claude/agent-ops/override-2026-10-12-merged-quotes-never-look-closed.md: a FULL run
--   moves the reply to the target quote, notes `↪ … · reply=<msg_id>` on the duplicate (drops it from the count), answers on the target
--   (if the target is already quoted, hand the answer to the Quote Closer with a 🤝 Handoff → quote-closer note instead).
--   Retire (delete the CTE and its column) once MERGE-SAFE-1 is published and resolve_live_quote_id moves replies itself.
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
  coalesce((select last_full from mk) < now() - interval '6 hours', true) as safety_due;
