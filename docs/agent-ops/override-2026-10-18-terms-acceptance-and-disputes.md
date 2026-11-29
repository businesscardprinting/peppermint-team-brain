# Standing override · 18 Oct 2026 · Terms acknowledgement + dispute verdict (Austin, PP-2026-0681 chat)

Fold into the top of `claude/agent-ops/standing-overrides.md` on the next board run.

1. **Terms acknowledgement at every payment moment.** Austin: "at all moments of payment on our site (frontend, cart, checkout, Stripe, manual quote…) there needs to be a terms acknowledgement… just like most modern online brands… not super aggressive, we don't want to hurt conversion." Standard:
   - Stripe Checkout carries the single required "I agree to the Terms and Refund & Reprint Policy" checkbox (`consent_collection`).
   - Our own pages show one quiet notice line above Pay. There's no second checkbox when Stripe Checkout follows.
   - A checkbox appears only where payment skips Stripe Checkout. Invoices and proformas carry a footer notice.
   - Every acceptance is logged with the terms version. A logging failure never blocks a payment.
   - Build: TERMS-ACCEPT-1 (sent 18 Oct).
2. **Dispute verdict on 0681:** accept the chargeback; don't counter. Austin accepts it in Stripe himself (Stripe = Austin-only). Precedent: when nothing was produced, no proof was approved, and we acknowledged the cancellation or promised money in writing, we accept rather than counter.
3. **Comp / goodwill items are never billed later.** That includes holdovers, swaps and free extras, even if the customer cancels.
4. **Missed calls by our side must not happen again** (Austin: "that better not happen again"). CONSULT-SAFE-1 is live in the backend: every call has a named lead, staff reminders go out at 24 h, 1 h and start, a "call them at 3 min" prompt, and a possible-no-show Needs-you card at +30 min. The "Leading:" UI appears after Austin publishes.
5. **Open, Austin to decide:** add a disclosed "design and proofing fee" for cancellations before proof approval to the Terms (the TERMS-COPY job). Pick: yes, 10% when at least one proof was sent, nothing if no work started. Default if Austin is silent: include it in the Terms copy draft, but nothing is published without his publish.
