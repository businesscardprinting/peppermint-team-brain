# Standing override, 2026-10-06 ~20:00 Berlin (Austin, Cowork, after Isabella @ USNDA's boss couldn't pay QR-2026-1203): **quote and pay pages stay public and shareable; whoever pays uses their own email; paying never needs a login or a code**

> "I want the payment pages, the quote pages, to be public, to be shareable, not to require a login, because essentially they're giving us money."
> "It happens all the time that a designer calls us, gets some quotes, does the conversation, makes sure we can execute their design, and then, right at the moment of payment, hands off the responsibility to the client. That's why this open, shareable link was important." (intentional, not an accident)

Incident: `claude/incidents/pay-code-2026-10-06/00-status.md`. Build: **PAYER-OPEN-1** (Lovable `umsg_01m497e9jyekpss6w79ahfzzfe`, sent 18:28 UTC).

1. **Quote and pay links are public by design.** This covers `/quote/<id>?t=…`, `/pay/quote`, `/pay/amendment` and balance links. Anyone holding the link can view and pay with no sign-in, no SMS and no email code: a client, a boss, or an accounts team.
   - Any Lovable prompt, security fix or code review that puts an auth wall, a sign-in step or a verification code in front of viewing a quote or paying is a hard fail.
   - Security work protects data and prices (staff-set price lists only), never the act of paying.
2. **The payer types their own email.** Shareable checkouts never lock the email to the requester: no `customer_email` and no `customer` on those sessions.
   - The order still belongs to whoever requested the quote, through metadata `user_id` / `quote_id`.
   - The payer is recorded beside the requester (`payer_email`, `payer_name`, `paid_by_other`).
   - The payer gets a receipt only. No account, no portal access.
   - Proofs and the order thread go to the requester.
   - The logged-in portal checkout (the owner paying for themselves) is unchanged.
3. **No phone or SMS verification anywhere for customers.** We have no SMS system. Customers sign in with an email code or link, or with Google.
4. **Stripe Link off** (Austin toggles it in the Stripe Dashboard: Settings → Payment methods → Default → Link off; Stripe settings are Austin-only). Once the email is open, a Link code can only go to the payer's own phone, but off is still simpler.
5. **When a customer says "it asked me for a code or a text at payment":** that's Stripe Link, not our site.
   - Tell them to tap "Pay without Link" (or close the box) and enter the card.
   - Or forward the link to whoever pays.
   - Never tell them to log in.
6. **Agents writing to customers:** when a designer or assistant is the contact, it's fine to say "you can forward this link to whoever's paying, no account needed."
7. **Login codes:** the sign-in box accepts 6–8 digits (AUTH-LOCKOUT-1, live).
