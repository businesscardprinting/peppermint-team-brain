# Standing override 2026-10-22: how a trade member's quote is presented

Source: Austin, Cowork chat, 22 Oct 2026 (Benjamin Miller / Instacre8tion): "I don't know if we should show him his pricing already with his discount in it, or if we show him the normal pricing and he has a coupon code, or if his account is just listed as a trade and it always shows the discount at checkout… I'll let you decide the best UI and UX." Claude's call, recorded here. Extends `override-2026-10-07-trade-v2.md` and `override-2026-10-09-trade-margin-first.md`. First use: QR-2026-1552.

1. **No coupon codes for trade.** The account is the discount. Options carry our regular retail prices (normal customer band) plus `landed_cost_cents` per tier; `trade_stamp_quote` sets "Peppermint Trade" and the % automatically, floor-checked at 2.4×. Checkout charges the net.
2. **The quote message shows both numbers:** the member's price first (what they pay), our regular price in brackets. The regular price is their anchor for marking up, and the email's price table (which prints regular prices) then reads consistently.
3. **Wording:** call it "your trade rate" or "trade pricing", never "discount" in customer text. The Ops Bus money-promise lint blocks "discount" on a send without an approved credit.
4. **Make it resellable:** attach one unbranded concept render the member can forward, say "ships blind" when `blind_ship_default` is on, and never put our name on anything meant for their client.
5. Ideas filed for the build (not live yet): show the trade line in the quote email table and on the quote page, and a "client price" field per tier for the member's own client view (`/c/:token`). See `claude/command-center/inbox/2026-10-22-benjamin-trade-quote.md`.
