# Cost book lookup (Hank's real costs). Use before every price.

The table is `cost_observations` (Lovable DB, project `29d6005c-819c-4a6e-8805-422ccd239572`). It was loaded 2026-10-05 and holds:

- **234 costed Hank orders** (`source='hank_order_cost'`, Mar–Sep 2026).
- **17 Hank vendor-quote tiers** (`source='hank_vqr_quote'`, VQR-0002/04/05/08/09/12/13).
- New vendor answers get appended here: once the RFQ-to-cost-book flow ships, when `vendor_cost` is entered; until then, the weekly calibration run adds them.

## What's in each row

- **Cents:** `production_cents` and `inbound_freight_cents`. **Landed = production + freight + $30 fixed** (the $30 isn't stored).
- **`product_family`** (one per row, in this priority order): `letterpress`, `raised_foil`, `hot_foil`, `emboss`, `spot_uv`, `painted_edge`, `thick_32pt`, `soft_touch`, `std_or_unknown`, `noncard`, `other_material`.
  - `other_material` is metal / NFC / plastic / wood. Don't use it for paper cards.
- **`spec` flags:**
  - `two_sides`, `emboss_deboss`, `duplex`, `thick_48`, `edge`, `dyed_stock`, `letterpress`, `spot_uv`, `cotton`
  - `sets` (number of names/designs on the order), `order_number` or `vqr`, `text` / `build`.
- **Quantity:**
  - On orders, `quantity` = total cards.
  - Multi-set orders (`sets` > 1) carry one Hank cost for all sets. Use them for multi-name jobs, not for single-set lookups.

## Classification caveats

- The families were set by keyword matching, not by hand. Read the best-match rows before trusting the bucket.
- A finish combination the book has never seen is low confidence. Ask Hank (`vendor.request_quote`).

## Lookup query

Set `fam`, `qty` and the flags that matter for the build:

```sql
with p as (select 'hot_foil'::text fam, 500 qty, '{"two_sides":true,"dyed_stock":true,"emboss_deboss":true,"duplex":true}'::jsonb flags),
o as (
 select c.*, (production_cents+coalesce(inbound_freight_cents,0))/100.0 + 30 landed,
  (select count(*) from jsonb_each(p.flags) f where (c.spec->>f.key)::boolean = (f.value)::boolean) match,
  abs(ln(c.quantity::numeric/p.qty)) qdist
 from cost_observations c, p
 where c.product_family = p.fam and coalesce((c.spec->>'sets')::int,1) = 1 and c.quantity between p.qty*0.6 and p.qty*1.6)
select 'bucket' k, count(*) n, round(percentile_cont(0.5) within group (order by landed)) median_landed,
 round(percentile_cont(0.25) within group (order by landed)) p25, round(percentile_cont(0.75) within group (order by landed)) p75, null::text detail from o
union all
select 'best_match', null, round(landed), null, null,
 coalesce(spec->>'order_number', spec->>'vqr') || ' q=' || quantity || ' match=' || match || ' · ' || left(coalesce(spec->>'build', spec->>'text'),110)
from (select * from o order by match desc, qdist, observed_at desc limit 6) b;
```

## How to read the result

- **Landed basis:**
  - Use the median of the best-match rows (match ≥ 2) when there are 3 or more.
  - Otherwise use the bucket median, nudged toward p75 for each extra process the matches lack.
  - **Never add per-process add-ons on top.** Stacked add-ons overstate real cost by 43% (backtest 2026-10-05).
- **Multi-name sets:** price name 1 from the lookup. Each extra name costs about 40–60% of name 1, because front tooling, foil and make-ready are shared.
  - Check against multi-set orders: `spec->>'sets' > 1`, e.g. PP-2026-0384 (5 names, 1,800 cards, $330 + $50).
- **Confidence:**
  - High: n ≥ 5 matches.
  - Medium: 2–4.
  - Low: 0–1. Ask Hank, and send a preliminary quote anyway.
- **When to ask Hank:** always when the quote's lowest tier is over $1,000, or the confidence is low.
- **Worked check, QR-2026-1209** (navy dyed duplex, gold 2 sides, emboss, 500): bucket median $198 landed (p25 $159, p75 $225, n=32); best matches $135–310.
