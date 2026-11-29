# ADMIN-NAV-3 · Sidebar opens like Chrome: one surface grows, icons never move, no fade

BUILD only, no publish. Front end only: no migration, no AI, no cron, $0 run cost.

## Why (Austin, 24 Oct)
ADMIN-NAV-2's hover rail is a big step forward, but the motion feels wrong next to Chrome's new vertical tab strip, which is the reference. He said:
- "Right now we have a kind of fade transition. I don't like that. I want it to be pretty much exactly like Chrome."
- "Chrome keeps the top icon in the same place. It doesn't move when you hover out and in, whereas ours drops."
- The fade feels old-school, not modern.

The attached strip (`chrome-sidebar-collapse-strip.png`) is six frames of Chrome collapsing, about 16 ms apart: open on the left, rail on the right. Measured from his screen recording:
- **One surface changes width.** No opacity change, no slide, and no second layer appearing.
- **Every icon keeps its exact x and y in both states:** the toggle icon at the top, the "Tab groups" and "Tab search" buttons, and every row. Only the space to the right of the icons grows or shrinks.
- **Labels are clipped by the shrinking edge and truncate with an ellipsis** ("Tab g…", "Tab s…"). They don't fade.
- **Full-width pill buttons shrink into square icon pills.** The active and hover highlight is the same rounded pill, just narrower.
- **Expand:** the pointer rests on the rail about 100 ms, then the panel grows in about 180 ms. It's front-loaded: roughly 60% of the width arrives in the first 40 ms, then it settles.
- **Collapse:** it starts about 50 ms after the pointer leaves and takes about 140 ms, also front-loaded.
- **The panel is an overlay.** The page behind never reflows. The open panel has a rounded right edge, a 1px hairline border and a soft shadow.

## Why ours drops and fades (`AdminSidebar.tsx`, `styles.css` ~2943–2962)
1. **Two layers.** The collapsed rail is the shadcn `Sidebar`. The hover panel is a separate `.admin-rail-overlay` that fades and slides in (`opacity 0→1`, `translateX(-12px)`), and it renders its contents only when open (`overlayOpen && panel("overlay")`). That's the fade, and the content can't animate out.
2. **An extra header row.** The overlay panel starts with a Sign out + Pin row the rail doesn't have, which pushes Dashboard and every row below it down by about 36 px.
3. **Different row geometry.** Rail squares are 40 px; panel rows are 36 px (`data-compact`), nested rows 32 px, and group headers are `SidebarGroupLabel`s with 3.5 icons. Even without the header row, icons would drift as you go down.
4. **Hovering a group icon auto-opens that group in the panel,** which inserts its children and pushes every group below it down.

## What to build

### One surface, two widths
- On desktop (> 768 px), the rail and the hover panel become **one element** that is always mounted. It's position: fixed at the left, full height, above page content (same z rules as today: above content, below dialogs, toasts and the ADMIN-FAB-1 dock).
- A **64 px in-flow spacer** keeps the content offset. In unpinned mode the content width never changes (squeeze law).
- **Collapsed:** width 64 px. **Hover-expanded:** width 16rem, over the content.
- **Animate `width` only:**
  - expand `180ms cubic-bezier(0.2, 0, 0, 1)`;
  - collapse `140ms cubic-bezier(0.2, 0, 0, 1)`;
  - `overflow: hidden` on the surface;
  - no opacity, transform or visibility transitions on the surface or its contents;
  - under `prefers-reduced-motion`, switch width instantly.
- Delete the fade/slide CSS on `.admin-rail-overlay`, and the separate overlay layer if it no longer has a job.
- **Labels:** every text label is always rendered in both states (`white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0`), so the moving edge clips it exactly like Chrome.
  - Remove anything that hides labels or changes layout by collapsed state. That includes shadcn's `group-data-[collapsible=icon]` rules on the menu buttons and group labels (`opacity-0`, `-mt-8`, `!size-8`, `!p-2`, etc.).
  - Screen readers: keep accessible names. Use `aria-hidden` on clipped labels only if needed, never `display: none`.
- **Surface styling when expanded** (match the reference):
  - same surface colour as the rail, so it reads as the rail getting wider;
  - 12 px radius on the right corners;
  - 1px hairline right border;
  - the existing card shadow (`0 8px 32px rgb(0 0 0 / 0.12)`);
  - no scrim.
- At 64 px, the radius and shadow can stay; they just sit at the rail edge, as in Chrome.

### Identical geometry in both states (the "icons don't move" rule)
- **One row height for every row in both states: 36 px**, with an 8 px gap between sections. Use the same value for top items, group header rows and footer rows, rail and panel alike. This replaces both the 40 px rail squares and `data-compact`.
  - Nested child rows can stay 32 px. They only appear inside an open group (see below), and never in the collapsed rail.
- **Every icon sits in a fixed 40 px icon column:** the same left padding and the same 16 px icon size in both states. The label starts at a fixed x after the icon column. Nothing about an icon's box depends on width or state.
- **Highlight pill:** active and hover is one rounded pill (8 px radius) inset 8 px from each side.
  - At 64 px it's a 48 × 36 square around the icon.
  - Expanded, the same pill spans the row.
  - It grows with the width: no separate square/pill elements, no swap.
- **Group rows look the same in both states:** group icon in the icon column, group label to the right, chevron at the far right (clipped away when collapsed). Use the same component and markup in both states, not `SidebarGroupLabel` in one and `SidebarMenuButton` in the other.
- **Badges:**
  - The small count/dot on the icon's top-right corner stays exactly where it is in both states, so urgent items never jump.
  - Expanded rows may also show the count pill at the right edge, revealed by the width like the label (no fade).
  - Group roll-up dots work the same way.

### Top and bottom rows (replaces the Sign out + Pin header)
- **Row 1 in both states: the sidebar toggle** (Chrome's top-left icon), in the icon column, using lucide `PanelLeft`.
  - Tooltip and label: "Keep sidebar open" when unpinned, "Collapse to icons" when pinned.
  - Clicking it toggles pin, same as today's pin button, the top-bar sidebar button and ⌘B / Ctrl+B.
  - It's a normal 36 px row, so in the collapsed rail it occupies the same slot it occupies expanded. Dashboard sits in the same place in both states.
- **Remove the separate header row** that holds Sign out and Pin.
- **Sign out lives only in the footer:** bottom-anchored, as the last row, with the same row in both states.
- **"Activity logging on · see yours"** becomes a footer row with an icon (lucide `Activity`) and the label "Your activity" (tooltip: "Activity logging is on: see yours"), above Sign out, in both states.
  - The footer is bottom-anchored, so its rows never move either.
  - Keep the `max-height: 860px` rule that hides footer rows first.
- `DeskAppRow` stays in the footer, unchanged in behaviour, using the shared row geometry.

### Groups: nothing opens by itself
- **Hover-expanding the rail never opens a group.** It shows exactly the rail's rows, just wider. Remove the "hover a group icon → open that group" behaviour on pointer devices.
- **Clicking a group row opens it inline** (accordion, single-open, same as today). Its children slide open with a 150 ms height transition (none under reduced motion). That's a deliberate user action, so rows below moving is fine there.
- Keep the active group's header highlighted.
- **Don't auto-open the active group on hover-expand.** In pinned mode, keep today's "active group open by default".
- **Touch / `(hover: none)`:**
  - tapping a rail icon still expands the surface;
  - tapping a group icon expands it with that group open;
  - tapping outside or pressing Esc collapses it;
  - tapping a link navigates and collapses it.

### Hover timing (`src/lib/admin/sidebarRail.ts`)
- Open delay **100 ms** (was ~120). Leave grace **50 ms** (was ~80).
- Keep the rest of the state machine:
  - focus inside keeps it open;
  - an open menu, popover or tooltip from inside holds it open;
  - a link click closes it.
- If the pointer re-enters during the collapse, reverse from the current width. Don't snap and don't restart from 64 px. A CSS width transition gives this for free; don't replace it with keyframes.

### Pinned mode
- Pinned = the same surface held at 16rem, with the spacer at 16rem, so content is pushed (today's behaviour, including `AutoCollapseSidebar` and the 769–1143 px overlay).
- Pinning and unpinning animate the surface width with the same curves.
- Icons don't move when you pin or unpin.
- Content reflows once, at the end of the transition. Don't animate the content width.

## Must not break
- ADMIN-NAV-2's role visibility rules, ownerOnly guard, nav order, badges and badge tooltips.
- The `localStorage` `admin-sidebar-pinned` persistence, with try/catch.
- DESK-NAV-1's ‹ › buttons after the top-bar sidebar button.
- The phone tab shell (≤ 768 px), which is unchanged.
- The collapsed-rail tooltips. In the collapsed state, hovering an icon still shows its tooltip if the surface hasn't expanded yet. Once expanded, suppress row tooltips because the label is visible.
- Keyboard: Tab into the rail expands it. Focus order is toggle → top items → groups → footer.

## Tests and proof
- **Geometry test in a real browser (Playwright or your browser check) at 1440×900, owner and order_processor:**
  - record `getBoundingClientRect()` x/y of every row icon (toggle, 7 top items, every group icon, footer icons) collapsed, then hover-expanded, then pinned;
  - **all three sets must match to the pixel**;
  - also assert the content container's left and width are identical collapsed vs hover-expanded.
- **Motion check:**
  - mid-expand (sample at ~60 ms), the surface width is strictly between 64 px and 16rem;
  - computed `opacity` of the surface and of a label is 1 throughout;
  - a label shows `text-overflow: ellipsis` clipping (scrollWidth > clientWidth) mid-transition.
- **Unit tests:**
  - the new timings (100 / 50);
  - hover-expand opens no group;
  - group click opens inline;
  - pin toggle from row 1;
  - re-entry mid-collapse reverses.
- **Update `/desk-preview?view=sidebar` frames:**
  - collapsed;
  - mid-expand (frozen at 50% width);
  - expanded;
  - pinned;
  - each with the icon-column guides visible in the fixture so the alignment can be eyeballed.
- Run the full build and fix until it passes.

Report:
- what changed (files);
- the three icon-position tables (or "all equal");
- test results;
- anything you couldn't match to the reference, and why.
