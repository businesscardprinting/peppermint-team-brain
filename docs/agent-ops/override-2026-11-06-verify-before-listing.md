# Override 6 Nov 2026 (Austin, Cowork daily to-do chat): verify every item is still open before it goes on a to-do list

Austin, 6 Nov: "When I ask you for an updated to-do list, I don't want shit put on here that's already done, so you need to do a check on that before you make it."

## Rule
Before any to-do list, CEO dashboard, Today-board enrichment or daily email puts an item in front of Austin (or anyone), check that it is still open. Don't trust a carried-over board item or an earlier list.
- Refunds: check the `refunds` table (status `succeeded`) and Stripe.
- Customer replies and apologies: check info@ Gmail SENT and the order/quote thread for an outbound message after the customer's last one.
- Vendor submits: check the order timeline ("sent for production", job numbers) and vendor confirmation emails.
- Payments: check the order/quote payment status.

If it's done, drop it. If it's partly done, list only what's left (e.g. "Grant: apology sent 5 Nov; his portal note about the stale status banner is unanswered").

## Why
The 6 Nov list carried Kenneth $47.50 and Brandey $59.50 (both refunded 31 Oct), Grant's apology (sent 5 Nov 08:13 UTC), Andres's rush (holdovers submitted) and Tatcha (paid). Five dead items on a sick CEO's must-do list.

## Also
`today_board_refresh()` should auto-close these by rule (refund row succeeded, outbound message after the customer's last, vendor job submitted). Idea, small Lovable job. Fold this rule into standing-overrides at the next board run.
