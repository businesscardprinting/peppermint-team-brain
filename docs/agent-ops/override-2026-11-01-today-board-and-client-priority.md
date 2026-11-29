# Override 1 Nov 2026 (Austin, Cowork "today list" chat): one Today board in the admin, a daily email per person, and big clients first

Austin, 1 Nov: "Yes please start running the daily team task… build it into the TODAY page into Lovable and make the boxes tickable… same organization and function and a clear color scheme." / "I won't give them Claude seats, so assume they will never get one, so please send them an email each day giving them a summary of yesterday or days before stuff, lingering stuff, what's been carried over and their focus and tasks for the new day listed from most highest priority and time sensitive to least… this should factor in the size of the client and project, we want our high profile clients and large projects to take top priority over small orders and less sizeable customers."

## Rules
1. **The Today board at /admin/today is the team's one daily checklist** (TODAY-BOARD-1). It replaces the Claude-artifact prototype of 30 Oct. People tick items there; agents never tick, drop or reopen items, they only add and reword (`today_board_upsert_items`).
2. **No Claude seats for staff, ever.** Anything the team must act on lives in the admin or arrives by email/push, never only in a Claude artifact.
3. **Daily email per person = their slice of the board** (Taskmaster, spec `claude/team/taskmaster/00-spec.md` → "Today board"): yesterday (done + carried), lingering (carried 2+ days), today's focus in board order, link to `/admin/today#<lane>`.
4. **Priority order everywhere (board, emails, reminders, agents choosing what to do first):**
   - (a) hard time sensitivity (MAYDAY, deadline ≤ 24 h, customer waiting past target);
   - (b) client size: top clients (top 5 by lifetime spend, VIP, $5k+ lifetime, Opportunity tier A) then big projects ($1,500+ orders, $1,000+ quotes);
   - (c) deal size;
   - (d) age.
   - A MAYDAY on a small order still beats a calm item for a big client. Weights are tunable in `today_board_settings`.
5. **Pop-ups:** urgent board items (new priority 1, due time passed, carried 3+ days) go to the person as Desk app push in their working hours, max 6 a day per person (MAYDAY uncapped). Lock-screen text never carries addresses, vendor names, costs or prices.

Fold into `standing-overrides.md` at the next board run.
