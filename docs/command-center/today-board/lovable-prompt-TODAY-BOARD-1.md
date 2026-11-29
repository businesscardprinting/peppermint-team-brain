# TODAY-BOARD-1 · The Today page: one daily, tickable checklist for the whole team

BUILD only. Do not publish (Austin publishes). One migration is expected (new tables, functions, two pg_cron jobs). No AI calls, no edge-function AI, no emails in this job.

## Why (Austin, 30 Oct–1 Nov 2026)
"I love the visual. It also helps with efficiency when it's really styled well and colored well." / "Build it into the TODAY page in Lovable and make the boxes tickable, preserve this look and format 1:1 within our design system: same organization and function and a clear color scheme." / "We want our high-profile clients and large projects to take top priority over small orders and less sizeable customers." / The team has no Claude accounts, so this page in our admin is where they tick things off, and a supervisor who replaces Austin uses it to keep tabs on everyone.

The attached `today-reference.html` and the five screenshots are the approved prototype (built in Claude on 30 Oct). Match its organization, hierarchy, colours and behaviour. Use our admin's components, tokens, fonts and dark mode; where our system lacks something the prototype has (lane colours, priority pills, serif date title), add it as admin tokens.

It must be solid by Monday 2 Nov morning: Francis's Monday starts Sunday 21:00 UTC.

## Part 1 · Data

### `today_board_days`
`board_date date primary key`, `built_at timestamptz`, `built_by text` ('cron' | 'taskmaster' | 'manual'), `refreshed_at timestamptz`, `next_best_action jsonb` (`{title, body, steps:[{who, when, text}]}`, nullable), `away_note text` (e.g. "Austin is travelling: his list is cut to decisions with defaults"), `stats jsonb`, `notes text`.

### `today_board_items`
- `id uuid pk default gen_random_uuid()`, `board_date date not null references today_board_days`, `item_key text not null` (deterministic, e.g. `order:<order_id>:proof_silent`, `quote:<id>:quiet`, `consult:<id>`, `ask:<command_id>`, `ops:<ops_task_id>`, `manual:<uuid>`), unique (`board_date`, `item_key`).
- `lane text not null` check in (`austin`,`francis`,`bailey`,`design`,`vendor`,`agents`), `assignee_user_id uuid null` (profiles).
- `priority smallint not null` (1 = Now, 2 = Today, 3 = If time), `score numeric not null default 0`, `due_at timestamptz null`.
- `title text not null`, `customer_label text` ("Erika Clarke @ Belighte"), `refs jsonb not null default '[]'` (`[{type:'order'|'quote'|'consult'|'ops_task', id, number}]`), `amount_cents int`, `client_tier text` check in (`top`,`big`,`standard`), `lifetime_paid_cents bigint`.
- `why text`, `next_action text`, `channel text` (Call, Text, Email, WhatsApp Hank, 4over, Admin, Proof …), `agent_mode text` check in (`auto`,`assist`,`human`), `est_minutes int`.
- `status text not null default 'open'` check in (`open`,`done`,`auto_done`,`dropped`), `done_by uuid null`, `done_at timestamptz null`, `done_note text null`.
- `carried_from uuid null references today_board_items`, `first_seen_date date not null`, `days_carried int not null default 0`.
- `source text not null` (`rule`,`taskmaster`,`manual`), `rule_code text null`, `ops_task_id uuid null`, `enriched_at timestamptz null` (set when the Taskmaster or a person rewrote the words: rebuilds must not overwrite title/why/next_action/lane/priority on an enriched row), `pinned boolean default false`, `sort_order int`, `created_at`, `updated_at`.
- Indexes on (`board_date`,`lane`,`status`) and (`item_key`).

### `today_board_settings` (one row)
Scoring weights (below), lane display config (`[{key, name, initial, color, hours_line, sub}]` seeded with the six lanes in the prototype, including Francis's "05:00–11:00 and 13:00–17:00 UTC", Bailey's "≈09:00–17:00 UTC", designers "Tom and Aurora"), the call/text ladder copy, `route_austin_calls_to uuid null` (when set, consultations owned by Austin land in that person's lane), `austin_away boolean`.

### Access (least privilege)
- RLS: select for staff roles only (`owner`, `admin`, `order_processor`, `designer` in `user_roles`). Customers, vendors, fulfillment partners and the studio bot get nothing.
- No direct table writes from the client. All writes go through the RPCs below (SECURITY DEFINER, check the staff role inside).
- Add both tables to the realtime publication.

## Part 2 · Server functions (pure SQL / plpgsql, zero AI)

### Client weight: `today_client_weight(customer_id uuid, amount_cents int, quote_priority text)`
Returns `tier`, `lifetime_paid_cents`, `bonus`.
- **top:** `profiles.vip_manual`, or a non-empty `relationship_flag`, or lifetime paid (sum of paid, non-cancelled, non-test orders across the customer and their team) ≥ $5,000, or the customer is in the top 5 by lifetime paid over the last 3 years, or the quote has `quote_priority='high'`.
- **big:** this job's amount ≥ $1,500 (order) or ≥ $1,000 (quote).
- **standard:** everything else.
- Bonus: top +30, big +15, plus `least(15, log10(greatest(amount_usd,1)) * 4)`.
- Weights live in `today_board_settings` so Austin can tune them.

### Build: `today_board_build(p_date date, p_mode text default 'morning')`
1. Upsert the day row.
2. **Carry-over** from the latest earlier board_date that has items:
   - every `open` item whose condition is still true gets a row on `p_date` with `carried_from`, the same `first_seen_date`, `days_carried + 1`, enriched words kept.
   - Rule items whose condition cleared become `auto_done` on the old day (`done_note 'Cleared in the system'`).
   - `taskmaster` and `manual` items carry over until someone ticks or drops them.
3. **Rule candidates** (each with a stable `item_key` and `rule_code`). Use `order_stall_signals` (levels `red`/`mayday`) as the main source for orders:

| Signal / condition | Lane | Title pattern | Channel / mode |
|---|---|---|---|
| Approved, no vendor assignment | francis | "Assign the vendor and send the files" | Admin / assist |
| Vendor has not acknowledged / hasn't read back (mayday) | francis | "Chase the vendor for a read-back" (one item per vendor per day is fine) | WhatsApp / assist |
| Vendor waits under mayday | vendor | "Waiting: <reason>" | — / auto |
| Customer message unanswered (red+) on a human-led thread, or any mayday | bailey | "Answer <first name>" | Order thread / assist |
| Proof sent, customer silent: 24 h | bailey | "Text <first name>: proof waiting" | Text / assist |
| Proof sent, customer silent: 48 h+ | bailey | "Call <first name>: proof waiting <n> days" | Call / human |
| Revision not sent; vendor flagged a file problem; paid with usable art and no proof after 24 h | design | "Post proof v1" / "Fix the file the press flagged" | Proof / assist |
| Ship window ended, not shipped | francis | "Ship it or send a new date" | Admin / assist |
| Consultation on `p_date` (confirmed / rescheduled) | owner's lane, or `route_austin_calls_to` when Austin owns it and `austin_away` | "Call: <name> (<type>, <min> min)" with `due_at` = start | Call / human |
| Quote ≥ $1,000 or top client, customer wrote last and waits > 2 h | bailey | "Answer <name>" | Quote thread / assist |
| Quote ≥ $1,000 or top client, engaged then silent: business day 3 | bailey | "Text <name>: quote gone quiet" | Text / assist |
| Same, business day 5+ | bailey | "Call <name>: quote gone quiet" | Call / human |
| `agent_commands` action `ask`, `pending_approval` | austin | brief; `next_action` = recommendation + default + deadline | Needs you / human |
| open `ops_tasks` with an assignee and a due date not more than 3 days past (older date checks are stale: skip them) | the assignee's lane | the task title | Admin / human |

   - Lanes by person: Austin → austin, Francis → francis, Bailey → bailey, Tom and Aurora → design.
   - Fill `customer_label` (first name + last name @ company), `refs`, `amount_cents`, `why` (one line from the signal reasons), `phone on file` flag inside `why` when the channel is Call or Text and there is no phone ("No phone on file: find one first").
4. **Score and priority:**
   - score = base (mayday 60, red 40, amber 20) + customer waiting 20 + due within 3 days 25 (within 7: 10) + client bonus + `days_carried * 5`.
   - priority 1 when score ≥ 70, 2 when ≥ 40, else 3.
   - Sort within a lane: pinned first, then priority, then score desc, then `due_at`.
5. **Upsert** on (`board_date`, `item_key`): never overwrite `status` of a ticked row, and never overwrite words, lane or priority on an `enriched_at` row (refresh only `score`, `days_carried`, `due_at`, `amount_cents`, `client_tier`).
6. Write `stats`: open orders, live quotes, items per lane, open/done per lane, total `est_minutes` per lane (default est: call 20, text 5, chase 10, proof 45, other 15).
7. Return a summary json (counts per lane, carried, auto_done).

### Refresh: `today_board_refresh()`
- For today's board: re-check every open `rule` item and mark it `auto_done` (`done_note 'Cleared in the system'`, `done_at now()`) when its condition cleared.
- Then run the candidate step in `p_mode 'refresh'` so new urgent items appear (flag them `added_midday` in the json `stats.new_today`).
- Must be cheap: under 2 s on today's data.

### Staff RPCs
- `today_board_set_status(p_item uuid, p_status text, p_note text default null)`: staff only; `done` / `open` (undo) / `dropped`. Sets `done_by = auth.uid()`, `done_at`. If `ops_task_id` is set, mark that ops_task done too (or reopen on undo). Log a named staff event `today.tick` / `today.untick` if the STAFF-TRACE `staff_events` table exists.
- `today_board_reassign(p_item uuid, p_lane text, p_assignee uuid default null)`: staff only. Sets `enriched_at` so rebuilds keep the new lane.
- `today_board_add_item(p_date date, p_lane text, p_title text, p_priority smallint, p_due_at timestamptz default null, p_why text default null, p_refs jsonb default '[]')`: staff only, `source 'manual'`.
- `today_board_note(p_item uuid, p_note text)`: staff; appends to `done_note`.

### Agent RPC (for the Taskmaster, called with the service role from SQL)
`today_board_upsert_items(p_date date, p_items jsonb, p_day jsonb default null)`:
- Each item: `item_key`, and any of title, why, next_action, lane, assignee, priority, due_at, channel, agent_mode, est_minutes, customer_label, refs, amount_cents, pinned, `source` default `taskmaster`.
- An existing key gets its words updated and `enriched_at = now()`; it never reopens a ticked item.
- `p_day` may set `next_best_action`, `away_note`, `notes`.
- Return the upserted ids.

### Which day is "today"
The team spans Manila to São Paulo: Francis's Monday shift starts Sunday 21:00 UTC. So the board for a Berlin date is built the evening before:
- the "current board" = the newest `board_date` that is ≤ Berlin date + 1 day;
- the page opens it by default;
- `today_board_refresh()` works on it.

### Schedule (pg_cron, SQL only)
- `today-board-build-daily` at 20:40 UTC every day: `today_board_build(((now() at time zone 'Europe/Berlin') + interval '1 day')::date)` builds tomorrow's board, carrying today's open items over.
- `today-board-refresh-30min` at minutes `8,38`: `today_board_refresh()` on the current board.

## Part 3 · The page: `/admin/today`
Route plus the **first** item in the admin sidebar ("Today", above Orders and Quotes). Staff roles only; others get the normal not-allowed screen. Match the prototype screenshots section by section:

1. **Header:** eyebrow "Print Peppermint · team checklist", a large display-serif title "Today, Monday 2 November" (the board date), and a meta line "Built Sun 20:40 UTC · refreshed 14:38 (your time)", plus a live status dot ("Live: ticks update for everyone").
2. **Stats strip**, 4 tiles in one bordered row: open orders & live quotes; tasks for people today + estimated hours; customer calls today; ticked off `x/y` (live).
3. **Next best action** card (soft coral background, large serif numeral "1", title, body, ordered steps "Who, by when: text") from `next_best_action`; hidden when empty. Below it the `away_note` line when set.
4. **Sticky owner bar:**
   - one chip per lane: colour dot, name, `done/total`;
   - chips for "Clock" and "Call & text ladder";
   - toggles "Mine" (only the signed-in person's lane; default ON on phones) and "Hide done".
   - Horizontally scrollable on phones.
5. **Lane sections** in this order: Austin, Francis, Bailey, Designers, Waiting on vendors, Agents. Each section has:
   - a coloured avatar circle with the initial, the lane name in display serif, and the hours line right-aligned in small caps;
   - a thin green progress bar and the one-line sub text;
   - one bordered list card of item rows.
6. **Item row:**
   - large checkbox (44 px touch target) and bold title;
   - meta line: customer @ company muted, refs as mono links (`/admin/orders/<id>`, `/admin/quotes/<id>`), amount in mono;
   - `why` muted, `next_action` normal.
   - Tag row:
     - priority pill: Now in red, Today in amber, If time in olive;
     - "by HH:MM UTC" with the viewer's local time on hover/tap;
     - channel and agent mode ("Agent handles it" dashed, "Agent drafts, person sends", "Person only");
     - "~N min";
     - **"Carried · N days"** (amber outline) when `days_carried > 0`;
     - **"Top client"** (coral fill) or **"Big project"** (coral outline) from `client_tier`.
   - A small "…" menu: Move to lane, Add note, Drop (with reason).
   - **Done:** row tinted green, title struck through, line "Done by Francis · 14:02" in the viewer's local time.
   - Optimistic tick, then RPC. On failure, revert and show an inline error that says what went wrong.
   - Realtime: other people's ticks appear within seconds without reload.
7. **The day by the clock:**
   - every item with a `due_at`, sorted, rows "time · who · what";
   - above it a live time-zone strip for 13:00 UTC: New York, Los Angeles, Lisbon, Berlin, Manila, São Paulo (compute with Intl, so it's right across DST changes).
8. **Call & text ladder:** the table, rules and six script cards with Copy buttons, from `today_board_settings` (seed with the prototype's exact copy).
9. **Yesterday** (collapsible, closed by default): per lane, what got done (with who) and what carried over.
10. **Date control** (‹ prev / next ›): past days are read-only; today is editable.
11. **Quick add** ("+ Add item" per lane) for staff → `today_board_add_item`.
12. **Empty state:** if the current board has no rows, show "Today's board is being built" plus a "Build now" button for owner/admin that calls `today_board_build(<Berlin date>)`.
13. Anchors `#austin`, `#francis`, `#bailey`, `#design`, `#vendor`, `#agents` scroll to the section, so emails can deep-link.

### Look
- Our admin tokens, light + dark, AA contrast in both. Lane colours: Austin #E8473D, Francis #2F6F8F, Bailey #8A5A9E, Designers #3D7A54, Vendors #8B8380, Agents #5C5552; tune the dark-mode values for contrast.
- Priority colours as in the prototype; green for done.
- Display serif only for the date title, section titles and the big numeral; body in our UI sans; numbers and refs in mono with tabular figures.
- 12 px radius on list cards; no shadows on rows.
- No orphaned words in headings. Balanced, even spacing.
- Phone (390 px): one column, no horizontal page scroll, chips scroll sideways, tags wrap.
- Fast on slow connections: one query for the day (items + day row), one realtime channel; no heavy libraries.

## Part 3b · Pop-ups when something urgent lands (uses what we already have)
Austin wants the team to get pop-ups when something gets stuck, stalls or is forgotten. Use the existing Desk app path (`notifyStaff()` / `staff_push_subscriptions`, in-app + Web Push); no new channel, no AI.
- **When:**
  - the refresh adds a new priority-1 item;
  - an open item's `due_at` passes;
  - an item carried 3+ days is still open at the person's shift start.
- **Who:** the item's assignee, or the lane's person (Francis, Bailey; designers by assignee). Austin only for his own lane.
- **Limits:**
  - only inside the person's working hours, using the roster time zones on profiles;
  - at most one push per item per day;
  - at most 6 per person per day;
  - a MAYDAY item ignores the per-day cap.
- **Text:** "<title> · <first name> @ <company>", tapping opens `/admin/today#<lane>` scrolled to the item.
  - Lock-screen safe: no street addresses, vendor names, costs or prices.
- **On the page:** a small banner for anyone with no registered device: "Turn on alerts so urgent items reach you" → `/admin/desk-app`.

## Part 4 · Tests
- SQL tests:
  - build twice for the same date is idempotent;
  - carry-over increments `days_carried` and keeps enriched words;
  - a resolved condition becomes `auto_done`;
  - a ticked item is never reopened by build, refresh or the agent upsert;
  - the client tier rules (top by lifetime, top by vip_manual, big by amount);
  - RLS: a customer and a vendor read nothing; a designer can tick; the anon role can't call the RPCs.
- UI test: tick → done line appears; untick reverts; second session sees it live; phone width has no horizontal scroll.

## Part 5 · Seed and report (do this after the migration)
- Set `today_board_settings`: `austin_away = false`, `route_austin_calls_to = null` (Austin is back Monday).
- Run `select today_board_build('2026-11-01')` (today, for testing), then `select today_board_build('2026-11-02')` (Monday, carries Sunday's open items), and report for Monday:
  - counts per lane;
  - carried and auto_done counts;
  - the top 10 items with lane, score, tier and title.
- The 20:40 UTC cron then keeps Monday current; building twice is idempotent.
- Reply with: migration name, functions created, cron jobs, routes and files changed, test results, and anything you couldn't do.
