# Override 2026-10-27 (Austin, Cowork): sends Austin orders himself go out

Fold into `standing-overrides.md` (top) on the next board run.

> "I'm happy we have these blocks and protections against the fully atomic autonomous teams bombarding the clients. If I manually initiate something in Claude and give the command, I don't want it to be stopped unless there's something really annoying to the client."

## Rule
1. The Ops Bus send guards (36 h follow-up spacing, 10-minute rule, follow-up caps, back-off) are for the autonomous lanes (Quote Autopilot, Quote Closer, Orders Autopilot, scheduled tasks). They stay on for those lanes.
2. When Austin personally tells a Cowork chat to send a specific customer message, that send goes out. A spacing or cadence guard alone is not a reason to hold it.
3. Still stop and tell Austin only when the send would be genuinely annoying or harmful to the customer: duplicate of something already sent, a third or more message in a row with no reply, wrong customer or files, firewall breach, a price raise after sending, or a hard gate (money, Stripe, pricing rules, source files).
4. Until the platform supports this (below), a Cowork chat whose Austin-ordered send is blocked sends the same message and attachments from info@ Gmail (Composio `GMAIL_SEND_EMAIL`, account `gmail_havel-katik`; renders via `upload_local_file` s3keys). Then post an internal `thread.post` logging it, and reject any duplicate pending command so it can't double-send.

## Why
QR-2026-1622 Adlan @ Black Oak, 27 Oct: Austin told Adlan in live chat that an email with an updated quote and renders was coming. The resend (cmd fb41058c) was blocked by the 36 h spacing guard, because the first quote went out the night before. A `blocked_by_policy` command can't be approved (`agent_commands_guard`: "only pending_approval commands can be approved"), and the chat's permission check refuses agent self-approval. Sent via Gmail instead (thread 1a17bcd4a282a2ec), several hours later than Austin promised.

## Platform fix (idea, for a Lovable prompt)
Add an `initiated_by_human` flag (or a `cowork-austin` actor with a human-confirmed marker) that skips the cadence guards but keeps the duplicate, firewall, price-raise and wrong-files checks. Alternatively, let a cadence-only block become `pending_approval` instead of `blocked_by_policy`, so Austin's one tap releases it.
