# Mobile-first + Peppermint apps (PWA) · 00-status

Opened 18 Oct 2026 (Cowork, Austin chat from his iPhone, with screenshots of the Claude and Lovable iOS apps as the benchmark).

## Austin's ask (18 Oct)
- Native-iOS-quality mobile experience for the admin (him + team) and the customer portal (reorder, find orders and proofs, place orders fast).
- An installable app (PWA, not App Store) for the team, with push notifications, and possibly Slack-like messaging (threads, tagging) to replace WhatsApp. Desktop companion too.
- Later pass: does the public storefront feel app-like (Wolt / Uber Eats convenience) at a $500–$5,000 price point.
- (10:20 UTC, after live test) "Still janky, doesn't feel native, live chat really wonky, too many sticky things; maybe some very tight sticky stuff."
- (19 Oct) "Already looking a lot better… chat still a little wonky." Asked whether there's an installable iOS app; he was never prompted to install.
- (20 Oct) Works split-screen: Claude on the right half, admin on the left (Chrome or the Desk desktop app). Titles crushed to one letter per line on /admin/quotes and quote pages. Wants the admin fully optimized for every screen size (desktop reduced width, tablet, phone).
- (21 Oct) Wants Francis and the whole team on the desktop Desk app ("works a lot better, faster, cleaner"); Francis couldn't find the install prompt. Must allow desktop notifications, with instructions for turning them on.
- (21 Oct) Austin keeps asking the whole team for feedback on the admin, the Desk app and the phone version. Loop: fix it, then email the reporter to recheck. First round: Bailey (see below).

## Plan (my calls, one line why)
1. **Two installable apps, one codebase.** "Peppermint Desk" (staff, scope /admin/) now; "Peppermint" (customers, scope /account) after mockups.
2. **Push-only service worker, no app caching.** We publish several times a day; a cached admin is worse than no offline mode.
3. **No Slack clone.** Order Team tabs, @mentions, TEAM-TASKS-1 and push cover it; DMs/channels only if the team still lives in WhatsApp after a month.
4. **Customer portal = mockups first** (brand-facing). Admin = live testing (Austin OK'd).
5. Desktop: the same PWA installs from Chrome/Edge with the same push.
6. **Phone design rules (from Austin's 18 Oct test):** the screen is the surface (no card-in-card); only the top bar + tab bar are fixed; tab bar on root screens only, hidden on pushed screens and with the keyboard open; no floating buttons on phones; badges = "needs you" only, cap 9+; chat composer is one row [+][field][send] sitting on the keyboard.
7. **Squeeze law (20 Oct, half-width desktop/tablet 769–1279px):** a title is never narrower than 14rem; when title + actions don't fit, actions take their own row; layout reacts to the container width, never the viewport; no `overflow-wrap:anywhere`/`break-all` on titles. In Lovable as `mem://tech/admin/squeeze-law` + `squeeze-law.test.ts`.
8. **Setup is never a one-time card (21 Oct).** Install and notification entry points must stay reachable until they're done on that device. Dismissals expire.
9. **Installed app = no browser chrome (21 Oct).** Anything the browser gives for free (Back/Forward, keeping your place, filters surviving Back) must be built into the Desk app. Never use an unnamed Tailwind `group-hover:` inside something that can sit in another `.group` (message rows, cards).

## Shipped / sent
- MOBILE-1 (`umsg_01m56y7t8cfc0vkzyakn2t306n`): **done, commit eb517b8a, 18.1 cr.** Desk manifest (`public/desk.webmanifest`, scope /admin/), push-only SW (`public/desk-sw.js`), VAPID keys generated + set as secrets by Lovable, `staff_push_outbox` fan-out from `admin_notifications`, lock-screen scrubbing, per-person settings + quiet hours at `/admin/settings/notifications`, install page `/admin/desk-app`, "Send me a test notification". Known gaps: Austin's email/Telegram alert copies don't push; new messages on an already-claimed chat don't push; proof approved/changes requested have no alert; duplicates if someone also enabled push in the older Peppermint Team app.
- MOBILE-2 (`umsg_01m56y8ggxerkasem2v3xw5hs4`): done, commit 7f0e0e1b, 22.1 cr, published. Live test failed the feel bar; Lovable built blind (no staff login).
- MOBILE-2b (`umsg_01m578pas7fcybpcbqsn4sd413`): **done, commit a7da1989, 16.1 cr.** Edge-to-edge shell, 100dvh, tabs on root screens only, rebuilt phone live chat (keyboard-aligned auto-grow composer, "…" sheet, floating assistant moved into More), `orders.user_id` fix + schema test, terms 404 silenced, `/desk-preview` fixture gallery (18 screenshots 390×844). Unverified: real iPhone keyboard behaviour and installed standalone mode.
- 19 Oct: Austin reports the phone admin "a lot better", chat still a bit wonky → MOBILE-1/2b appear live. Told him iOS never auto-prompts; install via Safari → Share → Add to Home Screen from an /admin page.
- **ADMIN-SQUEEZE-1** (20 Oct, `main:user#00000000011839#usr:R7ZUWR6S`): **done, commit f5362521, 13.7 cr, needs Austin's publish.** Prompt `claude/mobile-pwa/lovable-prompt-ADMIN-SQUEEZE-1.md`. Root causes: `AdminPageHeader` switched to a row at viewport 640px with `shrink-0` actions and a title allowed to shrink to 0; `DetailHeaderBar` stacked tier forced nowrap + `overflow-wrap:anywhere` title; hand-expanded sidebar pushed content. Shipped: container-driven headers with title floors, quote/order header as 2 rows ≤900px (Back + icons on top, full title below, 3-line clamp), ViewAs/Ask Peppermint icon-only when narrow, Quotes "Resend today's attachments" moved to ⋯, sidebar floats over the page at 769–~1143px viewport, `.squeeze-row` on ~45 pages/desks (incl. section headers and the agent approval banner), ~30 files off letter-breaking, `/desk-preview?view=squeeze` fixture (360–1400px frames), guard tests, team training note.
- **21 Oct, team rollout (Cowork, ~07:30 UTC).**
  - Verified live: `desk.webmanifest` (name "Peppermint Desk", id/scope /admin/, standalone), `desk-sw.js` push worker, and `/api/public/team-push` returning a VAPID public key. Desktop push is supported (`enableDeskPush` works on Mac/Windows Chrome/Edge).
  - **0 devices registered** in `staff_push_subscriptions` for any staff member, Austin included. Austin has Desk installed on his Mac ("Open in app" in Chrome) but never turned on notifications.
  - Root cause Francis couldn't find it: the only install entry point is `DeskInstallCard` on the admin home; its X hides it **forever** (localStorage), its copy says "on your phone", `beforeinstallprompt` is captured only while that card is mounted, and `/admin/desk-app` isn't linked from the sidebar.
  - Emailed the setup guide from info@ to Francis, Bailey, Aurora and Tom (Gmail id `1a15d5e8abebee5a`). It covers Chrome/Edge install (address-bar icon, or ⋮ → Cast, save, and share → Install page as app), turning on notifications at /admin/settings/notifications, the test notification, Mac/Windows OS notification settings, and phone. They reply "done" once a test arrives. Michael left out (contract ended 15 Oct).
  - **DESK-INSTALL-2** sent (`umsg_01m5enw7e4fsds86dxwgx3qmea`). Prompt `claude/mobile-pwa/lovable-prompt-DESK-INSTALL-2.md`: global install-prompt store, a permanent sidebar row ("Get the Desk app" / "Turn on notifications"), `/admin/desk-app` as a live 3-step checklist, expiring dismissals, and an owner "Team devices" table (`staff_push_overview()`). Repo shows it built: commit `a1d44c2` "Built desk install & notif flow" (07:41Z); needs publish.
- **21 Oct, Bailey's feedback round (Cowork, ~09:45–10:20 UTC).** Her WhatsApp: (1) hovering a message with attachments pops image previews over the text that won't go away; (2) the Desk app has no Back like a browser. Prompts in this folder.
  - **CHAT-PEEK-1** (`main:user#00000000011891#usr:3IFDR2LQ`): **done, needs publish.** Root cause: the peek in `MessageAttachment.tsx` used unnamed `group-hover:block`, and every thread message row is also `group`, so hovering anywhere on a message opened all its image peeks, stacked over the text. Now `AttachmentPeek.tsx` (Radix HoverCard on the chip only, 450 ms delay, portal, 240 px, closes on leave/Esc/scroll/blur, one at a time, mouse devices only). Same leak fixed in Live Chat's reply/reaction buttons.
  - **DESK-NAV-1** (`umsg_01m5ey98mnf9dsfg2nr9xp953f`): **done, commit d72f5cbd, 7.6 cr, needs publish.** ‹ › after the sidebar button in the installed window only; ⌘[ ⌘] / Alt+←→ / mouse side buttons; Back falls back to the list when opened from a notification and never leaves /admin; phone back chevron uses real history; scroll restored on Back. `/desk-preview?view=topbar`.
  - **DESK-NAV-1b** (`umsg_01m5eyzdxeer6r1rnhf17a5src`): **done, needs publish.** Quotes and Orders filters, search, sort and page live in the URL (replace, 300 ms debounce, clean default URL, old param names kept), so Back lands on the same filtered list. `src/lib/admin/listUrlState.ts`.
  - Emailed Bailey from info@ (Gmail `1a15df6ac6f1f5e1`): what changed, "live when you see ‹ › top left", a 3-step recheck, keep feedback coming.
  - Found, not changed: `desk.webmanifest` start_url `/admin?source=pwa` sits outside scope `/admin/` (`/admin/` redirects to `/admin`), so Chrome likely ignores the scope and treats the whole site as in-app. Lovable offers scope `/admin`. Held: narrowing scope changes how storefront/customer links open from the Desk window, and it's no help to Bailey's ask. Decide with the customer app (scope /account).

## Bugs found 18 Oct (live)
- Orders phone list 400: `orders.customer_id` → fixed in MOBILE-2b.
- Quote pages 404 on `terms_acceptances`: silenced in MOBILE-2b; TERMS-ACCEPT-1 migration still missing from repo (terms lane).

## Cost
- $0/month run cost (Web Push via VAPID, own edge function). No AI, no cron. Lovable credits: MOBILE-1 18.1, MOBILE-2 22.1, MOBILE-2b 16.1, ADMIN-SQUEEZE-1 13.7, DESK-INSTALL-2 TBD, DESK-NAV-1 7.6, CHAT-PEEK-1 and DESK-NAV-1b not reported.

## Pending
- **Austin: publish.** ADMIN-SQUEEZE-1, DESK-INSTALL-2, CHAT-PEEK-1, DESK-NAV-1 and DESK-NAV-1b are all built and waiting. Bailey's recheck depends on it.
- Bailey: recheck after publish and reply to the 21 Oct email. Fold her reply into a CHAT-PEEK-2 / DESK-NAV-2 only if something's still off.
- Austin: in his installed Desk window, open /admin/settings/notifications → "Turn on for this device" → Allow → "Send me a test notification". On Mac, allow Chrome / Peppermint Desk in System Settings → Notifications.
- Team: follow the 21 Oct email; check `staff_push_subscriptions` (or the Team devices table after DESK-INSTALL-2) for Francis, Bailey, Aurora, Tom.
- Austin: after publish, re-check /admin/quotes and a quote page at half width.
- Austin: install Desk on his iPhone (Safari → Share → Add to Home Screen, Open as Web App on), allow notifications, press "Send me a test notification".
- Austin: screenshot/screen-record what's still wonky in phone chat (from the installed app, not Safari).
- Austin (optional): sign in once to the admin in the Claude desktop app's built-in browser so Cowork can walk half-width and phone screens itself (the Lovable preview URL returns 401 from Cowork). Every job today was built without a staff login.

## Next steps
1. After publish: check `version.json` changed, then nudge Bailey only if she hasn't replied by ~23 Oct.
2. ~22 Oct: query `staff_push_subscriptions` and nudge anyone still at 0 devices (one short email, or the sidebar row once DESK-INSTALL-2 is live).
3. After publish: verify half-width screens. If anything still squeezes, ADMIN-SQUEEZE-2 converts the remaining ~180 smaller side-by-side rows (mostly table and label/value rows) that SQUEEZE-1 left alone.
4. MOBILE-2c for chat, scoped to Austin's screenshots from the installed app.
5. Possible follow-up: iPhone standalone has no swipe-back gesture; consider an edge-swipe Back only if the team asks.
6. Customer app mockups (Design canvas), then CUSTOMER-APP-1 (settle the Desk manifest scope at the same time).
7. Storefront app-feel audit (separate pass).
8. Decide WhatsApp alert retirement after 2 weeks of push.
