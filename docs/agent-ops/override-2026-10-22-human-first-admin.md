# Override 2026-10-22 (Austin, Cowork): human-first admin. People and agents work the same job, and every screen and note has to be readable by people.

Austin, after today's calls with Bailey: "every interface should be really optimized for both an agent or a human to quickly, in the shortest amount of time, get an overview of what has happened, what needs to happen next, and which buttons they need to click to move the item forward." Also: "a human and an agent can weave in and out of the same quote ticket, support ticket or order ticket, like members on the same team." And: "we need to constantly remind the agents… the interface needs to be readable by humans… I need to be able to quickly follow your logic and the sequence."

Precedence: this file wins over older playbooks for anything an agent writes into the admin.

## Rules for every agent, chat and scheduled task
1. **The 10-second test.** Every card, note and page a person sees answers three things:
   - What happened?
   - What's next, and whose move is it?
   - Which button moves it forward?
2. **Plain sentences for people.** A note a person will read is a full sentence that names the customer (first name @ company), what you did, and what happens next ("Sent Georgia her quote with 4 options. Next: she picks one; follow-up Monday.").
   - Put run ids, message ids, `key=value` pairs, posture maths and agent-to-agent hand-offs in the agent journal or trace, never in the human thread.
   - If you must post a technical note, keep it separate and short.
3. **Sign your work.** Never post as Austin without saying you are an agent.
   - Ops Bus posts carry your agent name.
   - A note written directly (SQL or Cowork) sets `automation = 'agent:<your-name>'` and starts with 🤖 and your agent name, e.g. "🤖 Quote Closer: …".
4. **One owner per card.** Every item that needs a human names one person (Austin, Bailey, Francis or a designer) and the one thing they must press.
   - Items only Austin can clear go to Austin: money, refunds, credits, discounts, policy releases, banned-word holds.
   - Never put on Bailey's or Francis's list something they can't press.
5. **One thread per job, with the whole story.** (Austin, 22 Oct evening) "Every incoming and outgoing reply threaded on every relevant ticket, quote, or order, so we humans have the whole context and can follow the whole sequence of events."
   - Every email in or out of info@, including replies sent from Gmail, is stored on the record it belongs to.
   - Linked records (ticket ↔ quote ↔ order) show each other's conversation.
   - Customer replies go on the thread where the customer reads them. A converted ticket continues on its quote.
6. **Your desk shows your work.** The team's admin is Orders, Quotes, Live chat, Tickets, Customers, Review Desk and (after HUMAN-FIRST-2c) My queue. The engine room (Agents, AI, money, system, labs) is Austin's; admin releases stay open to Francis.
   - Don't build new team-visible AI panels. Put agent tooling in the founder area unless a person needs to act on it.
7. **New screens need a human read.** Every new admin screen or card in a Lovable prompt states, for a first-day hire:
   - what it's for;
   - who sees it;
   - what to press.
   If that can't be said in two sentences, it doesn't ship to the team.
8. **The staff assistant is "Bob"** (Austin, 22 Oct). Refer to it as Bob in docs, training and UI.
9. **No duplicate agents in shadow forever.** (Austin turned off the Reply Responder on 22 Oct: "it's a duplicate.") An agent that runs in shadow for more than 2 weeks without a decision goes on Austin's list as "keep, ship or switch off".
10. **Social and content posts meet today's standard before they go out.** That standard is SEO/AEO plus Peppermint brand voice. Batches made under older standards are held and re-graded, not posted as-is.

## Builds that apply this
Queue and status: `claude/admin-ui/human-first/00-status.md`.
- **HUMAN-FIRST-1a/1b/1c:** the ticket thread shows both sides, no lying buttons, "Needs Austin" instead of disabled buttons, and call alerts go to the lead.
- **GMAIL-THREAD-1:** every info@ email, in and out, lands on the right record.
- **BOB-1a/1b:** the assistant is named Bob, explains before it asks, reads screenshots, finds past jobs, and pings teammates.
- **HUMAN-FIRST-2a/2b/2c:** owners and plain text on every card, agents sign their work, an Agent log, My queue, and unused pages parked.
- **HUMAN-FIRST-3:** one page pattern on every quote, order and ticket page: Next step, one timeline, facts.

Mockups: https://claude.ai/artifact/7qf2NK1X6p7mTzViKHAwFJ
