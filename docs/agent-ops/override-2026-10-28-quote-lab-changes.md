# Override 2026-10-28 (Quote Lab defaults): samples never park a deal; a promised call is a debt

Written 2 Nov 2026 by the Quote Lab run. These two proposals were on the 26 Oct Quote Lab card (`635fd01e`) and were set to default-apply on 28 Oct 07:45 UTC. Austin didn't object, and the card was later closed with the note "default applied 28 Oct". But the rules were never written into the closer card. This file is the written record. It applies to the Quote Closer (A and B), the Quote Autopilot and live chat, and it adds to closer card §5 and §6. Evidence: `claude/analysis/conversion/quote-lab/2026-10-26.md`.

**Lab change 2026-10-28: P1 · Samples never park a deal.**
- When a buyer with an open quote asks for samples, offer the free kit in the same run (closer card §6; you still need their address).
- In the same message, offer to start the proof now: "Nothing prints until you've felt the kit and approved the proof."
- Write `⏰ Promise: sample-kit check-back · due <kit delivery + 1 business day, 15:00 their time> · owner quote-closer`.
- The check-back carries one decision made easy: our quantity pick with per-card math. It does not ask "did it arrive?".
- Measured: paid14 of sample requesters, and close-given-reply.

**Lab change 2026-10-28: P3 · A promised call is a debt, with a backup caller.**
- Every `📞 Call/text requested` gets a `⏰ Promise: call · due <their stated time, else +4 business hours>`.
- If Austin hasn't confirmed the call within 4 business hours, the Taskmaster gives it to Bailey, within her normal hours (no new hours). Otherwise it sends the customer two concrete times.
- Never send "sorry, I didn't get to you" twice on one quote.
- Measured: the share of call requests that get a call within 1 business day (target ≥ 90%), and calls-requested → paid14.
