# Vendor RFQ etiquette · keep factories answering us (v1, 5 Nov 2026)

Austin, 5 Nov: "If they get 5, 10 quote requests a week and none of them ever materialize into an order, eventually they will start ignoring our quote request … put ourselves in the minds of the Chinese manufacturers, sales reps … some kind of rotation or some kind of verbiage like: 'if you're repeatedly not being selected, it means your price is too high. Are you willing to negotiate?'"

## How the rep sees us
A factory sales rep is paid on orders and triages dozens of inquiries a day. They answer fast when the buyer looks real (clear spec, sensible quantity, history of ordering) and when they think they can win. They go quiet when they are one of 15 names on a blast, never hear the result, and never win. Silence after a quote reads as "price shopping" — and makes their next quote lazy or padded.

## Rules
1. **Small panels, not blasts.** Max **4 vendors per RFQ**: the capability's primary + backup (from `vendor_capabilities`) + **1 rotating challenger seat** (testing/prospect, rotate so each gets a turn). Wide rounds (10+) only for a new category or when the panel has no answer in 48 h. (VENDOR-ROSTER-1 allows 8; we use 4.)
2. **Say the odds up front.** One line in every RFQ: "We are asking 3 factories; we decide within 48 hours of the last quote and tell everyone the result." Honesty beats looking like a tire-kicker.
3. **Close the loop, every time.** Within 48 h of choosing, every bidder who quoted gets a 2-line result note. Never name the winner or their exact price; give a band:
   - "Your price was within 10% of the chosen quote." / "10–25% above." / "More than 25% above." / or the real reason (lead time, MOQ, couldn't do the finish).
   - Factories rarely get this from buyers. It is the cheapest way to get sharper quotes next time.
4. **Target price after repeated losses.** A vendor that quoted 3 times without a win gets a short, respectful note, Chinese first:
   - ZH: 您好，感谢您最近几次的报价。我们这几次都选了别的工厂，主要是价格差距。下次类似的项目，如果能做到目标价 [X 美元/张，含 DDP]，我们很愿意下单试一次。您看可以吗？
   - EN: "Thanks for your last few quotes. We went elsewhere each time, mostly on price. On the next similar job, if you can hit a target of about $X/pc DDP, we'd like to place a first order with you. Is that workable?"
   - Target = the winning landed price band, rounded. Never reveal the other factory. 目标价 (target price) is normal practice in Chinese sourcing and not rude.
5. **Rest, don't burn.** Vendor with 6 RFQs and 0 wins (or 0 replies): pause 30 days (`contact_status` note "resting"), then one target-price RFQ. Still no fit → viability `no`.
6. **Give them a win.** When a new maker quotes close and communicates well, award a small real order (Austin's call on new vendors). One paid order changes the relationship more than ten RFQs.
7. **Batch, except rush.** Non-urgent RFQs to the same vendor go as one weekly bundle ("3 projects this week") instead of three emails. Rush jobs go alone, same day.
8. **Show we are real buyers.** Every RFQ carries: a visual (house rule), full spec, quantity tiers, ship-to + DDP, deadline, and one line of context ("we place small specialty orders every week; looking for long-term factory partners").
9. **No cross-contamination.** Don't put a suspected trader and its likely factory in the same round (RFIDup ↔ CARDMAKER on 2 Nov is the case that set off "you forwarded my email"). Prefer the factory.
10. **Track it.** Per vendor: RFQs sent, quotes received, wins, median reply hours, last result note sent. These live on `vendor_rfq_recipients` / the /admin/vendors RFQ tab; the result-note step belongs in the compare view (a "Close round · notify bidders" button with the band computed from landed prices).
11. Replies by email only (4 Nov override). No calls.

## Owner
Vendor-sourcing lane + the RFQ listener. Lovable work for rules 3, 5 and 10: one small job (result notes + per-vendor win rate), to send once Austin OKs.
