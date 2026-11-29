ADMIN-MOBILE-1 · Admin on a phone: orders list, quotes list, order detail, quote detail and Live Chat work one-handed for Austin and the team

Why: Austin, 17 Oct: "I use the admin panel side often to look up quotes or to do the live chat, which looks a little wonky... those panels in particular need to be extremely mobile-friendly and ready for me and my team to be working efficiently also on the go." The team (Austin, Bailey, Francis, Tom, Aurora) answers customers from phones between other things. Front end only: no migrations, no new tables, no RPC or RLS changes. Desktop must not regress.

Builds on QD-LAYOUT-2 (quote detail columns + Expand sheet) and LIVECHAT-SCROLL-1 (desk scroll fix), both built and not yet published. Keep their behaviour; this job is the phone tier (≤ 767 px) plus small-tablet sanity at 768.

## 0. Audit first (in your reply, then build in the same turn)
As an owner and as order_processor, render /admin/orders, /admin/quotes, an order detail with a long thread and a proof, QR-2026-1441 quote detail, and /admin/live-chat with an active chat, at 375×812 and 390×844 (light + dark). List overflow, clipped tables, tap targets under 44 px, the composer hidden by the keyboard, and anything only reachable on desktop. Fix all of it.

## 1. Admin shell on phones
- Sidebar becomes a bottom tab bar: Quotes · Orders · Chat (unread badge) · Needs you (count) · More (sheet with the rest of the admin nav). Safe-area aware.
- Compact top bar: page title, global search (quote/order number, name, email, company), and the bat-signal/notifications bell.

## 2. Orders list and Quotes list
- Rows become cards: number, first name @ company, one-line project, status chip, amount, last activity ("2 h ago"), and a dot when the customer is waiting on us. The whole card opens the detail; a long press or "⋯" gives quick actions (copy pay link, open thread, mark…), whatever already exists.
- Search sticky at the top; existing filters as a horizontal chip row (Needs reply, Hot, Waiting on proof, In production, Shipped, My items). Keep the existing filter logic and URL params.
- Infinite scroll or "Load more", no tiny pagination.

## 3. Quote detail and order detail
- Sticky header: number, customer name (CustomerLink), status chip, total, and one-tap Call / Text / Email from the record's phone and email (tel:, sms:, mailto:).
- Conversation first on phones, then a compact summary (options/prices or items/status), then the rest as collapsible sections (Journal, Pricing, Share & payment, Proofs, Files, Internal notes…). Remember which sections were open.
- Composer pinned to the bottom, above the on-screen keyboard (visualViewport aware), with the internal-note toggle, attach from photos/files, and the existing quick replies. Sending never scrolls the page away.
- Attachments and renders as thumbnails that open full-screen with pinch-zoom.
- Copy pay link / copy quote link as one tap in the header menu.

## 4. Live Chat
- Phones get two screens instead of three columns: chat list → chat. Back returns to the list with the scroll position kept.
- Chat screen: header with visitor name/email, page they're on, Call/Text if we have a number; thread; composer pinned above the keyboard; customer card and actions (Create ticket, Convert to quote, Close) in a bottom sheet.
- New message while you're elsewhere in the admin: a small in-app toast with "Open". (Phone push is a separate PWA project; don't build it here.)
- Typing and send work with the iOS and Android keyboards; no zoom on focus (inputs ≥16 px).

## Do NOT change
Data, RPCs, RLS, permissions (every staff role still sees the full thread, 14 Oct rule), the Ops Bus, agent features, desktop layouts at ≥1024 px (beyond QD-LAYOUT-2/LIVECHAT-SCROLL-1), pricing, emails. Keep the code PWA-ready (safe areas, no assumptions that break in standalone display mode), but don't add a manifest or service worker in this job.

## Verify and report
Screenshots at 375 and 390 (light + dark) of all five pages, including the composer with the keyboard open (emulated) and the Live Chat list → chat → back flow; 1280 and 1440 desktop unchanged. Confirm as order_processor (Bailey's role) as well as owner. Run the full `bun run build` (all prebuild guards plus the vite build) and fix until it exits 0. Use `Shell`/`FormMeasure` for widths and `chunkedIn()` for any `.in()` list. Report files changed and credits used.

Use existing components, tokens and patterns. If anything here conflicts with the current architecture, tell me before working around it.

BUILD only. Do not publish (Austin publishes).
