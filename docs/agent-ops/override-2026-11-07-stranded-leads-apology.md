# Override · 7 Nov 2026 · Stranded leads: apology, 10% discount, never again (Austin, in chat with Cowork)

Austin's verdict, in his words: "There's a lot of money just sitting there… 49 quotes… Nobody's touched them… It should never, ever, ever happen again." / "We can apologize to them too and tell them there was a technical error… as an apology, reflect it in a discount in your offer." / "I want this in their inbox with pricing, 2D proofs, nano banana renders, the whole shebang… convert as many… into paid orders either by today or, worst case, on Monday." / "We want our customers to feel like they're dealing with humans, not AI, in as many touchpoints as possible."

## 1. Backlog QR-2026-1855 to QR-2026-1903 (leads stranded 23 Oct – 7 Nov by the converter bug)
- **Apology opener:** short and human. Say plainly that a technical error on our side kept their message from reaching us (for example: "I owe you an apology: a technical glitch on our end hid your message from us, and I only just found it"). Never mention AI or agents.
- **Apology discount:** 10% off the first order on these quotes, shown as its own line ("10% off, our apology for the wait") or built into the prices and said so. Never below the 2.0x hard floor; if 10% would cross it, give what fits.
- **Full first-quote treatment:** real prices, a Nano Banana Pro render (or a spec concept from their site or logo when there's no art), and a 2D layout when useful. Offer a quick call with Austin or Bailey on big or design-led jobs (tier A, over $1,000, multi-SKU, corporate).
- **Quote Closer:** these four went out before this rule, so add the apology and the 10% in the Closer's next touch:
  - QR-1855 Bill Young
  - QR-1866 Cassandra Cohen
  - QR-1869 Room to Rise
  - QR-1889 School Pride (the apology was already given; only the 10% is missing)
- **Goal:** every one answered on 7 Nov; push for closes by Monday 9 Nov.

## 2. Never again: lead safety net (agreed direction, being built)
1. **Ticket → quote converter (INBOX-CONVERT-FIX-1):**
   - The bug was a gate: new leads classed customer by the LLM stage never reached the convert stage.
   - Fix sent 7 Nov; it needs Austin's publish.
   - Cron every 15 min. AI runs only on new tickets, so the scan frequency costs almost nothing; cost scales with email volume, not with how often we look.
   - Model: Haiku for the first sort (spam, receipts, system mail); Sonnet or better for the "is this a quote?" decision.
2. **Gmail reconcile (to build after FIX-1):**
   - A code job, not AI, every 15 min: compare the info@ inbox (last 24 h) with `inbound_email_log`.
   - Any customer email missing from the ticket system is ingested as a ticket and goes through the same converter.
   - Catches forwarding or webhook failures.
3. **Silent-failure alarms (Needs-you plus a push to Austin):**
   - a UTC day with customer tickets but 0 convert decisions;
   - any customer-class ticket with no quote and no reply after 4 h.
4. **Humans as the backup to the agents (lead SLA ladder):**
   - 30 min after a new lead with no customer-facing reply → the agent run is fired automatically.
   - 2 h → the lead goes on Bailey's Today board (Francis outside her hours) with one tap: reply, book a call, or send a sample kit.
   - 4 h → push to Austin.
   - Big or tier-A leads get a human touch (a call offer from Austin or Bailey) after the first quote, whatever the timing.
