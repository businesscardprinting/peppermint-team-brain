# Override 2026-10-29 (Austin, Cowork chat on Alexandra @ Tatcha, PP-2026-0750): customers must hear us

**Trigger:** alexandra@tatcha.com was put on the transactional block list on 9 Oct (`resend_backfill`, reason bounce, no detail). From then on every platform email to her was silently suppressed: three order-thread replies (26, 27, 29 Oct) and the 29 Oct shipped/tracking email. The info@ forwards that were planned were never sent. She was chasing a rush job for teammates and thought we had ignored her. Resend delivered to her fine on 29 Oct. Austin: "That should have never happened. If it does, we need some kind of warning to prompt me, Bailey, or somebody to send them a text message or call them if they're not getting our emails and it's a time-sensitive project."

## Rules (in force now)
1. **A soft or unknown bounce never blocks transactional mail** (order, proof, quote, shipping, invoice). Only a hard bounce, a spam complaint or an invalid address does. Marketing rules are unchanged.
2. **If an agent sees "📭 Not emailed" or `suppressed:transactional` on a customer thread, the agent does NOT stop at a portal post.** Same run:
   - send the same message from info@ in Gmail (Composio `gmail_havel-katik`), and
   - if the job is time-sensitive (a deadline within 14 days, rush, or an unanswered customer message), raise Needs-you for Austin/Bailey with the customer's phone so a human texts or calls (Google Voice 214-702-8404).
   - "Ask Francis to forward" is not enough on its own; check it actually went out.
3. **Unblocking a customer** who is clearly reachable (they chatted, logged in, emailed us, or Resend shows a later delivery) is allowed for any agent. Delete or lift the `suppressed_emails` row and log it in the thread's internal note. Never unblock marketing unsubscribes.
4. **Ask VIP / time-sensitive customers to add info@printpeppermint.com to safe senders** when there has been any delivery trouble.

## Done 29 Oct (~21:00 UTC)
- Suppression row `36ed65f9` (alexandra@tatcha.com) deleted.
- Email sent from info@ Gmail (msg `1a18978ca7a37c9e`): teammate cards are possible; priority production + Next Day Air; 16 standard edge colours (swatch picture attached, not custom PMS); $230/name for 250 (100 costs the same, 250 minimum); 3 names $690; NDA one address +$105 = $795, three addresses +$225 = $915; in hand ~Thu 5 – Fri 6 Nov; asked about the address, edge colour and phone lines.
- App fix sent: EMAIL-DELIVERY-GUARD-1 (`umsg_01m64qnjv3fh2bmqdttgxz33cs`, build only).
- Also blocked since 9 Oct (sends suppressed): curtis@drinkhoja.com (8, last 15 Oct), steve@steveknox.us (2, last 16 Oct). For the 30 Oct deliverability audit.

Fold into standing-overrides.md at the next board run.
