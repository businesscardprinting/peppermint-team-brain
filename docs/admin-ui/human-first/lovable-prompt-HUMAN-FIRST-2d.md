# HUMAN-FIRST-2d · Close the two gaps HUMAN-FIRST-3 found: Agent log everywhere, and "See it as…" truly read-only

BUILD only, do NOT publish. Front end only: no migration, no SQL function, no data write, no cron, no AI, $0. A NEW job. Admin-only, so it can run any time (`override-2026-10-23-admin-frontend-anytime`).

## Why
HUMAN-FIRST-3's prerequisite audit (`docs/human-first-3-prerequisite-audit.md`, 28 Oct) stopped correctly on two incomplete integrations:
1. `OrderTeamThread.tsx` renders internal notes without the HUMAN-FIRST-2b `splitAgentLog` rule, and `AdminTicketTimeline.tsx` collapses linked notes by origin instead of by that rule. Quote detail already uses it.
2. The "See it as…" preview (`StaffPreview.tsx`) shows the read-only banner, but record pages don't consult preview state. In preview, the order Team thread's post controls still work, so Austin could post a note while "seeing Bailey's admin". The preview must never write anything.

## 1. One Agent log rule on every thread
- `OrderTeamThread.tsx` and `AdminTicketTimeline.tsx` use `splitAgentLog` from `src/lib/agents/agentNames.ts`, exactly as quote detail does:
  - human notes and agent notes with fewer than 3 technical tokens stay in place;
  - everything else goes into one collapsed "Agent log · N technical entries" row, open by default for the owner role;
  - agent rows show the agent's display name with the light-indigo "Agent" tag, never "Austin".
- Customer-visible messages never move. Keep the ticket timeline's existing linked-record grouping, but apply the split inside it.

## 2. Read-only means read-only, everywhere in preview
Do this in two layers, so that a page we forgot can't leak a write:
- **Guard at the source (the safety net).** While a preview is active, every client-side write is refused before it leaves the browser with the message "Preview: read-only. Exit the preview to make changes." This covers Supabase `insert` / `update` / `upsert` / `delete`, `rpc` calls that aren't on a short allow-list of read-only functions (e.g. `admin_ticket_timeline`, `staff_directory`, the My queue readers), storage uploads/removes, and every TanStack server function / `fetch` POST to our own `/api` routes. Put it in one place (the shared Supabase client wrapper and the server-function caller), read the preview flag from the same store `StaffPreview` uses, and log blocked attempts to the console only.
- **Disable at the button (the good experience).** A `usePreviewReadOnly()` hook returns `{readOnly, reason}`. Every composer, send button, status menu, release/approve button and file upload on quote, order, ticket, live chat, customer and Needs-you pages uses it: disabled, tooltip "Preview: read-only". Typing into a composer is fine; sending is not.
- Viewing, filtering, opening files, switching tabs and Exit keep working.
- The view-as audit row written when a preview starts is the one allowed write: make it happen before the guard switches on, or allow-list exactly that call.

## Don't touch
Business logic, send paths, RLS, the database, the customer portal, storefront, pricing, Stripe, publish. The preview stays UI-only (no auth or session impersonation).

## Tests + reply
- Tests:
  - order Team thread and ticket timeline: a technical agent note goes to the Agent log; a human note stays; a customer message never moves;
  - with a preview active: a Supabase insert, an update, a non-allow-listed rpc, a storage upload and a server-function POST are all refused before any network call; the allow-listed readers still work;
  - with no preview, all of those work exactly as before;
  - the composer on order, quote and ticket pages is disabled in preview with the tooltip;
  - Exit restores everything.
- Update `docs/human-first-3-prerequisite-audit.md` with "resolved by HUMAN-FIRST-2d" and the commit.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, the read-only allow-list, tests, and a one-line rollback.
