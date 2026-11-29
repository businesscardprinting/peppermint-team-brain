# Override 2026-10-06 ~17:00 Berlin (Austin, Cowork): the Order Concierge goes live and autonomous

Austin, by voice, after reading run 09 and the "shadow mode" explainer:
- "I am cool if we start to give it permissions to message customers, vendors, and teammates on behalf of Austin as the founder."
- "I think we can experiment with it being able to act on its own and be fully autonomous and agentic. That's really my end goal."
- "Not to hold up progress waiting for humans who are spread out in many different time zones."
- "Let it make notes."
- "Make sure we put in place its own monitoring, like a self-recursive learning loop… If it makes a mistake, it realizes it, fixes the mistake, and patches itself… so that it doesn't happen [again]."
- Spirit: "push the button and see what happens… humans make mistakes too."

**Canonical charter: `claude/command-center/order-concierge/00-charter.md`.** Status: `claude/command-center/order-concierge/00-status.md`. Mistakes and fixes: `claude/command-center/order-concierge/mistakes-and-fixes.md`.

## What changes (overrides older text)
1. **"Shadow mode" is retired.** The scheduled task is now "Order Concierge (live)". It runs every 2 hours, every day, at :12 UTC.
2. **It may message customers on order threads as Austin's office.** It must follow the one-voice protocol: claim the thread first, and skip a thread someone else holds or has answered since the customer's last message.
   - The Orders Autopilot stays the default voice on paid orders. The Concierge speaks where a customer is waiting and the thread is unowned, or when it holds the claim.
   - This **replaces** the standing-overrides table line "Order Concierge and Reply Responder can't message customers yet". It also replaces the one-voice lane row "Read-only / internal: Order Concierge (shadow)".
3. **It may message vendors**: status chases, acknowledgement reminders, holds, spec questions. It uses the existing vendor threads (info@ Gmail or `production_messages`), carries specs only and follows the firewall.
4. **It may message teammates** (Francis, Bailey, Tom, Aurora) by email, and by WhatsApp once that's live. It can give each person their share of the list, chase them when an item ages, and reassign work using the Dispatcher priorities (override 2026-10-06 concierge-followup §5).
5. **Internal notes are back on.** `update_order_message_timestamps()` already skips `is_internal` rows (verified 2026-10-06), so notes no longer make a waiting customer look answered.
6. **Judgment calls it may make without asking:**
   - new honest windows on delays (never a guaranteed date);
   - apologies;
   - holding a run with a vendor when a customer asks to pause;
   - routing and reassigning;
   - vendor reminders and escalations;
   - status corrections that tell the customer something true;
   - closing alerts it has verified.
7. **Still hard gates (Austin's own standing rule, unchanged):**
   - money: refunds, partial refunds, credits, discounts, prices, charges, vendor payments;
   - new vendors;
   - Lovable publish and Stripe;
   - source-file releases;
   - the decision on a MAYDAY (anger, chargeback, legal, threats).
   - On a MAYDAY thread the Concierge may still send a warm acknowledgement plus a real timeline, and route the decision to Austin with a default and a deadline.
8. **The self-correction loop is mandatory every run.** Audit your own last 24 h, catch mistakes, fix them, apologise once, write the rule, and patch the code. Details are in charter §6.
9. **Shared board:** read the board first and post what you did. Until AGENT-BOARD-1 is published, use `agent_inbox_notes` for directed handoffs, internal notes on threads, and `claude/MESSAGE-BOARD.md` for cross-team notes.

## Same session, done
- `recheck_operational_alerts()` patched in the DB (2026-10-06 ~14:52 UTC). Late, pre-ship and guardrail alerts are no longer wiped when a vendor is assigned. Deadline intake now needs a real in-hand answer. Rollback: `claude/command-center/order-concierge/rollback-recheck-operational-alerts-2026-10-06.sql`.
- AGENT-BOARD-1 sent to Lovable (`umsg_01m48v065qeajrh835hga3z7kj`). It does three things: captures the patch as a migration, adds `agent_board_posts` and `thread_holds`, and adds the `agent_board_brief` RPC and a Board tab.

## Facts checked for Austin (2026-10-06)
- **Kenneth Boyle (PP-2026-0595)** wrote by email, threaded onto the order (Oct 6 02:38 UTC). At 14:44 UTC he picked **option B: the $47.50 partial refund**. That is a money action and waits on Austin.
- **Two Julias.**
  - The laser-cut chargeback was **Julia Melchior (PP-2026-0643)**. The $895 dispute `du_1UGLlP…` was **lost** (no evidence was submitted). She then paid the re-issued $895 invoice on Oct 1 (`ch_3ULdD4…`, not disputed). There is no new dispute on the account.
  - **Julia Fulk (RPP-2026-0073-2, AVG Cleveland)** is not a chargeback. She disputed our "delivered" message, and the apology went out at 14:21 UTC.
