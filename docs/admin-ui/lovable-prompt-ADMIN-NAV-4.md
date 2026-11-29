# ADMIN-NAV-4 · Calls live with chats (Consultations moves into Conversations)

Status: written 3 Nov 2026 ~14:00 UTC (Cowork, Austin chat with screenshot). Sent by one-shot scheduled task Wed 4 Nov 06:07 UTC. BUILD only, front end only, no migration / AI / cron, $0 run cost. Austin publishes.

Why: Austin couldn't find Consultations; it sits under Team, between "Team tasks" and "My pay". Customer channels belong together: live chat, email tickets and booked calls.

## Prompt (send as is)

# ADMIN-NAV-4

Small admin navigation change. Front end only: no migration, no new tables, no AI, no cron. Don't restructure anything else in the sidebar (ADMIN-NAV-2/3 own its shape and motion).

**Goal:** every customer conversation channel sits in one place. Today "Consultations" (booked customer calls) is hidden under the Team group, and the founder couldn't find it. Put it with Live Chat and Tickets under Conversations.

In `src/lib/admin/adminNav.ts` (the single nav definition every surface reads):

1. **Conversations group** becomes, in this order:
   - Live Chat (`/admin/live-chat`, MessageCircle, badge `chat`)
   - Tickets (`/admin/tickets`, LifeBuoy)
   - Consultations (`/admin/consultations`, CalendarIcon, `hideForDesigner: true`)
2. **Team group:** remove the Consultations item. Nothing else changes there.
3. **Keep Live Chat pinned** in `TOP_ITEMS` and `TOP_ITEMS_STAFF` (daily-use shortcut with its badge). It now also appears inside Conversations, so the group shows every channel. When the current page is `/admin/live-chat`, the pinned row is the one highlighted; the group shows it as active only if that's how the existing active logic already behaves. Don't add new highlight rules.
4. Designers: Conversations shows Live Chat + Tickets (Consultations stays hidden for them, same as today). Order processors (Bailey) and admins see all three.
5. Group rail badge: `groupBadgeTotal` will now include the chat count in the Conversations rail icon. That's intended.
6. Check every surface that reads this file (desktop sidebar, collapsed rail, phone "More" sheet, tablet bottom bar, founder route guard, `/desk-preview?view=sidebar`) and confirm Consultations shows under Conversations and no longer under Team.
7. Update `__tests__/adminNav.test.ts` (and any snapshot) for the new grouping. Add one test: for an order_processor viewer, `visibleNav` puts Live Chat, Tickets and Consultations in Conversations, and Team has no Consultations.

Report: the final Conversations and Team item lists per role (owner / admin / order_processor / designer), files changed, tests run. Run the full build and fix until it passes. Don't publish.
