# HUMAN-FIRST-2c · "My queue": one place per person for everything that needs them; unused pages leave the menu

BUILD only, do NOT publish. Front end + read-only SQL. No cron, no AI, $0. Run after HUMAN-FIRST-2a (needs `owner_user_id`) and ADMIN-NAV-2. If either hasn't landed, stop and say so. A NEW job.

## Why
Austin: every screen should show "what has happened, what needs to happen next, and which button moves it forward". The team should see their daily work, not "way too many tabs with way too many AI things".

Today "what needs a person" lives in 8 places:
- Dashboard "Needs you now" and "Action items";
- Dashboard list;
- Team Board;
- Agents › Needs you;
- Agents › Board;
- My desk;
- My tasks;
- Team tasks.

Austin to Bailey: "your top priority: the quotes listing, all the people who have responded up at the top, the oldest one first… then live chat, then support tickets."

## 1. `/admin/queue` (new page `src/pages/admin/MyQueue.tsx`)
- The landing page after login for non-owner staff. Austin keeps the Dashboard and can open My queue too.
- **Header:** "Morning, <first name>. N things are yours." plus the date and local time.
- **Tabs:**
  - **Mine** (default)
  - **Team** (same rows for everyone, grouped by owner)
  - **Calls today** (consultations with Lead and "I'll take this one", from HUMAN-FIRST-1c)
- **Mine** lists, oldest customer wait first (max 25, then "show more"):
  - Needs-you cards where `owner_user_id = me` and `stale_at is null`;
  - quotes where the last non-internal message is from the customer and the lane owner is me (customer lane → Bailey by default);
  - live chats waiting with no staff reply (customer lane);
  - proofs/files waiting for review assigned to me (designers);
  - my open action notifications from `admin_notifications`, de-duplicated against the items above.
- **Each row:**
  - thumbnail: latest proof/render/upload, else a neutral tile;
  - ref, a kind chip (Customer replied / Quote ready to check / Proof to approve / Live chat / Call to lead) and a wait-or-due chip;
  - who: customer @ company;
  - what: one sentence;
  - context: one sentence, e.g. the last message from us and who sent it;
  - one primary button that goes straight to the action, plus one secondary;
  - text comes from `cardText` (HUMAN-FIRST-2a).
- **Two collapsed panels at the bottom:**
  - "Waiting on someone else · N": my records where the next move is another person or the customer, with names.
  - "What the agents did since yesterday · N": one sentence of counts per agent. Link to the full log for the owner and admin roles only.
- **Look:** Austin's "My queue" artboard. Inter, soft 16 px radii, black primary buttons, 44 px targets, indigo only for agent marks. Must work at phone width in the Desk app.

## 2. One "needs you" place
- **Dashboard, non-owners:** replace "Needs you now", "Action items" and the overdue-people cards with one card, "N things in your queue →".
- **Agents page (`/admin/agents`):** keep it for `owner` and `admin` (Francis still needs admin releases). For `order_processor` and `designer`, redirect to `/admin/queue`.
- **Sidebar pinned items for non-owners:** My queue, Orders, Quotes, Live Chat, Tickets, Customers, Review Desk.
- **Sidebar pinned items for Austin:** ADMIN-NAV-2's order, with My queue after Dashboard.
- **My desk, My tasks, Team tasks:** hide from non-owner menus. Keep the routes. Team Board stays reachable from My queue › Team.

## 3. Park unused pages (menu only; routes and data kept)
- Move these into one owner-only, collapsed **Parked** group at the bottom of the sidebar:
  - Experiments, Videos, Grade renders, AI Convos, AI Tests, Content;
  - Recovery Campaign, Spec Audit, Studio Grader, Portfolio Images;
  - Clients, Saved Replies, Vendor Invoices;
  - Mark-First Lab, Type Mechanism Lab, Studio Questions.
- Each of these had zero or near-zero visits since page logging began on 6 Oct, or has empty/stale data.

## Don't touch
Business logic, send paths, pricing, Stripe, customer portal, publish, RLS.

## Tests + reply
- Tests:
  - Mine returns only the caller's items and sorts by customer wait;
  - de-dup across sources;
  - stale cards excluded;
  - designer/order_processor redirect from /admin/agents (admin and owner not redirected);
  - menu snapshot per role.
- Add `/desk-preview?view=queue` frames for Bailey, Francis and Tom (real data, read only).
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, tests, the final menu per role, and a one-line rollback.
