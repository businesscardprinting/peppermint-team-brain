# Override 2 Nov 2026: guardrails are for the automated agents, not Austin's live directives

**Source:** Austin, in chat, 2 Nov 2026 ~18:12 UTC, after the Andres @ Dreamer Doer send (QR-2026-1710) was split and delayed by platform checks. Verbatim:
> "There doesn't need to be any delay in sending a quote with the images. They should have been sent together. Some of these guardrails we've set up, they only need to be adhered to by the automated agent groups, not when I'm giving manual directives here in real time."

Earlier the same evening: "Just post it to Andres right away, please. We need to take these blocks away. When I give you a directive, I think you can do it."

## What this means
1. **Scope of the guardrails.** The margin floor, follow-up holds, the 10-minute message spacing and wording lint exist to police the autonomous agent groups: the Quote Autopilot, the Closer, the Reply Responder and the Orders Autopilot.
2. **Austin's real-time order in chat.** When Austin gives a specific order for a named customer, price or message, the Cowork chat carries it out in full, with the images and text going together in one send. If a platform check stops it, the chat completes the action another way and leaves an internal audit note on the record: what was done, Austin's order, and the price and landed cost.
3. **Still Austin's own hands:** Stripe charges and refunds, Lovable publish, source-file releases. Firewall content (vendor names, costs, locations) never goes to customers.
4. **Product fix (logged in IDEAS-INBOX):** give the platform an "Austin directive" path so his live orders aren't stopped by agent checks, while the automated agents stay fully guarded. The fixes needed:
   - `thread.post` must accept `message_html` (it currently drops the text);
   - a working, logged price override on `set_options` / `quote.resend`;
   - a hold or spacing bypass flagged as Austin-ordered.
