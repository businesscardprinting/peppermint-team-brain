# Guardrail strictness audit, 29 Nov 2026 (first pass)

Asked by Austin (29 Nov chat): check whether the send guardrails are so strict they stop important customer messages. Source: `agent_commands` (Lovable project 29d6005c…), last 30 days. Related rule: `override-2026-11-29-staff-gmail-fallback.md`.

## Headline
- Commands blocked by policy (30 d): 383 of ~10.4k (3.7%). Customer-message actions (order.post_message, thread.post, quote.send, quote.resend, quote.set_options): 288 blocked.
- **Most blocks are recovered:** the agent rewrites and a message goes out within 24 h in ~91% of cases. The cost is mostly delay plus extra tokens on rewrites.
- **25 blocked messages had nothing reach the customer within 24 h.** Worst lane: the lifetime cap (5 of 22).

## Blocks by category (customer-message actions, 30 d)
| Category | Blocked | Nothing sent within 24 h | Verdict |
|---|---|---|---|
| Vendor hasn't read the order back (no dates) | 62 | 3 | Keep: prevents false dates |
| Thread holds | 56 | 7 | Keep: intended; check stale holds |
| Other (mixed) | 40 | 4 | Review next pass |
| Refund / free-reprint wording without a fault verdict | 31 | 3 | Keep: money gate |
| "guarantee" (date-promise filter) | 26 | 0 | **False positive:** blocks "our quality guarantee", the phrase our own policy requires in "Included" lines |
| Lifetime cap: "4 unprompted messages already sent" | 22 | 5 | **Too strict:** blocked promised tracking (Derek, UPS 1Z…) and questions blocking production (Kermit folders, Elizabeth QR links) |
| "% off" (money promise) | 19 | 0 | **Partly too strict:** blocks trade-program text and closing discounts that are within agent authority (≤15/10/5% by customer read) |
| "credit" (money promise) | 13 | 1 | **False positive:** "credit-card size", "illustration credit", "credit line" |
| Firewall "reaches us" | 10 | 1 | **Partly false:** "your files haven't reached us" is fine; "cards on their way to us" does reveal routing (keep that one) |
| "margin" (blocked word) | 5 | 0 | **False positive:** design margins on the card |
| "estimate" (blocked word) | 4 | 1 | **False positive:** "our estimate while the press confirms" |

Non-message blocks worth a look later: render cap (150/day hit once; 6 blocks), print preflight (8, keep), invalid merge pairs (5), vendor RFQ containing selling prices (7, keep).

## Proposed fixes (GUARD-TUNE-1, not sent yet)
1. **Word filters → context filters:**
   - "credit" only near refund, account or money words, never "credit card", "credit line" or "illustration credit";
   - "margin" only near price, profit or % words;
   - "estimate" allowed;
   - "guarantee" date filter only when next to a date, shipping speed or delivery promise, never "quality guarantee".
2. **Lifetime cap:** exempt shipping/tracking updates, answers to something we promised, and questions that block production. Or raise the cap from 4 to 8 with the exemptions.
3. **Firewall:** "reached us / reach us" only blocks with shipment words (shipped, on their way, from production), not files or messages.
4. **"% off" (money; needs Austin's yes):** allow discounts within the customer-read ceiling (15/10/5%) and the trade-program wording; anything above still needs approval.
5. **Every block shows the exact matched phrase and a suggested rewrite**, and lands in a weekly false-positive report.

Send-path change: goes in the 06:00–12:00 UTC window. Item 4 waits for Austin.
