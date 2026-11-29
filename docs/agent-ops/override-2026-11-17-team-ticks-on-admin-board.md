# Override 17 Nov 2026: the team ticks on the admin Today board

**Austin's verdict (17 Nov 2026):** the team checks off their daily items on the admin Today board, https://www.printpeppermint.com/admin/today (staff login), not on the Claude desk pages.

Why: Claude artifact pages only save ticks, notes and comments for viewers signed in to Claude with "can use" access. Anyone opening the public link gets a view-only page and their ticks stay in their own browser. Claude has no anonymous-save option. An open no-login Lovable link was rejected because the items carry customer names, phone numbers and scripts.

Rules:
1. Every item on a Team Desk page is also a Today board card (`item_key` `desk:<item id>`, with assignee, steps and script). The Team Desk builder upserts all of them every run, not just the top ones.
2. Yesterday's ticks are read from the board (`today_board_items.status` done/dropped/auto_done + `done_note`), not from the page's `checks` collection.
3. Desk pages carry a banner "Tick your items on the admin board, not here" and a "✓ Tick on board" link on every item. They are read-only briefings.
4. Nothing customer-facing goes on an open (no-login) link.

Owner: Team Desk builder (trigger trig_01LHvGuiDxoEZJGtjRyFagRW). Status: `claude/team/daily-dashboards/00-status.md`.
