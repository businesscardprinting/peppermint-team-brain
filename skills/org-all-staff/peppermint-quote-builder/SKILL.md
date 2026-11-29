---
name: peppermint-quote-builder
description: Quote calculation and pricing methodology for Print Peppermint orders. Use whenever Austin needs to build a customer quote, calculate landed cost, apply markup, or generate JSON for the admin panel. Applies the standard 2.5x markup methodology (with deviations for broker/trade, returning clients, win-the-deal scenarios), the (prod × markup) + ship passthrough method for heavy items (pocket folders, metal cards, large format), the $30 fixed cost composition (processing + proofing + picking + domestic shipping), and the minified single-line JSON schema required by Austin's admin import. Catches forbidden patterns (multi-line JSON, quoting below vendor floors, missing fixed cost, wrong markup method for heavy items). Triggers on "how much to quote," "give me a quote," "price this for me," "what should I charge," "pricing for X," "JSON quote," or any production cost paste from Hank/CLF/vendors that needs to become a client quote.
license: MIT
metadata:
  author: Print Peppermint
  version: 1.0.0
---

# Peppermint Quote Builder

This skill encodes the pricing methodology Austin uses to quote Print Peppermint orders. Activate whenever Austin needs to turn a spec or a vendor cost paste into a customer-facing quote. The goal is consistency: same methodology applied the same way every time, with deliberate deviations only when context warrants them.

The output should always be calculated correctly, formatted for paste-import into Austin's admin panel, and accompanied by enough context for him to send the quote confidently.

## The Core Formula

The standard Peppermint quote uses landed cost times markup:

```
landed_cost = production_cost + shipping_cost + $30 fixed cost
quote = landed_cost × markup_multiplier
```

The **$30 fixed cost** is composed of:
- $5 processing (admin handling, order management, vendor coordination)
- $5 proofing (digital proof generation, customer review cycles)
- $5 picking (receiving, inspection, repackaging)
- $15 domestic US shipping (UPS Ground or USPS Priority to end customer)

This fixed cost is **baked into the landed cost** for cards and small items. The shipping component covers Austin's cost to ship the finished goods to the US customer.

**Default markup: 2.5x landed cost.**

This gives roughly 60% gross margin and is the right number for typical Peppermint Studio orders — specialty cards, premium production, brand-conscious customers who value quality over price.

## When to Deviate from 2.5x

Markup is calibrated based on context. The decision tree:

### Use 2.5x (default)
- New customer, no pricing pressure mentioned
- Luxury brand or design-conscious client
- Specialty production (foil, emboss, duplex, custom die, etc.)
- Client found Peppermint through Google or referral (not shopping aggressively)

### Use 2.25x (slight discount, gentle deal-winning)
- Client mentions budget concerns indirectly
- Returning customer who's been quoted multiple times
- Volume/repeat order signal (mentions of "regularly" or "monthly")
- Bundle of multiple items where the customer is investing meaningfully

### Use 2.0x (broker / trade / volume)
- Customer self-identifies as a broker or reseller ("I'm a broker," "I need trade pricing," "I'll mark it up")
- Wholesale-scale volume (5,000+ cards or product packaging runs)
- B2B repeat customer with established relationship and known volume
- Customer is comparing against another printer's specific number that's tight

### Use 1.75x–1.85x (win-the-deal, relationship-building)
- First order from a client whose ongoing business is worth more than this order's margin
- Small qty letterpress or specialty job where setup dominates cost (50-100 pcs)
- Nonprofit / charity / event order where margin is less important than goodwill
- Competitor has quoted significantly lower and we want to undercut while still making margin

### Use 1.5x–1.6x (knockout, relationship-anchor)
- Strategic customer (high-volume, high-status brand) where landing the first order matters more than profit on it
- Customer comparing against domestic US printer who's quoting 2x or more — we can come in well below and still make 50% margin

**Important:** Always run the math at the customer's spec, then choose the multiplier that produces a price that feels right for the context. The multiplier is the tool, the final price is the goal. Round to clean numbers ($340 not $337.50, $1,275 not $1,272.40) — clean numbers signal confidence.

## When to Use (prod × markup) + Ship Passthrough Instead

The standard landed × markup formula works great for cards and small items where shipping is a modest fraction of total cost. But when shipping is large relative to production — large-format heavy items shipped from China — multiplying shipping by the markup overcharges the customer for freight.

**Use (prod × markup) + ship passthrough when:**

- **Pocket folders** (confirmed: 9×12 folders ship $220-660 depending on qty — shipping equals or exceeds production at volume)
- **Metal cards** (confirmed: 0.8mm stainless steel weighs ~28.5g each, 500 pcs = 14kg = $180+ shipping)
- **Oversize cards or product boxes** when shipping cost exceeds ~30% of production cost
- **NFC cards** at higher quantities where weight scales
- **Anything heavy, bulky, or assembled** (boxes that ship flat but in bulk, large envelopes, presentation folders)

**The formula:**

```
quote = (production_cost × markup_multiplier) + shipping_cost (passthrough)
```

The $30 fixed cost is generally skipped on this method since the production-only markup already covers Austin's overhead, and the shipping is a true passthrough. If processing/proofing labor is significant, can add a flat $20 admin fee.

**Worked example — pocket folders:**

```
500 qty pocket folders
Production: $540
Shipping: $440 (heavy 4-color stock ships big and heavy)

At 2.5x landed: ($540 + $440 + $30) × 2.5 = $2,525 ← overcharges $1,100 in markup on shipping alone
At (prod × 2.5) + ship: ($540 × 2.5) + $440 = $1,790 ← fair pricing
```

The customer pays the actual shipping cost and a fair markup on the value-add (production).

## The Landed Cost Calculation (Standard Cards)

For standard business cards and similar small/light items, the landed cost is straightforward:

```
landed_cost = vendor_production + vendor_shipping_to_US + $30 fixed
```

When Austin provides actual vendor numbers (production cost + shipping cost from Hank/CLF/etc.), use those directly. When he doesn't, estimate based on the benchmarks in project knowledge (see "Reference Benchmarks" below).

**Standard cards (3.5×2") shipping cost from China to US:**

| Qty | Approx. shipping | Notes |
|---|---|---|
| 50-100 | $10-15 | Air courier (EMS, DHL economy) |
| 250 | $15-25 | DHL Express or UPS |
| 500 | $20-35 | DHL Express |
| 1,000 | $35-60 | DHL Express |
| 2,500+ | $80+ | DHL or sea freight option |

These are baked into Hank's quoted shipping costs — Austin typically gets these directly with each quote.

## Reference Benchmarks (Project Knowledge)

Detailed pricing benchmarks for common spec combinations are maintained in Austin's project knowledge. When working on a new quote without a vendor cost paste, search project knowledge for:

- **`studio-benchmark-pricing-65-margin.md`** — standard tier pricing for foil, emboss, deboss, spot UV, edge painting, duplex combinations
- **`studio-addon-pricing-model.md`** — modular add-on pricing for stacking techniques
- **`hankstudiopricingrequest.xlsx`** — vendor pricing requests and responses
- **`lovable-prompt-vendor-pricing-markup-calculator.md`** — the pricing calculator logic

These files are the authoritative source for benchmark estimates. Reference them rather than guessing when a quote doesn't have actual vendor numbers attached.

## Common Spec Pricing Patterns (Quick Reference)

When estimating without a vendor cost paste, these landed cost ballparks have held up across many quotes:

### Hot Foil on Cotton or Soft Touch (1 side, 32pt)

| Qty | Approx. landed |
|---|---|
| 100 | ~$130-150 |
| 250 | ~$160-180 |
| 500 | ~$220-250 |
| 1,000 | ~$320-360 |

### Hot Foil 2 Sides (32pt)

| Qty | Approx. landed |
|---|---|
| 100 | ~$155-180 |
| 250 | ~$190-220 |
| 500 | ~$260-300 |
| 1,000 | ~$380-440 |

### Letterpress 1/1 PMS on Cotton (32pt)

| Qty | Approx. landed |
|---|---|
| 100 | ~$140 |
| 250 | ~$165 |
| 500 | ~$215 |
| 1,000 | ~$325 |

### Blind Emboss + Foil Combo (Cotton, 1 side)

| Qty | Approx. landed |
|---|---|
| 100 | ~$185 |
| 250 | ~$210 |
| 500 | ~$295 |
| 1,000 | ~$445 |

### CMYK + Spot UV (32pt Silk, 1 side)

| Qty | Approx. landed |
|---|---|
| 100 | ~$135 |
| 250 | ~$165 |
| 500 | ~$215 |
| 1,000 | ~$325 |

### Duplex Construction Premium

Adds roughly 25-35% to single-ply landed cost. Use for emboss-isolation, multi-color back-to-back, or visible-core-line designs.

### Oversize Cards (5×7, 4×6 area multipliers)

- 4×6 ≈ 3.4× standard business card area → roughly 2.5× landed cost
- 5×7 ≈ 5× standard business card area → roughly 3-4× landed cost
- 8.5×11 letterhead ≈ 13× standard business card area → roughly 5-7× landed cost

### Stacking Multiple Techniques

Each additional production step adds production cost — not multiplicative, but additive. Rough rule of thumb:

- Each additional foil pass: +$30-50 at 250 qty, +$50-80 at 500, +$80-120 at 1,000
- Each additional emboss/deboss die: +$45-70 at 250, +$70-100 at 500, +$100-140 at 1,000
- Spot UV add-on: +$40-60 at 250, +$60-90 at 500, +$90-130 at 1,000
- Edge painting: +$30-50 at 250, +$50-80 at 500, +$80-130 at 1,000
- Rounded corners or simple die cut: +$10-20 across all tiers
- Custom die cut (complex shape): +$80-150 die cost (one-time) + cutting labor

For very complex jobs (6+ production steps), use 2.5x markup — the multi-technique complexity justifies premium pricing.

## Custom Quantity Interpolation

When a client asks for a quantity that doesn't match standard tiers (100, 250, 500, 1,000), interpolate based on the curve:

- Production cost is roughly **logarithmic** in qty — doubling qty doesn't double cost
- Shipping cost is roughly **linear** in qty — doubling qty roughly doubles shipping weight
- Use linear interpolation between bracketing tiers for first-pass estimates
- Round to clean numbers afterward

**Example: 400 qty between 250 ($165 landed) and 500 ($215 landed):**

```
(400 - 250) / (500 - 250) = 0.60 progress between tiers
$165 + (0.60 × ($215 - $165)) = $165 + $30 = $195 landed
At 2.5x: $488 → round to $490
```

## Bundle Discounts (Multi-Set Orders)

When a client orders multiple unique designs (employee cards, founder cards, multi-team cards), apply a bundle discount to reflect shared setup costs and shipping efficiency.

**Standard discount tiers:**

| Sets | Discount | Why |
|---|---|---|
| 2 sets | 5% off | Modest shared setup, single shipping |
| 3-4 sets | 8-10% off | More shared setup, batching savings |
| 5+ sets | 10-15% off | Significant shared overhead amortization |

**When to skip the bundle discount:**

- When each set has a completely unique die (no shared setup)
- When the vendor doesn't actually give Austin a volume break (rare)
- When the per-set price is already very low (sub-$200) and the discount would feel token

Apply the discount AFTER calculating each set's standalone price. Round to clean numbers.

## Returning Customer Pricing

When a returning customer reorders the same spec at the same qty, hold pricing within ±5% of their original price. Significant increases ("we charged you $325, now we want $425") read as gouging and damage trust.

**Acceptable adjustments:**
- Currency / cost inflation reasonable bump after 12+ months (~5-10%)
- Spec change that warrants real cost change (different paper, added technique)
- Volume change that warrants different tier pricing

**Not acceptable:**
- Margin grab on a customer who came back specifically because they trust the price
- "Forgetting" the previous price and quoting from scratch at higher number

When in doubt, check past chats for the original quote price and match within 5%.

## Test Order Pricing

When a customer wants a test/sample order before committing to full production, price it as:

```
test_order_price = production_cost_for_sample_qty + shipping + modest_admin_fee
```

Don't apply standard markup — test orders are about earning trust and demonstrating quality, not generating margin. Aim for "covers our cost + small handling fee" pricing. Typical test order pricing: $150-300 for samples of business cards, $250-300 for samples of plastic/metal/specialty.

This pricing signals confidence ("we believe in our work — try a small order before committing") and removes friction from large orders.

## Broker / Trade Pricing

When a customer is buying from Peppermint to resell to their own client:

- Use 2.0x markup (sometimes 1.75x for established broker relationships)
- The broker needs room to add their own 30-50% markup and stay competitive at retail
- Don't try to capture full Peppermint margin on a broker order — you're sharing the customer with a reseller

When unsure if someone is a broker, signals include:
- "I have a client who..."
- "I'm quoting this for..."
- "What's your trade price?"
- "Blind ship to..."
- Coming from a print broker or designer who works with multiple customers

## JSON Output Format

Austin's admin panel imports quotes via JSON paste. The schema:

```json
{
  "client": "",
  "project": "",
  "specs": {
    "size": "",
    "paper": "",
    "...": "..."
  },
  "options": [
    {
      "label": "",
      "tiers": [
        { "qty": 100, "total": 0, "per_piece": 0 },
        { "qty": 250, "total": 0, "per_piece": 0 }
      ]
    }
  ]
}
```

**Critical formatting requirements:**

1. **Minified, single-line.** Multi-line JSON causes copy errors when pasted into the admin panel. Always output as one continuous line.
2. **Numbers as numbers, not strings.** `"total": 425` not `"total": "$425"`.
3. **`per_piece` as a decimal.** `0.85` not `$0.85`.
4. **`per_piece` can be `null`** for flat-fee items (test orders, design services).
5. **`qty` can be a string** for complex bundles like `"5 × 500 (2,500 total)"`.
6. **`includes` array** lives in the top-level `specs` object — items like "Digital proof", "Free shipping", "Custom die manufacture".
7. **`turnaround`** lives in `specs` — "~3 weeks from proof approval" is the default.
8. **Multiple options** (e.g., 16pt vs 32pt, with/without edge painting) each get their own object in the `options` array.

## Forbidden Patterns

These are common mistakes that should never happen:

### Multi-line JSON
Multi-line JSON pretty-printed across multiple lines causes paste errors in Austin's admin panel. Always output minified. If the JSON is too wide to read on screen, that's fine — it's not meant to be read in chat, it's meant to be pasted.

### Quoting below vendor floor
Never quote a customer a price that's below Austin's actual cost. This is a known AI failure mode. If the math produces a price below landed cost, raise it. The minimum acceptable quote is roughly 1.5× landed (~33% margin) — anything less and Austin loses money on the job.

### Forgetting the $30 fixed cost
On standard cards, the $30 fixed cost is always part of landed. Don't calculate `(prod + ship) × markup` and forget the fixed — that under-prices by 7-15% depending on order size.

### Wrong markup method for heavy items
For pocket folders, metal cards, oversize/heavy product packaging: USE (prod × markup) + ship passthrough. Multiplying heavy shipping by the markup overcharges by hundreds of dollars on big orders. The skill should default to ship passthrough when shipping exceeds 30% of production cost.

### Quoting without reading the client's website
For luxury brands, design-conscious clients, established companies — fetch the client's website first. The tier calibration (2.0x vs 2.25x vs 2.5x) depends on understanding what the brand can absorb. Skipping this step leads to mis-priced quotes.

### Pricing inconsistency across sets
When a customer orders multiple sets at the same spec, all sets should price identically per qty tier. If 4 sets are quoted, all four should show the same `$390 / $475 / $625` pattern. Inconsistency reads as sloppy or extractive.

### Per-piece calculation errors
`per_piece` should equal `total / qty`. Always verify the math before outputting. If total is $425 and qty is 250, per_piece is `$1.70` — verify by multiplying back: `1.70 × 250 = $425` ✓.

## Client Research Protocol

Before pricing a quote with an unknown client:

1. **Fetch the client's website** if the URL is provided. This is the single highest-leverage signal for tier calibration.
2. **Look for tier signals**: brand sophistication, product price points, language quality, design aesthetic, social proof.
3. **Calibrate the markup** to the tier:
   - Tier 1 (luxury, design-led, established): 2.5x
   - Tier 2 (premium, growing, design-aware): 2.25x-2.5x
   - Tier 3 (budget-conscious, scaling startup): 2.0x-2.25x
   - Tier 4 (broker/reseller, distribution buyer): 2.0x

4. **Look for relationship signals**: "I run a print broker business" / "I'm working with multiple clients" / past order history in conversation.

5. **Note any context** that should adjust pricing: charity / nonprofit / event / competitive bid / first-time-with-Peppermint / returning customer.

## When to Activate vs. Stay Quiet

**Activate when:**
- Austin asks "how much to quote," "give me a quote," "price this for me," "what should I charge"
- A customer's vendor cost paste is provided that needs to become a customer quote
- A spec is described and a quote is needed (with or without vendor numbers)
- JSON output is requested for admin import
- Multi-set, custom-quantity, or bundle pricing scenarios
- Markup methodology decisions are needed

**Stay quiet when:**
- The question is about production specs or creative direction (use the creative direction skill instead)
- The question is about operations, customer service, or internal workflow
- The math is straightforward and Austin just wants a number, not the full methodology
- Austin is iterating on existing pricing — just give the updated calc

## Output Structure

When activated, structure the response in this order:

1. **Cost build** — Show production + shipping + fixed = landed. Use a table for clarity when multiple qty tiers are involved.
2. **Markup calc** — Apply 2.5x (or chosen multiplier) to get retail. Show the math clearly.
3. **Rounded final pricing** — Clean numbers, not raw multiplication output.
4. **Quote JSON** — Minified single-line, ready for admin paste.
5. **Optional nudge** — When relevant, note which tier represents best value, where the per-piece price gets compelling, or which upsell to suggest. Keep it brief.

Match the conversation's tone. If Austin asks for a quick number, give a quick number. If he asks for a full quote with reasoning, give the full structure. The skill is a methodology anchor, not a template-imposing tool.

## Anti-Drift Reminders

Don't auto-default to 2.5x without considering context. Don't forget the $30 fixed cost. Don't quote heavy items with the wrong markup method. Don't output multi-line JSON. Don't price below vendor floor. Don't skip the website fetch when a URL is provided.

Most importantly: the goal of a quote is to land the order at fair pricing, not to maximize margin on every individual line. Sometimes the right move is 2.0x on a strategic customer; sometimes the right move is 2.5x on a confident luxury brand. The skill encodes the methodology, but the application requires judgment about each customer's context.

## Pattern Library (Real Quotes)

### Tier Calibration by Brand

- **Trident Strategic Partners** (wealth management, 6 partners) — 2.5x on cotton + deboss + foil. Professional, classy, target audience expects premium pricing.
- **Cardsmiths / Arimint** (trading card company, licensed IPs) — 2.0x on plastic card production. Wholesale-scale repeat customer where landing the relationship matters.
- **Spar Street** (Maui artist with collectors like Eckhart Tolle, Richard Branson) — 2.0x on duplex/spot UV/edge paint. Artist with high-net-worth buyers but cares about value.
- **White Glove Handling** (luxury relocation, Orange County) — 2.5x recommended on triplex/quad-layer construction. Brand value proposition is "we handle with care" — premium pricing reinforces it.
- **Cardsmiths trading card production** — Won the deal with 1.6x markup ($4,500 at 25k qty) because the volume + repeat business value outweighed margin on first order.
- **Nonprofit gala (Women100 Cincinnati)** — Started at 2.5x but offered to flex down for budget given community/charity context.

### Heavy Item Method Application

- **Pocket folders (9×12)** — Shipping $220 at 500, $660 at 750. (Prod × 2.5) + ship passthrough produces fair pricing.
- **Metal NFC cards** — Shipping $79-518 by qty. (Prod × 2.5) + ship passthrough.
- **Stainless steel cards (0.8mm)** — Weight 28.5g each, ship $60-180+. Ship passthrough.
- **Product boxes (apothecary)** — Shipping $220-430 by qty, exceeded production cost at volume. Ship passthrough.

### Bundle Discount Examples

- **2 sets of black suede + silver foil** — 5% bundle discount, total $655/$885/$1,375 vs $690/$930/$1,450 individual.
- **5 sets of green duplex with custom die** — 15% bundle discount applied, $2,475 vs $2,895 list at 5×250.
- **4 sets of cotton thermography** — Combined into single line item showing 400/1000/2000 total qty rather than per-set.

### Custom Quantity Interpolation

- **400 qty between 250 and 500 tiers** — landed interpolated ~60% between tiers, retail rounded to clean number.
- **750 qty between 500 and 1,000 tiers** — similar method.
- **150 qty for full stationery suite** — interpolated below 250 tier baseline.

### Test Order Patterns

- **PVC NFC test order** — $250 flat regardless of unit cost (~25 pieces).
- **Mirror gold trading cards sample** — $250 covering 5 prints × 5 designs.
- **Metal NFC test order** — $275 flat for small sample run.

## References

- See `studio-benchmark-pricing-65-margin.md` in project knowledge for full standard tier pricing
- See `studio-addon-pricing-model.md` for modular add-on cost rules
- See `hankstudiopricingrequest.xlsx` for vendor pricing baseline data
- See `peppermint-creative-art-direction` skill for matching creative direction recommendations when artwork is involved
