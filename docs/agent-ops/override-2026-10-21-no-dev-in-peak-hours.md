# Override 2026-10-21 ~17:30 UTC (Austin, Cowork): NO development of any kind outside the morning window

Austin, after the admin went down while he was on a client call: "we did make a hard rule not to be doing development during the peak traffic time of the website. Somehow, some of the agents are breaking that."

This tightens item 6 of `override-2026-10-15-scheduled-task-cuts.md` (quiet window). Precedence: this file wins over it and over any per-job "window exception".

1. **Every Lovable send that changes code goes out only 06:00–12:00 UTC** (landed before 12:00 UTC). Build-only and no-publish jobs count too. "It's only a build" is not an exception, because the agent works on the same project and database staff are using.
2. **Outside the window, allowed:** read-only SQL, storage-only file uploads, customer messages, and a fix for a live customer dead end (lockout, broken checkout, broken order page) that same hour.
3. **Austin asking for it "now" in a chat does not open the window.** Draft the prompt, save it, and put it on a timer for 06:00 UTC. Tell him in one line that it's queued for the morning window. Exceptions need his explicit words "send it now, outside the window" for that one job.
4. **Lovable's own "Project monitoring → Try to fix" button** is a development send too. Don't press it outside the window. Austin and staff should avoid it during US hours too.
5. **Breaches found on 21 Oct:** CS-JEMM-3 (13:28 UTC, storage only: allowed), VENDOR-KEYS-CHECK-1 (13:59 UTC, code build), STAFF-ASSIST-9 (15:34 UTC, code build), and a "Try to fix these 4 Project monitoring findings" run at 17:02–17:12 UTC (not in any send log; from the Lovable editor). The two code builds and the 17:02 run would all be held under this rule.
6. Diagnosis of the 21 Oct ~17:15 UTC admin outage (Cowork): database healthy at 17:22 UTC (76/120 connections, 2 active, no locks, quote list query 0.3 ms); traffic ~20 live visitors; live build unchanged (`mvhnzx05`, no publish); no client errors logged from Austin's browser since 09:54 UTC. Not a database-size problem. Root cause not confirmed; see `claude/command-center/inbox/2026-10-21-admin-outage-diagnosis.md`.
