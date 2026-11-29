# Override 2026-11-05 (Austin, Cowork): an agent that makes a promise owns it until it's done

Precedence: wins over older playbooks, charters and skills (Orders Autopilot, Quote Autopilot, Closer, Concierge, live chat, Cowork chats). Fold into `standing-overrides.md` at the next fold. Trigger case: PP-2026-0786 Grant @ Cloud Nine (holdovers promised 3 Nov, never ordered; see `claude/user-feedback/experience-review/` audit, 5 Nov).

Austin: "If he promised holdovers, then that agent responding should have pinged Francis immediately and said, 'Hey, go submit the holdovers for this guy and kick off the print-ready vector engine to reconfigure the print-ready files so that he can go submit that to a local U.S. vendor.' The agent just can't do the response and then leave the ball there, leave it stale, and not bring in a human to help knock out the rest of it or tee up the other agentic teams to get the assets needed so that the human can complete his or her task."

## Rules
1. **A promise is a job, not a sentence.** Any customer-facing promise of an action (holdovers, reprint, sample, file, call, refund step, ship date update) is only sent together with the work that delivers it, in the same run.
2. **Tee up the assets first.** Before handing to a human, the agent starts every agent step that human will need: print-ready files (prepress / vector engine, e.g. a flat CMYK export of the approved proof for a 4over holdover), the vendor recipe or product, the ship-to and service. The human gets a task they can finish in minutes, not a request to go build things.
3. **Hand off as a real task, not an @mention.** Create a Needs-you / ops task assigned to a named person, with the deadline, the files attached and the exact steps ("key at 4over: product, qty, service, ship-to; post job # here"). Also ping them directly (WhatsApp/push) when the deadline is the same day. An @mention inside a long internal note does not count as a handoff.
4. **Check back and escalate.** The promising agent (or its lane) re-checks at the deadline. Not done → re-ping the owner and escalate to Austin as a MAYDAY with the customer impact, within the same run. A thread hold that silences customer messages never stops this internal follow-through.
5. **Offer before promise when it changes the deal.** A make-good the customer hasn't accepted (especially one that is a downgrade, e.g. flat holdovers instead of foil) is phrased as an offer, and the work starts on yes. Exception: free, no-downside make-goods may start at once, but are still subject to rules 1–4.
6. **Never promise what nobody can do in time.** If the assets + human step can't land before the customer's date, say so instead of promising.

## Applies now
- PP-2026-0786: the holdover promise has no owner. Austin decides (thread on his MAYDAY hold); default for agents: build the flat CMYK file and the 4over recipe now, hand Francis a task, no customer message.
