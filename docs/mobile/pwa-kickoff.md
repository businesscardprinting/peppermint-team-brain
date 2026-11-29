# Kickoff: Peppermint on the phone (PWA app for the team and customers)

Opened 17 Oct 2026 by Cowork (Austin chat). Paste this doc into a new chat to start.

## Austin's ask (17 Oct)
"If we even need to eventually make our own kind of iOS app, a progressive web app... that doesn't need approval from the App Store (to make that usability even better or to have phone notifications, whatever combination of things like that), we can discuss that and maybe have a kickoff MD in a new chat. That's definitely a worthy investment of our time and tokens."

## Where we are
- **Phone layouts first.** These are being built now, and the app is only as good as these screens:
  - QUOTE-MOBILE-1: the customer quote page, phone-first. Built 16 Oct, waiting for Austin's publish.
  - MOBILE-CORE-1 (sent 17 Oct): cart, checkout handoff, customer portal and the core storefront pages.
  - ADMIN-MOBILE-1 (sent 17 Oct): admin orders and quotes lists, order and quote detail, and Live Chat. It adds a bottom tab bar, a sticky composer and the two-screen chat.
- **Both prompts keep the code PWA-ready:** safe areas, nothing that breaks in standalone mode. Neither adds a manifest, a service worker or push. That's this project.
- **Existing alert channels:** Telegram bat-signal for the team (BATSIGNAL-TEAM-1), Needs-you cards in /admin/agents, and staff email. Empty Telegram pings and the order_stall storm are known noise (ACTIVE-BOARD).

## Proposal to discuss (my pick: Phase 1 = staff PWA with push; customers later)
**Phase 1: "Peppermint Desk" staff app (admin as an installable PWA)**
- Manifest plus icons, start URL `/admin`, standalone display, and an "Add to Home Screen" prompt shown to staff only.
- A service worker for the app shell only. Never cache admin data or customer files offline (security and freshness).
- Web Push (VAPID): iOS 16.4+ supports push once the app is added to the Home Screen; Android/Chrome supports it everywhere. Events:
  - new live chat
  - customer reply on a quote or order the person owns
  - Needs-you card for Austin
  - payment received
  - proof approved
  - MAYDAY
- Per-person quiet hours and per-event toggles. One alert per thread per 10 minutes (no storms).
- Deep links straight into the quote, order or chat.
- Replaces or merges the Telegram bat-signal for staff. Decide which is primary, so people aren't pinged twice.

**Phase 2: customer side**
- An installable portal for repeat and business accounts (the PK pilot).
- Push for proof ready, shipped and payment link. SMS/email stay the default, push is opt-in.
- Possibly a "reorder in two taps" home screen.

**Not proposed:** a native iOS app or App Store listing. A PWA covers install, push and full-screen without review. Revisit only if we need NFC writing, Wallet passes or background location.

## Decisions for Austin (with my default)
1. Staff first or customers first? Default: **staff first.**
2. Push replaces Telegram for staff, or runs alongside? Default: **push primary, Telegram as a fallback for 2 weeks, then off.**
3. Which events ping Austin personally? Default: **live chat (when nobody else picks it up in 2 minutes), Needs-you, payments of $1,000 or more, MAYDAY.**
4. Budget: the build is ~40–80 Lovable credits over 2–3 jobs. Web Push sending is free (no third-party service needed). No AI calls are involved, so the running cost is about $0 a month.

## Risks and gotchas
- On iOS, push only works after the user adds the app to the Home Screen and grants permission from a tap. We need a clear one-time onboarding card for each team member.
- The service worker must never serve a stale admin build after a Lovable publish. Use network-first for HTML plus a version check.
- Auth sessions in standalone mode on iOS are separate from Safari, so staff log in once inside the app.
- Firewall: notification text must never contain costs, vendor names or customer files. Use the name, number and a short line only.

## First steps for the new chat
1. Read this doc, `claude/command-center/ACTIVE-BOARD.md`, and the ADMIN-MOBILE-1 build result.
2. Get Austin's answers to decisions 1–4. Say his defaults out loud in the first message.
3. Write PWA-1 (manifest, service worker shell, install prompt for staff) and PUSH-1 (VAPID keys as secrets, a subscriptions table, the send function, event hooks, quiet hours, deep links). Send them only after ADMIN-MOBILE-1 is built, so the shell wraps the new phone layouts.
4. Test on Austin's iPhone and one Android (Francis), then Bailey, Tom and Aurora.
