# Override 2026-10-08: every shipped order gets a review ask; customer-requested links go out the same day

Source: Austin, Cowork Reviews chat, 8 Oct 2026 (Victor @ The Pines Boxing Co. asked for a review link and never got the automated email). Sits under `standing-overrides.md`. Detail: `claude/reviews/00-status.md`.

## Rules
1. **Every shipped order gets an automated review request**, in a repeatable, standard way: US/CA ship + 8 days, international + 18 days, or carrier-delivered + 3 days. One reminder at + 6 days. Links stay valid 90 days. This is the `send-review-request` engine (REV-FIX-1). If it's down, that's a bug to fix, not a reason to skip customers.
2. **A customer who asks for a review link gets it the same day**, by email on their order thread (`order.post_message`), using a `review_requests` row on that order (opaque hex token, 90 days). Follow the one-voice check first. Example: PP-2026-0679, request 6db66573. Never hand out a Google review URL we don't have on file, and never a generic discount code.
3. **No review gating.** The form is open to every rating. Stars are never pre-filled. A delivery thumbs-down triggers a service follow-up, but the form stays open. The reward is the same at any rating. Rejection reasons are limited to: unrelated, abusive, personal info, spam/duplicate. Never reject for being negative.
4. **No invented reviews or testimonials anywhere.** Not in code, seed data, CSV templates, ads or social. Rewarded reviews carry a disclosure ("Received a thank-you discount for this note").
5. **Tone:** asks are warm, short and in founder voice. No emoji ladders, no popups, no star walls. Placement plan: `claude/reviews/REV-B-placements-proposal.md`.
6. **Back-catalogue asks** (orders shipped more than 45 days ago) only after Austin says yes. Until then `review_backfill_since` stays NULL.

## Cross-lane GOTCHA (8 Oct)
`send-consultation-reminders` and `send-reminders` show the same 401 pattern in the call logs as the broken review cron: the vault key is sent, but the function checks for an exact service-role match. The owning lanes (consultations, Order Concierge) should check whether their reminders have ever sent.
