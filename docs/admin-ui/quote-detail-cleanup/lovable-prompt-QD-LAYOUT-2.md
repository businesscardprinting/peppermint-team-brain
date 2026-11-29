This message is one job: finish it in this turn and don't pick up other queued work. BUILD only, no publish (Austin publishes).

# QD-LAYOUT-2 · Quote page: the Conversation column is crushed on laptops. Fix it so staff can read the thread.

## Why
Staff (Bailey, design consultant, on a ~1280–1440 px laptop with the admin sidebar open) report that on the **admin quote detail page** (`/admin/quotes/QR-…`, `src/pages/admin/QuoteDetail.tsx`) the **Conversation** card is now a skinny right-hand strip (about 1/3 width, min 280 px). Long threads, internal notes and live-chat context become a narrow scroll of 5-word lines. The **order page** (`OrderDetail.tsx`) keeps "Customer messages" in the wide left column and reads fine. Staff work in both views all day, so they should behave the same.

## Root cause (verified in code at 3f9373a, please confirm)
In `src/styles.css`:
- `.detail-panels { grid-template-columns: minmax(0,2fr) minmax(0,1fr); }`
- `@container admindetail (max-width: 1100px) { .detail-panels { grid-template-columns: minmax(0,1fr); } }` (intended: single column)
- `@container admindetail (min-width: 900px) { .work-area .detail-panels { grid-template-columns: minmax(0,2fr) minmax(280px,1fr); } }` ← more specific, **wins between 900 and 1100 px**
- `@container admindetail (max-width: 1100px) { .quote-detail .qd-col { display: contents; } … .qd-o1 {order:1} .qd-o2 {order:2} .qd-o3 {order:3} }`

So between 900 and 1100 px the grid stays two-column, **but** the `qd-col` wrappers dissolve. Request (`qd-o1`) lands in the 2fr cell and Conversation (`qd-o2`) drops into the 1fr cell. That is a bug, not a design choice. The CSS comment itself says the columns should only dissolve on the single-column tier.

## What to build
1. **Fix the band.** Columns dissolve (`display: contents` + order) **only when the grid really is one column**. Pick whichever is cleaner: scope the dissolve rule to the same breakpoint where the grid is 1-col, or keep `.work-area` from winning below 1100 px. Above that tier, the quote page keeps the JSX structure: **left (wide) = Request → Conversation → Proofs → …; right rail = Journal, Workflow, Pricing, Share & payment, Internal notes …**, exactly like the order page.
   - Single-column tier (narrow window or phone): order stays Request → Conversation → Pricing → everything else, all full width.
2. **Thread parity with the order page.** The quote thread container (`space-y-3 max-h-[60vh] overflow-y-auto pr-1`, ~line 1310) gets the same height rule the order thread gets in admin detail views: `max-height: min(70vh, 820px)`. Bubbles go to `max-w-[85%]` like the order page (internal notes, initial submission and messages alike). Keep the thread **scrolled to the newest message** on load, with the scroll position preserved when the user scrolls up.
3. **"Expand" for long threads (small, quiet).** Put a ghost icon button (`Maximize2`, tooltip "Read full conversation", aria-label) in the Conversation card header, next to the count chip. It opens a right-side Sheet at about 720 px wide (full screen on mobile). The sheet shows the same thread at full height, readable at a 65–75 character line length, with the same composer underneath so staff can reply without closing it. Esc closes it. Reuse the existing thread rendering (`groupThreadEvents` / `ThreadEvents` / `RichTextRenderer`). No second thread component. Use the same Expand on the order page's "Customer messages" card for parity. If it's a 5-minute add there, do it; if not, skip it and say so.
4. **Guard.** Add a short comment block in `styles.css` above the rules ("qd-col only dissolves when the grid is single-column; see QD-LAYOUT-2"), and add a test or a lint-style check if the repo has a CSS/layout test pattern. If it doesn't, skip the test and say so.

## Don'ts
- Don't change what's inside the cards (fields, copy, CC block, buttons), the Precedents strip, or any data and RPCs.
- Don't touch the order page layout except the optional Expand in step 3.
- Tokens only. Keep the soft, rounded admin style. Readable contrast in dark mode.

## Verify and report
Render `/admin/quotes/<any quote with 15+ messages>` with the admin sidebar open, at **viewport widths 1024, 1280, 1440 and 1920**, plus 390 px. For each, report the Conversation card's rendered width and which column it's in (or attach screenshots). Expected: from 1280 up, Conversation sits full width under Request in the wide column. At 1024 it's either the same or the single-column stack, never the 1/3 strip. Confirm the order page is unchanged. Report: files changed, the final CSS rules, and anything you skipped.
