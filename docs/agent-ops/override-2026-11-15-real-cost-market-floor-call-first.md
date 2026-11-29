# Override 2026-11-15 (Austin, Cowork, after PP-2026-1096 sold at cost): **2.5x minimum on true landed from every source; padded freight on heavy jobs; vendor tax inside landed; never below market; call before pay at $2,000+ or when unsure; margin checked at checkout, every day, and against every vendor invoice**

v3, updated 16 Nov ~08:45 UTC (Austin's ladder decision: "Custom only"; and the 16 Nov money-path law). Read with `override-2026-11-15-way-off-price-amendment.md`, `override-2026-11-16-money-path-stability.md` and `override-2026-11-16-schema-first-law.md`. Program status: `claude/pricing/margin-program-00-status.md`.

Austin: "We need to adjust pricing no matter the source to make sure we are hitting the 2.5x at least, whether it is a self-serve page, a human quote, an AI agent quote, especially the AI agent quote because it is likely we are completely phasing out human quotes." / "Be more conservative on calculating freight costs on larger / heavier items ... add more padding ... whether coming from Hank/China or originating in USA ... and make sure we are adding the sales tax part for USA based orders." / "We should never be BELOW market and most cases we should have mid-market to luxury positioned pricing."

Applies to Quote Autopilot, Quote Closer, Staff Quote Desk, live chat quotes, Orders Autopilot, every Cowork chat that prices, and every self-serve price ladder.

**Enforcement status (16 Nov):** the rules below are agent rules now. The platform guards from MARGIN-GUARD-2/2b are installed but enforcement (`zz_margin2_quote_guard`, automatic call_first, checkout locks) stays OFF until Austin turns it on in chat, and only after the "non-card" classifier stops flagging business cards. Guards always fail open for customers (money-path law).

## 1. The floor: 2.5x true landed, everywhere
- **Minimum price = 2.5 × true landed** for every tier, every channel: AI quote, human quote, live chat, Custom self-serve page, reorder, amendment.
- Retires the lower category floors in `agent_settings.markup_floors` (reorder 1.8x, rigid low-MOQ 2.0x, packaging volume 1.4x, closing 2.2x) and the 26 Oct "~2.4x is fine in close cases" leniency. Closing discounts, codes, trade % and set discounts may never take a tier below 2.5x.
- Customer-read bands (casebook rule 14) still set the target above the floor (solo 2.5–2.8x, small business 2.8–3.2x, established 3.0–3.5x, luxury 3.3x+). Normal price shown in amendment comparisons = 3.3x.
- **Self-serve ladders (Austin, 15 Nov: "Custom only"):**
  - **Custom ladders follow the 2.5x rule on true landed** (incl. $30 fixed). First raised 16 Nov (CUSTOM-LADDER-1): Custom painted edge 250/500/1,000 → $410/$520/$700; Custom letterpress 48pt 250 one/two locations → $700/$720.
  - **Standard / Quick Ship ladders stay on the 17 Oct Quick Ship rule** (2.5 × (live partner cost + worst-case ground) × 1.0825, no $30 fixed). Austin chose to keep Quick Ship as the cheaper, fast door. Never raise a Quick Ship tier to the full true-landed rule without Austin; the weekly ladder scan reports, never changes.
  - Never lower a ladder automatically.

## 2. True landed (the number the floor multiplies)
Landed = vendor print + options + **padded** freight + import duty/brokerage allowance + **vendor sales tax** + fulfillment/handling + $30 fixed.
- **Sales tax (US-made):** the partner's returned tax, else 8.25% of print + options + raw ground. Recovered inside the print price; customers never see a tax line or the words "sales tax".
- **Freight padding (heavy/bulky: folders, boxes, packaging, bags, booklets/catalogs, notebooks/notepads, large format, metal cards at volume, anything over ~5 lb shipped):**
  - US-made: the live ground rate to the real ship-to ZIP (never the reference address) × **1.25**.
  - China/Asia-made: the vendor's freight quote (or weight × current rate if none) × **1.35**, plus a **10% of goods** duty/brokerage allowance unless the vendor quote is DDP with duty included in writing.
  - Rush/air upgrades the customer picks are priced on top at cost × 2.5, never absorbed.
  - Padding factors live in `agent_settings` and are tightened automatically by invoice calibration (§6); never loosened by hand without Austin.
- **Fulfillment / holdovers / kitting / addressing:** Suzanne's or Handy's rate card or quote, × 1.15 padding, inside landed.

## 3. Cost source: real partner price first
- For anything the US trade partner makes, use `vendor.price_lookup` / `vendor_a_landed` before quoting (PRICE-BOOK-ALL-1; live since 15 Nov: 9,195 of 9,200 partner products priced). Prices are preloaded and refreshed **monthly** (first Sunday; Austin: weekly isn't needed); the lookup goes live when a price is missing or older than 35 days, and heavy items always price ground live to the real ZIP.
- Otherwise: answered vendor quote → invoice-calibrated cost book → estimate (last resort, `cost_source: estimate` in POSTURE, and §5 applies).

## 4. Never below market
- Check 2–3 like-for-like mainstream comps on anything the market sells online. Never below the cheapest; target comp median to top (mid-market to luxury). Casebook rule 14's ceiling (≤1.5x a like-for-like comp) stays.
- Price = max(2.5 × landed, cheapest like-for-like comp, customer-read band). POSTURE adds `comps: … · position: …`. Name and ignore cheap outliers.

## 5. Call before checkout
Invite a call before checkout (and, once Austin enables enforcement, lock checkout with `checkout_mode = call_first`; the preliminary quote with prices and renders still goes out) when:
- (a) the order total (the tier the customer leans to, or the lowest tier offered) is **$2,000 or more**, or
- (b) the cost is an estimate on a non-business-card product, or
- (c) a heavy/bulky family without a high-confidence cost.
Business cards and card reorders are never "non-card". Use the call to pre-sell and steer to the build we want. Until enforcement is on, agents invite the call in the message instead of pointing these customers to checkout.

## 6. Margin checks: checkout, daily, and every vendor invoice (the learning loop)
- **Checkout:** margin snapshot on payment (passive since 16 Nov); under 1.5x → hold before keying + amendment rule; 1.5–2.5x → amber finding, Francis lane (once activation is applied with Austin's go).
- **Daily watchdog** re-checks open and recently shipped orders as real costs land.
- **Every vendor invoice uploaded** (Hank, 4over, CLF, Handy, fulfillment, freight, duties) is reconciled against what we charged for that order, component by component. Vendors entering per-job costs in the portal is not relied on; the uploaded invoice is the hard data (INVOICE-RECON-1, INVOICE-CAPTURE-1; weekly sweep `trig_01BNeBcpnUzfK5QUX8xEHFuz`).
- **Feedback into quoting:** reconciled actuals update per-family correction factors (`pricing_calibration`) that the quote engine applies to estimates and freight automatically. Quote agents read the calibration for the product family before pricing and say in POSTURE which factor they applied.
- Francis never keys a red order. Suzanne only sees her own cost line vs expected.

## Worked example
PP-2026-1096, 500 9x12 folders (US-made, heavy): print $655.15 + ground $43.68 × 1.25 = $54.60 + tax ~$57.66 + $30 = **~$797 landed** (live lookup 15 Nov) → floor 2.5x ≈ **$1,995**; comps 4over4 retail ~$1,086 → price ~$2,000–2,600; ≥ $2,000 → call first.
