# Override 23 Nov 2026 (Austin, Cowork): humans and agents collaborate on every thread; no "a human replied" block

Fold into the top of `standing-overrides.md` on the next board run. Newer than rule 14 of `override-2026-10-26-close-the-conversation.md` (the 6 h stand-down) and the "a human replied in the last 6 hours" Ops Bus guard.

> "I want to take this block out. I don't want to have this block of 'if a human replied, the agents can't reply, or if an agent replied, a human can't reply.' There's going to be collaboration between the human agents and the robot agents." / "I would rather we message clients slightly too much, not annoyingly and not make it crazy obvious that it's AI. Blocking an important automated reply here just because Tom responded, I think, is a little too conservative." / "Maybe we need a better way to have a pop-up notification to the agent who's assigned."

## Why
QR-2026-1998 Michelle @ Strafford Dental (logo kept going wrong; Bailey had a call with them). Tom posted the v4 tooth render 17:49 UTC. Michelle answered 18:07 UTC: "These look very good! What is the next step?" A ready buyer. The Closer drafted the answer, but the Ops Bus parked it twice ("A human replied in the last 6 hours", cmd 893101e9), so she waited 2 h+ for a next step. Austin had it sent from Cowork at ~20:35 UTC (cmd e6fa6fab).

## Rule
1. **A human post never blocks an agent from answering a newer customer message,** and an agent post never blocks a human. Humans and agents tag-team the same thread (as in the 24 Oct block). The 6 h stand-down is retired.
2. What still stops a send: a live `🤖 Thread hold` (someone is writing right now, max 30 min); a deliberate hold Austin or a teammate set; someone (person or agent) already answered the customer's latest message; a duplicate; contradicting a teammate's price, date or promise; firewall, money and other hard gates.
3. **Bias to answering.** Slightly too much contact beats a stranded buyer, as long as it isn't annoying and doesn't read as a bot. Ready-buyer questions ("what's the next step?", "how do I pay?") get answered at the normal human rhythm.
4. **Notify, don't block.** When an agent answers on a thread where a person was active in the last 6 h, it pings that person (or the assigned owner) with what it sent. Until the platform does this, the agent posts an internal note tagging them (@Tom, @Bailey, @Francis).
5. **Reply rhythm is unchanged:** target ~30 min after the customer writes, random 15–45 min, never instant. Measured last 7 days: median 38 min (p25 29, p75 50).

## Standard "what's the next step?" answer (Austin, 23 Nov)
1. Pick a quantity on the quote and pay to confirm.
2. We book the job into our press calendar.
3. Our designer starts the proof right away.
4. Once you approve the proof, you get an estimated completion date and we tell you when it's expected to ship.
5. When it's boxed up, we send the tracking number.

## Long term
Austin wants the guards reorganised and loosened overall. Platform job: `claude/agent-ops/lovable-prompt-COLLAB-1-human-post-guard.md` (queued for the next edge-function window).
