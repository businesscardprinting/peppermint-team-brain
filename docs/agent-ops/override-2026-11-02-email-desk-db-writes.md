# Override 2 Nov 2026 — Email Desk may write the email calendar (Austin)

Austin, 2 Nov (live): the Email Desk must be able to write to the database; being blocked holds up the work. He approved that day's changes live.

Rule:
- The Email Desk may retire stale campaigns, move held campaigns to new dates, add drafts with their templates, and submit campaigns that are inside the plan's rules (offers, blackout dates, EU/UK/CH consent, no delivery promises).
- Once EMAIL-DESK-ACTIONS-1 is published, it does this only through the `email_desk_*` functions (audited, undo within 7 days), never with raw UPDATE/INSERT.
- Until then: if the session's safety guard blocks a write in an unattended run, change nothing. Put the exact change list in the run's message to Austin and do it in the next live session once he approves.
- Never: Stripe, pricing, DNS, Lovable publish, deleting sends or suppressions.

Fold into standing-overrides.md at the next board run.
