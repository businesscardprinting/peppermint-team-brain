# ADMIN-NAV-2 · Chrome-style hover sidebar, work-first order, founder-only sections

BUILD only, no publish. Front end only: no migration, no AI, no cron, $0 run cost.

## Why (Austin, 22 Oct)
- He wants the left menu to behave like Chrome's new vertical tab strip: a slim icon rail that expands on hover and collapses straight away when the pointer leaves, so it never eats the page.
- He wants as little vertical scrolling as possible.
- Orders and Quotes should be at the top. Today they sit 8th and 13th inside "Work", below settings links.
- Marketing, Finance, AI, Insights and System are for him only (the founder, role `owner`). Today Francis (`admin`) and Bailey (`order_processor`) see all of them.

Data behind the order (staff_events, last 30 days, distinct page visits): Orders 829, Quotes 291, Review Desk 153, Customers 121, Live Chat 112, Consultations 60, Agents 43, Board 29, Quality 29, Production 28, File Clinic 22, Proof desk 22. Non-owner staff opened **zero** pages in the five founder groups, apart from `/admin/settings/notifications` (Tom 21, Bailey 1). That page must stay open to everyone.

Roles today: `owner` = Austin only. `admin` = Austin, Francis, studio bot. `designer` = Aurora, Tom, Michael. `order_processor` = Bailey.

## 1. One nav definition, new order (`src/components/admin/AdminSidebar.tsx`)
Keep the single `groups` array as the only source. `useVisibleAdminNav()`, the phone "More" sheet, `AdminBottomNav`'s MORE list and the command palette page list (if it lists admin pages) must all read the same filtered result, so the rules stay identical everywhere.

Add `ownerOnly?: boolean` at **group** level (items keep theirs) and filter it in both `useVisibleAdminNav` and `AdminSidebar`. Keep `hideForDesigner` and `vendorHub` exactly as they are.

**Pinned top items** (no group, always visible, icons in the rail):
1. Dashboard
2. Orders
3. Quotes (badge `aiquotes`)
4. Review Desk (badge `review`)
5. Live Chat (badge `chat`)
6. Customers
7. Agents (badge `agents`); rename the label to "Needs you" only if that is already its page title, otherwise keep "Agents"

**Team groups:**
- **Production**: Proof desk, File Clinic (badge), Make It Right (badge), Releases (badge), Routing, Vendors (badge, `vendorHub`)
- **Team**: Team Board (badge), My desk (badge), My tasks, Team tasks (ownerOnly), Consultations, My pay (only when `am_i_payee`, move it here from the top list)
- **Conversations**: Tickets, Saved Replies, Reply Responder
- **People**: Trade (badge), Team
- **Content & Files**: Files, Studio, Grade renders, Portfolio Images, Clients, Case Studies, Case Studies (live), Reviews, Content, Brand review, Spec Audit, Training

**Founder-only groups** (`ownerOnly: true`):
- **Marketing**: Campaigns, Email, Publish, Recovery Campaign, Newsletter, Coupons, Videos, Experiments, Mark-First Lab, Type Mechanism Lab
- **Finance**: Financials, Payments, Receivables, Vendor Invoices, Contractor pay, Inspiration Pricing, Smart-card costs (these two show prices and vendor costs, so they belong with money)
- **AI**: AI Convos, AI Tests, Studio Tuning, Studio Questions, Studio Grader, AI spend, Staff AI usage
- **Insights**: Analytics, SEO Monitor, Feed health
- **System**: Settings, Stall routing, Deadline lead times, Shipping speeds, Shipping Zones, Storage Health, RLS Health, Upload Audit, Email Health, Translations, Runtime Issues

Keep every existing URL, icon and badge key. Only grouping, order and visibility change.

## 2. Founder-only pages are also closed by URL, not just hidden
- Add one shared guard (e.g. `src/lib/admin/ownerOnlyRoutes.ts` exporting the URL prefixes, derived from the ownerOnly groups/items above, plus a `useOwnerOnlyGuard()` or a check in the admin route layout).
- A non-owner who opens one of those URLs is sent to `/admin` with a quiet toast: "That page isn't part of your desk."
- **Always open to every staff role:** `/admin/settings/notifications`, `/admin/desk-app`, `/admin/my-pay`, `/admin/team/me`. Add a test that proves it.
- Dashboard: the Money card (`CommandCenter.tsx`, links to /admin/financials) and any other revenue/payments widget render only for the owner.
- Find every in-app link from team-visible pages into an ownerOnly route (e.g. `AwaitingClearanceCard` → /admin/payments, `AdminBottomNav` MORE → Payments/Financials). Hide the link for non-owners. If removing one would block a team task (for example Francis needing to see an awaiting-clearance payment to release an order), keep that one route open to `admin` and list it in your report instead of breaking it.
- This is a UI and route change only. **Do not change RLS or any SQL function in this job.** In the report, list which founder-only pages read tables that `admin` or `order_processor` can still query directly (one line each), so we can decide on a later data-level job.

## 3. Chrome-style rail: expand on hover, collapse on leave
Desktop shell only (> 768px). The phone tab shell is unchanged.

**Two modes, persisted per browser in localStorage `admin-sidebar-pinned` (wrap reads/writes in try/catch):**
- **Unpinned (new default):** the sidebar is always the 64px icon rail and the content never reflows. Hovering the rail expands the full 16rem panel **over** the content (overlay with the existing card shadow, no scrim, no content shift).
- **Pinned:** today's behaviour, where the expanded sidebar pushes content, including `AutoCollapseSidebar`'s narrow-width auto-collapse and the 769–1143px overlay.

**Hover timing:**
- Open after ~120 ms of hover intent, so crossing the rail on the way to the page doesn't flash it.
- Close as soon as the pointer leaves the panel, with an ~80 ms grace so clipping the edge doesn't flicker.
- Don't close while a menu, tooltip or popover opened from inside the sidebar is open, or while keyboard focus is inside it (close on focus-out).
- Close immediately after clicking a link.
- Expand in 150 ms ease-out and collapse in 100 ms; no animation under `prefers-reduced-motion`.

**Rail content without scrolling:**
- In the collapsed rail, show the 7 pinned top items as icons, then **one icon per group** (the group's icon), then the footer. Don't show every child icon.
- A group icon carries a small dot (or the summed count, capped "99+") when any child has a badge, so nothing urgent hides.
- Hovering a group icon expands the panel with that group opened.
- Target: no rail scrollbar at a 768px-tall window for the owner (7 + 10 group icons + footer). If it can't fit, the footer rows go first, never the top items.

**Expanded panel:**
- Groups behave as an accordion: opening one closes the others.
- The group holding the active page is open by default.
- Drop the old multi-open `admin-sidebar-open-groups` persistence.
- For a non-owner the panel should fit without scrolling on a 900px-tall window. For Austin, scrolling inside the panel is acceptable only when a long group is open.

**Pin control:**
- Put a small pin/unpin icon button at the top-right of the expanded panel (tooltip "Keep sidebar open" / "Collapse to icons").
- The existing top-bar sidebar button and ⌘B / Ctrl+B toggle pin too.
- Clicking the top-bar button in unpinned mode pins it open.

**Touch / no-hover devices (tablets, `(hover: none)`):**
- Tapping a rail icon opens the overlay panel with that group open.
- Tapping outside or pressing Esc closes it.
- Tapping a link navigates and closes.

**Must not break:**
- The squeeze law (the content width never changes in unpinned mode, so headers stay put).
- DESK-NAV-1's ‹ › buttons after the sidebar button.
- The `DeskAppRow` footer row and the collapsed-rail tooltips.
- The 40px collapsed-nav squares (`styles.css` ~1961/2049).
- `ADMIN-FAB-1` dock z-index: the overlay sits above page content but below dialogs and toasts.

## Tests
- Unit tests:
  - visibility per role (owner sees all 10 groups; admin, order_processor and designer never see the 5 founder groups; designer rules unchanged)
  - the always-open allowlist
  - the guard redirect
  - hover state machine: open delay, leave-close with grace, focus keeps it open, link click closes
  - pin persistence, with a localStorage throw falling back to unpinned
  - accordion single-open
  - group badge roll-up
- Render test: unpinned mode doesn't change the content container width when the panel opens.
- Add `/desk-preview?view=sidebar` frames:
  - rail collapsed (owner and order_processor)
  - expanded on hover
  - pinned
  - a 768px-tall window, showing no rail scroll

Run the full build and fix until it passes. Report:
- what changed, which files, and test results
- the ownerOnly route list
- any link you kept open to `admin` and why
- the RLS follow-up list
