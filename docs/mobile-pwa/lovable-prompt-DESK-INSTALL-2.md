# DESK-INSTALL-2 · Make the Peppermint Desk app and its notifications impossible to miss (staff admin)

BUILD only, no publish. Front end + one read-only SQL function. No AI, no cron, $0 run cost.

## Why
MOBILE-1 shipped the installable "Peppermint Desk" app (desk.webmanifest, scope /admin/) and Web Push. The keys are live. But today **zero staff devices are registered** in `staff_push_subscriptions`, Austin included, and Francis can't find how to install. Root causes in the code:
- The only entry point is `DeskInstallCard` on the admin home. Its X sets `desk-install-dismissed` in localStorage **forever**, and its copy says "Get Peppermint Desk on your phone", so desktop users dismiss it.
- `beforeinstallprompt` is only captured while that card is mounted, so the native Install button never shows anywhere else.
- `/admin/desk-app` is static text and isn't linked from the sidebar.
- The "Turn on Desk notifications?" pre-prompt only shows once, in standalone mode, and is gone after "Not now".

## Build
1. **Capture the install prompt globally.** Add a tiny store (`src/lib/desk/installPrompt.ts`) that listens for `beforeinstallprompt` (preventDefault, keep the event) and `appinstalled` from the moment any /admin page loads (mount it in `AdminLayout`). Expose `canInstall`, `promptInstall()`, `isInstalled` (standalone display-mode or `appinstalled` fired). The DeskInstallCard and the new page both read from it.

2. **Permanent sidebar entry.** In the admin sidebar footer, just above "Sign Out", add one row for every staff role (admin, designer, order_processor, owner) that can never be dismissed:
   - Not installed → "Get the Desk app" (icon MonitorDown) → `/admin/desk-app`.
   - Installed but this device has no push subscription, or `Notification.permission !== "granted"` → "Turn on notifications" (icon BellOff) → `/admin/desk-app#notifications`.
   - Installed and push is on → hide the row.
   Same styling as the existing sidebar rows, and it must respect the squeeze law and collapsed-sidebar icon mode.

3. **Turn `/admin/desk-app` into a live setup checklist for this device** (keep the iPhone steps). There are three steps, each showing a ✓ when done:
   - **1 · Use Chrome or Edge.** Detect the browser. On desktop Firefox, say "Firefox can't install apps. Open this page in Chrome or Edge" and offer a copy-link button. On desktop Safari, say "Safari: File → Add to Dock (macOS Sonoma or later), or use Chrome".
   - **2 · Install Desk.** When `canInstall`, show a big "Install Desk" button (`promptInstall()`). Otherwise show the manual path with these exact labels. Chrome: the install icon at the right end of the address bar, or ⋮ menu → Cast, save, and share → Install page as app. Edge: ⋯ menu → Apps → Install this site as an app. If it's already installed but they're in a browser tab, show "Already installed. Open Peppermint Desk from your Dock / Start menu / Launchpad, or click Open in app in the address bar."
   - **3 · Turn on notifications** (anchor `#notifications`). Show the live state: allowed / blocked / not asked, plus whether this device is registered. Buttons: "Turn on notifications" (`enableDeskPush`) and "Send me a test" (`sendDeskTestPush`). If blocked, show: "Click the icon left of the address bar → Notifications → Allow, then reload." Below it, add a collapsible "Not seeing them?" with:
     - Mac: System Settings → Notifications → Google Chrome (and Peppermint Desk if listed) → Allow notifications on, style Alerts. Turn off Focus / Do Not Disturb.
     - Windows: Settings → System → Notifications → turn on Google Chrome (and Peppermint Desk) and turn off Do not disturb.
     - Chrome has to be running for desktop notifications. On Windows, turn on Chrome Settings → System → "Continue running background apps when Google Chrome is closed".

4. **Fix DeskInstallCard.** Change the copy to "Get Peppermint Desk on your phone or computer." On desktop with `canInstall`, show the Install button. Dismiss now hides it for 14 days, not forever (store a timestamp; treat the old `"1"` value as expired). The standalone "Turn on notifications?" pre-prompt: "Not now" hides it for 7 days, not forever.

5. **Owner/admin view of who is set up.** In `/admin/settings/notifications`, inside the team-wide section (owner/admin only), add a "Team devices" table: name, number of active devices, device labels, last delivered. Read it through a SECURITY DEFINER SQL function `staff_push_overview()` that checks the caller has the admin or owner role and returns only `user_id, full_name, device_count, device_labels, last_ok_at`. Never return endpoints or keys.

## Rules
- Keep the service worker as it is (push-only, no caching, no fetch handler).
- Lock-screen scrubbing is unchanged.
- No floating buttons on phones; the sidebar row doesn't render in the phone tab shell (phones use More → Desk app; add it there instead).

## Tests
- Unit-test the dismiss-expiry logic (old `"1"` value counts as expired; 14-day and 7-day windows).
- Unit-test the sidebar row state machine (not installed / installed + no push / all set).
- Test that `staff_push_overview()` rejects designer and order_processor roles.

Run the full build and fix until it passes. Report what changed, which files, and test results.
