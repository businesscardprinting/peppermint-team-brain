# MOBILE-3 · Phone admin, thumb-first: nothing floats over the work, the reply box is always one tap away

BUILD only, no publish. Front end only unless noted. No AI, no cron, $0 run cost. Phone = viewport ≤ 768 px (and the installed Desk app on iPhone).

## Why (Austin, Sat 24 Oct, from his iPhone)
Screenshot attached (`qr-0540-phone.png`). From his iPhone screenshot of QR-2026-0540 (Safari, 390 pt wide, top to bottom: "Quote" header, Conversation/Details/Files pills + ⋯, a clipped "Thread hold: released" banner, Agent activity card, Agent Journal card, Conversations card, then one message half-hidden behind the bar). He needed to answer a customer from the quote page and couldn't:
- The sticky **Save draft / Resend Quote** bar (two big pills + "⌘S saves · Send emails the customer") floats over the Conversation and covers the message composer. He couldn't reply to Pablo.
- Above the messages, three full-width cards (**Agent activity (3)**, **Agent Journal**, **Conversations · 1 call · 3 open questions**) plus a clipped "Thread hold: released" banner fill the whole first screen before any message shows.
- The header says only "Quote". No customer, no number, no amount.

His bar, in his words: *"Put yourself in the mindset of the CEO on the go: in the car, walking down the sidewalk, phone in one hand, thumb only. Boom, boom, boom: all the key functions that make this business work, help close deals, move orders forward, give customers the service they deserve, answer the questions they've asked. I want it to feel like an iOS app built specifically for managing a custom high-end print business."*

This builds on MOBILE-2/2b's phone rules (screen is the surface, no card-in-card, only top bar + tab bar fixed, no floating buttons on phones, composer is one row sitting on the keyboard). Those rules were broken on the quote page by the Save/Resend bar. Fix the cause and make it impossible to regress.

## Part A · The bottom-slot law (P0, every phone screen)
1. **One bottom slot.** On a phone, at most ONE fixed/sticky element may sit at the bottom of the screen at a time, chosen in this order:
   1. keyboard open → the composer only (nothing else, tab bar hidden);
   2. a thread screen (quote, order, ticket, live chat) → the composer;
   3. a form/editor with unsaved changes → its save bar;
   4. a root screen → the tab bar.
   Build this as one shared `PhoneBottomSlot` (or equivalent) that pages register into, not per-page `fixed bottom-0` divs. Grep the admin for every `fixed`/`sticky` + `bottom-*` on phone breakpoints and move each into the slot or remove it.
2. **Content is never under the slot.** The scroll area always has bottom padding = slot height + `env(safe-area-inset-bottom)`, measured live (ResizeObserver), so the last message, button or field can always be scrolled into view and tapped.
3. **No desktop hints on phones.** Hide keyboard-shortcut hints (⌘S, Esc, etc.) and hover-only affordances under `(hover: none)`.
4. **Guard test:** a Playwright/fixture check at 390×844 and 375×667 on every `/desk-preview` phone frame: (a) no two fixed/sticky elements overlap each other; (b) no fixed element covers the composer or the last content element after scrolling to the end; (c) the composer's send button is inside the bottom 25% of the viewport (thumb zone). Fails the build if broken. Add the law to `AGENTS.md` / `mem://` so future jobs keep it.

## Part B · Quote and order pages on a phone (P0)
1. **Header (top bar, one line + one sub-line):** `‹` back · **First name @ Company** (fallback: name) · sub-line `QR-2026-0540 · Quoted · $X,XXX` (orders: `PP-… · stage · ship date`). Tapping the name opens a bottom sheet with Call / Text / Email / Copy email. `⋯` at the right opens the action sheet (B4).
2. **Conversation first, composer always there.** Opening a quote or order on a phone lands on Conversation, scrolled to the newest message, with the composer docked in the bottom slot (one row: `[+]` attach / saved replies · auto-grow field · send). Typing a reply must never require scrolling past cards or dismissing anything.
   - Composer shows a tiny toggle chip above the field when relevant: **Customer** (default) / **Internal note**. Internal mode tints the field so a note is never sent to a customer by accident.
   - Send button disabled-state and "Sending…" are clear; on success the message appears instantly (optimistic) and the field clears.
3. **Context collapses to one line.** Agent activity, Agent Journal, Conversations/calls, open questions, Voice check, thread hold banners → a single horizontal chip row under the header (e.g. `3 open questions` · `1 call` · `Agents 3` · `Hold released`), each chip opening its content in a bottom sheet. A live (unreleased) thread hold shows as one slim amber line, never a card. Open questions get the red dot, everything else is quiet.
4. **Quote actions move out of the way.** Save draft / Resend Quote / Send / Revise / Convert to order / Proforma / Archive live in the `⋯` action sheet (iOS-style, large rows, destructive last, Cancel at the bottom). Exception: when the Details editor has unsaved changes, the Save bar takes the bottom slot *while you're in Details*; switching back to Conversation gives the slot back to the composer and shows a small "Unsaved quote changes · Save" chip in the chip row.
5. **Tabs** (Conversation / Details / Files) become a compact iOS segmented control under the header, not a large pill bar. Remember the last tab per page only within the session.

## Part C · Feel like an iOS app (P1, apply across the phone admin)
- **Hit targets ≥ 44 × 44 pt**, 16 px body text minimum in inputs (stops iOS zoom), no hover-only controls.
- **Bottom sheets** (vaul/Radix Drawer) with grab handle, swipe-down to dismiss, detents (half / full), for every secondary panel and menu on phones. No centred modals on phones.
- **List rows:** swipe left → **Reply** (opens the thread with the composer focused), **Snooze** (1 h / tomorrow / Monday); swipe right → **Done/Archive** where it applies. Long-press → the same actions as a sheet.
- **Large title** on root screens that collapses into the top bar on scroll; pull-to-refresh on lists.
- **Deep link `?reply=1`** on any quote/order/ticket opens it with the composer focused (keyboard up). Use it from push notifications and from list swipe Reply.
- Respect safe areas top and bottom in the installed standalone app; no element sits under the home indicator.

## Part D · "Today" = the CEO's thumb loop (P1, phone home / Today feed from MOBILE-2)
Order the feed by what makes money or keeps a promise, each row one tap to act:
1. **Customers waiting on us** (newest customer message unanswered, quotes + orders + tickets + live chat), sorted by wait time, showing first name @ company, one-line gist, wait time. Tap → thread with composer focused.
2. **Needs you** (from `/admin/agents`), each with its pick and default, Approve / Change in one tap.
3. **Ready to close** (quotes viewed or replied in the last 48 h, hot opportunity tier), with Reply.
4. **Orders at risk** (stalls, proofs awaiting approval > 12 h, ship dates in the next 3 days).
Counts in the tab bar badge = items in 1 + 2 only (cap 9+).

## Part E · Proof of work
- Add `/desk-preview` phone frames (390×844 and 375×667, light + dark, keyboard-open simulated) for: quote page (Conversation, Details with unsaved changes, action sheet open, chip sheet open), order page, ticket, live chat, Today, Quotes list with a row swiped. Fixture data only, preview host only, 404 on prod.
- Report back with screenshots of each frame, the list of every fixed/sticky bottom element you found and what you did with it, and the guard test result.
- Don't touch desktop layouts (> 768 px) except where a shared component needs a phone branch. Desktop Save draft / Resend Quote stay as they are.
- Firewall unchanged: no vendor names, costs or street addresses in any new chip, sheet or push text.
