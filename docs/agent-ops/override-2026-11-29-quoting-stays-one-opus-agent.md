# Override 2026-11-29: quoting stays on one long Opus agent

**Austin, Claude chat (AI spend / multi-model review), 29 Nov 2026:**
"I think 1 dollar per quote versus 30 cents is justifiable especially considering the improvisational talent of one long opus agent ... since the quality and scope of incoming data into our quote form/requests varies widely from client to client ... that improvisational skill is absolutely essential for giving an effective and conversion focused response"

## The rule
1. **First quotes, revised quotes and quote replies stay on one long Opus agent session** (currently Opus 5.5) that reads the request, researches the customer, specs, prices, renders and writes the reply itself.
2. **Do not move quoting to a fixed stepped pipeline** (extract → classify → price → write across cheaper models) to save tokens. About $1 per quote is accepted; the ~$0.20–0.30 pipeline was considered and rejected on 29 Nov.
3. Reason: incoming quote requests vary widely in quality and scope, and the agent's ability to improvise is what makes the reply effective and conversion-focused.

## What this does not cover (still open, not decided by Austin)
- Cheaper models for *other* work (daily sweeps, translation, classification, Bob's routine tasks, scheduled-run read-in) are still in scope for cost savings.
- Code checks that run *after* the Opus agent has drafted (e.g. POSTURE line present, firewall words, price floor, render attached), which catch misses without replacing the agent's judgment, have been proposed but not yet approved.

## Supersedes
- The "stepped quote pipeline" recommendation in `claude/command-center/inbox/2026-11-29-multi-model-architecture.md`, for the quoting lane.
