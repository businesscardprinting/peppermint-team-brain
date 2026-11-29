# Override 2026-10-14: no listener agents; social posting is publish-only; Opus makes content

Austin, 14 Oct 2026 (verbatim):
- Vendor RFQs: "maybe we don't really need an automated listener. Maybe it's just when I come back to actually do a quote. I can query at one time, just one time: 'Hey, have any vendors replied?'"
- Social: "schedule the post and execute the post, it doesn't need a very intelligent model, and we don't need to have any listening agents looking for fucking engagement opportunities. Please, not yet." ... "that goes for all of the social channels, whether it's Pinterest or TikTok or Facebook or any of them."
- Models: "Opus needs to be the one who makes the content. He writes the script, does the storyboard, does the editing, does the animation, and does the voiceover."
- Cadence: autopilots and the Plate Room may run on a slower window ("technically, this shit was being done by a human before").

Rules (beat older playbooks, charters and task prompts):
1. **No automated vendor-reply listeners.** After an RFQ goes out, nothing polls for replies. When Austin asks ("have any vendors replied?"), one chat checks the inboxes and boards once, compares and reports. No new scheduled listener and no "vendor desk" without Austin's explicit OK.
[line removed: personal]
3. **Opus makes content**: scripts, storyboards, edits, animation, voiceover orchestration, art direction, first quotes and proofs. Routine checking, filing, posting, syncing, reminders and internal reports run on Sonnet, or as code with no model.
4. Mission-critical autopilots run on a slower timer and, once AGENT-WAKE-2 is live, are woken by the server only when `agent_gate(lane)` says there is work.
5. Before creating any scheduled task, listener or loop, follow `claude/policies/ai-cost-discipline.md`: tell Austin what it does, how often, which model, and the cost per day and per month.
