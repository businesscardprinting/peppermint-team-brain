# HUMAN-SEND-1 · Staff composer: humans are never blocked by agent send guards (BUILD only, no publish)

Status: NOT SENT. Written 30 Oct 2026 ~21:30 UTC (Cowork, Austin on iPhone, QR-2026-1710 Andres @ Dreamer Doer). Send in the next 06:00–12:00 UTC window. One job, this message only.

---

Fix the admin quote/order Conversation composer so a staff member's own message is never silently blocked, and fix the phone layout around it. Evidence from production on 30 Oct (Austin, iPhone, Chrome iOS, /admin/quotes/QR-2026-1710):

1. **Agent guard blocks humans.** Austin sent a message at 20:21:12 UTC (`agent_commands` thread.post, agent_name `staff`, payload.actor `human`, status done). His follow-up correction at 20:22:37 and 20:22:45 UTC came back `blocked_by_policy` with error "Another message went to this customer under 10 minutes ago" (the CLOSE-LOOP-1 10-minute rule). That rule is for agents only. Change the send guard so it never applies when `payload.actor = 'human'` (staff composer sends). Keep it for every agent actor. Add a test: a human thread.post 1 minute after another human or agent post is `done`; an agent thread.post in the same window is still blocked.

2. **Generic error hides the reason.** The composer showed "Couldn't send message. Please refresh and try again." for a policy block. When a send comes back `blocked_by_policy` (or any non-done status), show the actual reason in plain words, keep the draft in the box, and never tell the user to refresh unless the network call itself failed. If any guard still applies to humans for a good reason, show a one-tap "Send anyway" that resends with an explicit override flag (logged).

3. **Draft not cleared after a successful send.** After the 20:21 send succeeded, the same text was still in the composer an hour later (and after reopening the page). Clear the draft (editor state and any saved local draft for that thread) once the command returns `done`.

4. **Double signature.** The 20:21 message went out with "-Austin" twice (the user typed it, the composer appended it again after the link). Only append the signature when the message doesn't already end with the sender's sign-off.

5. **Editor crash.** `TypeError: Cannot read properties of null (reading 'cached')` from `getHTML` in RichTextEditorBrowser / Conversation (client_issues, 18:25 UTC QR-2026-1517 and 18:48 UTC QR-2026-1671). getHTML is being called on a destroyed or not-yet-ready editor. Guard every getHTML/getJSON call on `editor && !editor.isDestroyed`, and make send read the content safely.

6. **record_timeline 400.** `POST /rest/v1/rpc/record_timeline` returns 400 on nearly every admin quote page open today (QR-1710, 1712, 1655, 1671, 1517, 0540…). Find the argument mismatch and fix it (or the RPC), so it stops failing.

7. **iOS push check throws.** `undefined is not an object (evaluating '(await navigator.serviceWorker.getRegistration('/admin/'))?.pushManager.getSubscription')` on /admin and /admin/live-chat (Chrome iOS). Guard `'serviceWorker' in navigator` and an undefined registration before touching pushManager.

8. **Phone layout (390×844).** On the quote Conversation tab the composer sits over the thread: the last message card is cut off behind the composer, the undo/redo row floats over the thread, and the "Couldn't send" toast covers the Send button. Follow the one-bottom-slot rule (`claude/mobile-pwa` rule 10, MOBILE-3): thread scrolls fully above the composer, the latest message is visible when the page opens, toasts sit above the composer, never on top of Send.

Run the full build and the guard tests, and fix until they pass. Front end + the send-guard function only. No AI, no cron, no publish.
