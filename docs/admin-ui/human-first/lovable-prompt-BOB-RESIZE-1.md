# BOB-RESIZE-1 · Bob's docked side panel gets a drag-to-resize edge (like claude.ai)

BUILD only. Do not publish. Front end only: no migration, no SQL function, no edge function, no cron, no AI calls. Staff admin only (Desk app / `/admin/*`); nothing customer-facing changes.

## Why (Austin, 28 Oct 2026)
"The UI is great here for our AI assistant. I do think that that right column should be draggable, with the width draggable in the same way that Anthropic does that with its Claude products."

Today Bob's expanded/docked mode (the tall right-hand column: header with Today spend, record chip, Month line, shortcut chips, conversation, composer) has a fixed width. Staff want a wider Bob for long threads and Done/Need/Next cards, and a narrower one when they need the record page.

## What to build
Find Bob's panel component (the staff assistant; expanded/docked mode, the "Expand / Dock" state). Add a resize handle on its **left edge**. Scope: the docked side panel only. The floating compact panel, the phone sheet and the full-screen Canvas stay as they are.

### 1. The handle (look and feel, match claude.ai)
- An invisible hit zone, 8 px wide, centred on the panel's left border, full panel height. Cursor `col-resize`.
- At rest: just the existing hairline border, nothing extra.
- On hover (after ~150 ms) or keyboard focus: the line becomes a 2 px accent line in a neutral foreground at ~40% opacity, plus a small rounded grip pill (4 × 32 px) at vertical centre. Fade 120 ms.
- While dragging: the line stays highlighted. Nothing else on the page flickers.
- Light and dark themes must both pass contrast for the focus state.

### 2. Dragging
- Pointer events with `setPointerCapture` (mouse, trackpad, pen). Update width on `requestAnimationFrame`, not on every event.
- During a drag: `user-select: none` on the body, cursor locked to `col-resize` everywhere, and any width transition switched off so it tracks the pointer 1:1. Set `pointer-events: none` on iframes/previews inside the page so they don't swallow the pointer.
- The page content beside Bob reflows live (keep today's push-vs-overlay behaviour; only the width becomes variable).
- **Limits:** minimum 360 px; maximum = the smaller of 60% of the viewport and (viewport − 560 px), so the record page never gets squeezed below ~560 px. Clamp, don't bounce.
- **Default:** today's width. **Double-click the handle** resets to the default.
- On window resize, re-clamp the saved width into the limits.

### 3. Remember the width
- Save the width per person in `localStorage` (key `bob.panelWidth.v1`) when the drag ends. Wrap every read and write in try/catch; if storage is unavailable, use the default and carry on.
- Restore it whenever the panel docks again, on any admin page.

### 4. Keyboard and accessibility
- The handle is focusable: `role="separator"`, `aria-orientation="vertical"`, `aria-label="Resize Bob panel"`, `aria-valuemin` / `aria-valuemax` / `aria-valuenow` in px.
- Left / Right arrows: ±16 px (Left makes Bob wider, since the handle is on the left). Shift + arrow: ±64 px. Home = minimum, End = maximum. Enter or double-click = reset to default.
- Tooltip on hover after ~600 ms: "Drag to resize · double-click to reset".

### 5. Content inside Bob must look right at every width
Check at 360, 480, 640 and 800 px:
- Header: spend line truncates with an ellipsis before the icon buttons wrap; icons stay right-aligned on one row.
- Shortcut chips wrap onto even rows; no chip text clipped.
- Done / Need from you / Next: label column fixed, value column fluid, no orphan wrapping of short values.
- Composer, attachments and Go cards fill the width; images in cards scale, never overflow.
- No horizontal scroll inside the panel at any width.

### 6. Out of scope
- Phones (< 768 px): bottom sheet unchanged, no handle.
- Floating compact panel: unchanged.
- No new settings page, no DB column for the width.

## Tests + reply
- Unit: clamp maths (min, max from viewport, re-clamp on resize), keyboard steps, double-click reset, storage read/write failure falls back to default.
- Component/browser: drag from default to +200 px and −200 px at 1440 × 900 and 1280 × 800; width persists after closing and re-docking; no text selected after a drag; no horizontal scroll in Bob at 360 and 800 px.
- Screenshots at 1440 × 900: Bob at minimum, default and maximum width on an order page, plus the handle hover state, in light and dark.
- Run the full `bun run build` and fix until it exits 0.
- Reply with: commit, files changed, tests, screenshots, and a one-line rollback.
