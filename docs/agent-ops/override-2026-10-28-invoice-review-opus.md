# Override 2026-10-28: vendor invoice review runs on Opus (Austin, Cowork)

Austin, 28 Oct 2026: "I think checking invoices is a super important task, so I don't mind using the Opus most intelligent model for that."

- **Model.** Vendor invoice review (/admin/vendor-invoices and any agent reviewing a vendor invoice) uses Claude Opus 5.5 on our own Anthropic key. This is an approved exception to the cheapest-model default in `claude/policies/ai-cost-discipline.md`.
- **Budget.** About $0.50–1.00 per invoice. Hard caps: $3 per run, $25 per month (`agent_settings`: `invoice_review_max_usd_per_run`, `invoice_review_monthly_cap_usd`). Only Austin raises them.
- **Trigger.** Once per saved invoice, plus a manual re-run. No cron, no listener.
- **Rules the review applies:**
  - `override-2026-10-28-reprint-cost-split.md`
  - the Hank deal (vendor-fault reprints are free)
  - freight per-box share (usually $15 minimum)
  - ~$34.50/order US fulfilment; under 45% gross margin is thin
  - invoices need a number and date
  - confirm bank details are unchanged before paying
- **Build:** INVOICE-REVIEW-1 (`umsg_01m60ysdcje8rryq668h73qg17`). Prompt: `claude/finance/vendor-invoices/lovable-prompt-INVOICE-REVIEW-1.md`.
