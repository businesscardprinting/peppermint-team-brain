# Lovable prompt COLLAB-1: retire the "human replied in the last 6 hours" block, notify instead

Status: drafted 23 Nov 2026 (Cowork, Austin). Queued for the next edge-function/migration window. Rule: `claude/agent-ops/override-2026-11-23-humans-and-agents-collaborate.md`.

---

Goal: humans and agents work the same quote and order threads together. Today the Ops Bus parks agent customer sends as `blocked_by_policy` with "A human replied in the last 6 hours" even when the customer wrote AFTER the human (QR-2026-1998, 23 Nov: Michelle asked "what's the next step?" 18 min after Tom's post and the agent answer was blocked twice). Remove that block and replace it with a notification.

First, find where the "A human replied in the last 6 hours" policy lives (the `agent_commands` guard / Ops Bus worker for `thread.post`, `quote.resend`, `order.post_message`) and show it to me before changing it. Don't create a parallel guard.

Decisions:
1. Delete the 6-hour human-reply block for agent sends. Keep these blocks: live thread hold by someone else; deliberate hold notes (🛑 HOLD / Austin holds); the customer's latest message was already answered by anyone after it arrived; duplicate text; firewall/money/price-raise/source-file checks.
2. Same in reverse: nothing stops a staff member posting because an agent posted.
3. When an agent customer send goes out on a thread where a staff member posted a customer-visible message in the last 6 h, notify that staff member (in-app notification on /admin and their existing notification channel) with the quote/order number, customer name and the first 200 characters sent. Also notify the thread's assigned owner if one is set. No AI calls; this is plain server code.
4. Record it: internal note on the thread "🤖 Sent alongside <person>'s post · notified <person>".

Out of scope: reply-timing rules, follow-up caps, unprompted-message limits, quiet hours. Don't touch them.

Verify: replay QR-2026-1998's case in a dry run (staff post, then customer message 18 min later, then agent thread.post): it sends and the staff member gets a notification.
