# INBOX-THREAD-MATCH-1 · Customer replies must land on their quote/order thread

## Problem (real case, PP-2026-1057)
- A customer's order account email is lnelson@gpfundsolutions.com. She writes from lnelson@gpfs.com.
- Staff emailed her from Gmail, so her replies came in with no `order-<uuid>@inbound` address.
- The inbound router sent every reply to `ticket-new`: 10 separate support_tickets, all `new`, `linked_order_id` null, never shown on the order, the Reply Responder or the Today board.
- A delivery-date question sat unread for 26 hours.

## Verify first
Read the existing inbound email handler, the `ticket-new` route, `inbound_email_log`, `support_tickets` (`linked_order_id`, `support_intent`, the `weak:reply_subject` detection already there) and the `order-`/`quote-` routes. Extend what exists; don't build a parallel router.

## Build
1. **Thread match before opening a ticket.** For mail arriving at `ticket-new`, try to attach it to an existing open quote or order, in this order:
   a. In-Reply-To / References match an rfc_message_id we sent or logged (order_messages, quote_messages, support_messages, inbound_email_log).
   b. The sender's email matches the order or quote customer email, payer_email, or any address on an earlier inbound message already linked to that order or quote.
   c. The sender's domain (not a free-mail domain like gmail, outlook, yahoo, icloud) matches the customer's or payer's domain, or an earlier linked sender's domain, AND the normalised subject (strip RE:/FW:) matches a subject we've used with that customer. Only one open order or quote may match; if two or more do, don't guess.
   When matched: post the message into that order or quote thread exactly as the `order-`/`quote-` routes do (same notifications, Reply Responder, Today board). Log `route_type = 'order_matched'` / `'quote_matched'` with the match reason. Don't open a new ticket.
2. **Same-thread dedupe.** If it isn't matched to an order or quote but the same sender already has an open ticket with the same normalised subject, append to that ticket instead of opening a new one.
3. **Unanswered alarm.** Any customer-class ticket still `new` with no staff reply after 4 business hours (customer's local time, Mon–Fri) goes on the Today board in the Austin lane, priority 2: "Unanswered customer email: <first name> @ <company>, <subject>", with a link to the ticket.
4. **Order contacts.** When a matched message has people on CC from the customer's domain, store them on the order or quote as contacts (name + email) so outgoing replies can CC them. Show them on the admin order and quote page under the customer.

## Out of scope
No changes to outgoing email templates, Stripe, pricing or the one-voice holds. No publish; Austin publishes.

## Done when
- Replaying the 16 Nov message (inbound_email_log 2623382a-3f6c-499f-b863-d31bdffd9136) through the matcher in a dry run attaches it to order 57dba391-8550-4ff9-a92e-18c49f068fe4 by rule (b) or (c).
- A gmail.com sender with a matching subject does NOT get matched by domain.
- Report the match counts the new logic would have made on the last 14 days of `ticket-new` traffic (dry run, no writes).
