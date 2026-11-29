# Override 2026-11-16 (Austin, live, after the margin program broke quote sends and checkout): **the money path is never collateral damage**

Austin (16 Nov ~08:00 UTC): "Even if we try to protect our profit margin, if we've broken the quote pages and broken the way to check out and pay, now we're making $0 … make sure it's thoroughly checked and that it doesn't happen again … the US … can get a quote, they can check out, they can make payment, and the site is absolutely stable for all the front-end users and the back admin team."

Read with `override-2026-11-16-schema-first-law.md` and `claude/incidents/quote-page-down-2026-11-15/00-status.md`.

1. **Margin and pricing guards fail OPEN for customers.** A guard error, a missing RPC or a misclassification may log, flag or alert; it may never stop a customer viewing a quote, checking out or paying. Agent sends below the floor stay blocked (that is the guard's job); customer checkout is not.
2. **Enforcement has one switch, owned by Austin.** Automatic `call_first` and any checkout lock run only while trigger `zz_margin2_quote_guard` is enabled. Nobody enables it, applies `margin-guard-2b`, `-activation` or ladder changes without Austin's explicit go in the same chat, and only after the "non-card" classifier stops flagging business cards.
3. **Every change touching quotes, checkout, payments, emails or admin badges ends with a money-path check before anyone calls it done:** quote page 200 with options, quote checkout reaches a Stripe Checkout URL (never pay), cart shipping upgrade prices load, terms evidence row lands, Ops `quote.set_options` dry-run passes. Once the STABILIZE-1 canary is live, read its last run instead.
4. **Additive hotfixes first, with the rollback written next to them** (incident doc + send log). No drops, no enforcement, no price changes as a "fix".
5. **Parked SQL is dangerous SQL.** Never apply a `.lovable/pending` file without checking it against the live function signatures and live triggers; `bundle-pick-2-gate.sql` must never be applied.
6. **Agents that hit a money-path error stop and escalate in the same run** (push + Needs you), and use the documented fallback (thread.post with prices) so customers still get answers.
