# Override 2026-10-07 ~19:15 Berlin (Austin, Cowork, on Catherine @ Clyra Medical, QR-2026-1314): **4over hot foil = 500 minimum per name / per art variant; show it in the pricing**

"With 4over's hot foil products, the minimum is 500 pieces per name or per art variant. I'm not sure if she's buying one set or two or three sets. That needs to be clear, and it needs to be shown in the pricing. Otherwise, we're going to have to send this to Hank. She doesn't need to know that, but you can tell her: 'Hey, our standard product offering has this, but it requires 500 per name. For our custom shop, we can go to lower quantities, but the turnaround is 3 weeks.'"

Applies to the Quote Autopilot, the Estimating Department, the Reply Responder, the Orders Autopilot and any Cowork chat that prices or reprices a foil card. Ranks with standing-overrides.md (newest wins).

1. **Minimum 500 per name.** Every 4over hot-foil product (flat foil, 16pt/18pt silk foil, raised foil on the Quick Ship line) is made in runs of at least 500 per name / per art variant. One name = one run.
2. **Make the names explicit on every 4over foil quote.** The option name and a `Quantity` spec line say "N name(s) × 500 cards". Set `sets` = number of names (GROUPQTY-1: tier qty is the total, `sets` is the split). Multi-name: price per name, tiers in multiples of 500 per name. If you don't know how many names, ask (one question) before pricing tiers.
3. **Ladder exception.** On 4over foil builds the quantity ladder starts at 500 per name (500 / 1,000 / 2,500 per name). Never 100 or 250. This overrides the 100/250/500/1,000 ladder for this product family. (QR-2026-1314's first quote offered 100/250 on a 4over foil card: wrong.)
4. **Under 500 per name = custom shop (Hank).** Quote it as its own option, priced from the cost book or a Hank RFQ, turnaround about 3 weeks. Route the order to Hank, not 4over.
5. **Customer wording** (never name 4over or Hank, never "China"): "Our standard foil card is made in runs of 500 per name. If you need fewer, our custom shop can go lower, but the turnaround is about 3 weeks." Use it only when it matters: they asked for fewer than 500 per name, the number of names is unclear, or it's a multi-name order.

Encoded: `curation_knowledge` c7bc4319 (source `austin-cowork-2026-10-07-1314c`, austin_stated, active), `feedback_events` dacbe014 (rule_candidate), memory production-rules.

Worked example: QR-2026-1314 (Josh Kinzer, 1 name × 500, front-only copper foil, $360). The quote page was updated 2026-10-07 ~17:20 UTC to read "1 name × 500 cards" with a Quantity line and "each extra name is its own run of 500". No extra email: she is already at 500 for one name.
