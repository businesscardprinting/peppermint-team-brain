# QD-LAYOUT-2: quote page Conversation column (status)

Updated 14 Oct 2026, 16:20 UTC. Bailey reported it 8 Oct ("chat… now super skinny") and again 14 Oct ("can't view the chat in the quote view… can't message people only if they have an open order").

## RULE (Austin, 14 Oct). Housekeeper: fold into the top of standing-overrides; the inbox write was refused because the project is full.
Every staff role (owner, admin, designer, order_processor) sees the full quote and order thread: customer, staff, agent and internal. No role-based hiding. A thread squeezed out of view by the layout counts as hidden.

## Finding
- **Not permissions.** Bailey is `order_processor`.
  - RLS `is_staff()`, `get_quote_detail_admin` and `threadPost` all allow every staff role.
  - There is no role or sender filter on the thread; `isAdmin` gates only the Export menu.
  - Her `staff_events`: dozens of quote-page views from 8 to 14 Oct, 0 quote messages sent.
- **Cause:** CSS bug in `src/styles.css` (~2377–2384), still in HEAD. Between 900 and 1100 px of container width (a laptop with the sidebar open):
  - the `.qd-col` wrappers dissolve;
  - the grid stays 2fr/1fr;
  - Conversation drops into the 1/3 right rail.
- Converted quotes (with a linked order) are internal-notes-only by design. That's the only "order" rule, and it runs the other way from what she described.

## Done 14 Oct
- SENT QD-LAYOUT-2 ~16:16 UTC, `umsg_01m4xk7760f30b1f4q58hccfq1`, BUILD only. It covers:
  - the band fix;
  - thread height and bubble width matching the order page;
  - an Expand sheet;
  - a converted-quote "Open order thread" banner;
  - verification as order_processor.
- **Send-log row** (the log write was refused, project full): `| ~16:16 | QD-LAYOUT-2 | Cowork (Austin, Bailey quote chat) | umsg_01m4xk7760f30b1f4q58hccfq1 | BUILD, no publish |`.
- Emailed Bailey from info@ (Gmail `1a13b33e0d9fdd93`): not blocked; collapse the sidebar or zoom to 80–90% for now; live after the next publish.

## Next
1. Read the Lovable result; confirm Conversation sits in the wide column at 1024 / 1280 / 1440 / 1920 px.
2. Austin publishes (add QD-LAYOUT-2 to the publish list).
3. Reply in Bailey's thread `1a13b33e0d9fdd93`: it's live, refresh.

Ideas: an owner "view as role" preview; a weekly sweep for unsent prompts (this one sat 6 days); a staff_events canary for many views with 0 actions.
