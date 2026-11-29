# DESK-NAV-1 · Back and Forward inside the Peppermint Desk app (desktop window + phone)

BUILD only, no publish. Front end only. No AI, no migration, $0 run cost.

## Why (team feedback, Bailey, 21 Oct)
"The Peppermint app is amazing, love having it. If we could implement a backwards like there is in the browser, that would be huge. If you go to a different page and want to go back you don't really have that option."

## What's true in the code today
- `public/desk.webmanifest` is `display: "standalone"`, so the installed Desk window (Chrome/Edge on Mac/Windows, iPhone home screen) has no browser back/forward buttons.
- The desktop/tablet top bar in `AdminLayout.tsx` (`topBar`: SidebarTrigger · logo · "Team" … icons) has no back or forward control.
- On phones, `PhoneHeader` shows a back chevron only on pushed screens, and it navigates to a FIXED parent from `phoneTitleFor()` (e.g. always /admin/quotes), not to the page you actually came from. Quote → customer → back lands on the customer list, not the quote.
- `ShellFrame` scrolls the main pane to the top on every pathname change, so going back to a long list loses your place.

## Build
1. **One shared nav helper** (`src/lib/desk/deskNav.ts` + a `useDeskNav()` hook): `canGoBack`, `canGoForward`, `goBack()`, `goForward()`.
   - Use TanStack Router's history (`router.history.canGoBack()` / `useCanGoBack` if available in 1.170) for in-app back.
   - Forward: use the Navigation API (`window.navigation.canGoForward`) where it exists (Chrome/Edge, which is what the desktop Desk app runs on); otherwise hide Forward.
   - **Fallback when there's no in-app history** (window opened from a push notification, a deep link, or a reload): Back goes to the logical parent from `phoneTitleFor()` (quote → /admin/quotes, order → /admin/orders, etc.) instead of being disabled or leaving the app. Never navigate out of /admin.
2. **Desktop/tablet top bar (not phones).** Right after the SidebarTrigger, add two `IconButton`s, ChevronLeft "Back" and ChevronRight "Forward", same size and styling as the existing top-bar icons, with tooltips "Back (⌘[ / Alt+←)" and "Forward (⌘] / Alt+→)" (Mac vs Windows labels like the Search tooltip). Show them only when running as the installed app (`isStandalone()` from `src/lib/desk/installPrompt.ts`, or `display-mode: standalone | minimal-ui | window-controls-overlay`). In a normal browser tab the browser already has these, so don't duplicate. Forward is disabled (not hidden) when it can't go forward; Back is never dead because of the parent fallback. Respect the squeeze law: the buttons never push the title/actions into letter-wrapping; at narrow widths the "Team" label can drop before the arrows do.
3. **Keyboard + mouse in the app window.** Make sure ⌘[ / ⌘] (Mac), Alt+← / Alt+→ (Windows), and mouse buttons 4/5 trigger back/forward in standalone mode. Don't intercept them while focus is in a text field, textarea, or contenteditable (⌘[ is outdent in some editors). Don't double-navigate where Chrome already handles the key natively; test that one press = one step.
4. **Phone header.** The back chevron on pushed screens uses `goBack()` (true history) when there is in-app history, and falls back to today's fixed parent otherwise. Root tab screens stay as they are (no back chevron). No new floating buttons.
5. **Keep your place when going back.** Save the main pane's scroll position (`mainRef`) per history entry (key by the router location key / `navigation.currentEntry.key`) and restore it on back/forward (POP) navigations, after the page has rendered its list. New forward navigations (PUSH) still start at the top, as today. Check that the filters/search/tab on /admin/quotes and /admin/orders survive a back navigation; if they live only in component state, report that (don't rebuild the lists in this job).
6. **Manifest check.** `start_url` is `/admin?source=pwa` but `scope` is `/admin/`; `/admin` (no slash) is technically outside that scope, so Chrome may be ignoring the scope. Look at it in Chrome DevTools → Application → Manifest. If it warns, change `start_url` to `/admin/?source=pwa` only if `/admin/` renders the same page, and leave `id` exactly as is so existing installs keep working. Report what you found.

## Tests
- Unit-test the fallback: no history on a quote page → Back targets /admin/quotes; on /admin root → Back hidden/no-op.
- Unit-test that the keyboard handler ignores events from inputs/textarea/contenteditable.
- Unit-test scroll restore keyed by entry (PUSH resets to 0, POP restores).
- Render test: top-bar arrows appear only when standalone is mocked true, and never in the phone shell.
- Add a `/desk-preview` frame of the desktop top bar in standalone mode.

Run the full build and fix until it passes. Report what changed, which files, and test results.
