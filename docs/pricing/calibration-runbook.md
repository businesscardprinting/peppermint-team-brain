# Weekly pricing calibration: runbook

Run by the scheduled task "Peppermint pricing calibration (weekly)" on Mondays. Lovable DB project: `29d6005c-819c-4a6e-8805-422ccd239572`.

**Write limits:**
- Allowed: inserts into `cost_observations`, and the project docs `claude/pricing/calibration-log.md` and `cost-book-lookup.md` (the worked-check numbers only).
- Never: changing prices, messaging customers or vendors, or editing the casebook. Band changes are proposals to Austin.

## 1. Top up the cost book (idempotent; safe to rerun)

**a. New costed Hank orders.**

```sql
insert into cost_observations (observed_at, source, vendor_company_id, order_id, product_family, spec, quantity, production_cents, inbound_freight_cents)
with h as (select order_id, sum(production_cost) prod, sum(shipping_cost) ship from vendor_assignments where vendor_id::text like 'bb14a30f%' and production_cost>0 group by order_id),
t as (
 select o.id, o.order_number, coalesce(o.payment_date,o.created_at) d, h.prod, h.ship,
  count(oi.*) filter (where oi.product_name !~* '(design|recreat|holdover|shipping|rush|proof|setup|fee|sample)') nl,
  sum(oi.quantity) filter (where oi.product_name !~* '(design|recreat|holdover|shipping|rush|proof|setup|fee|sample)') q,
  lower(string_agg(oi.product_name||' '||coalesce(oi.product_options::text,''),' | ')) tx
 from h join orders o on o.id=h.order_id join order_items oi on oi.order_id=o.id
 where coalesce(o.status,'') <> 'cancelled'
 group by 1,2,3,4,5),
c as (
 select t.*,
  case when tx ~ '(metal|steel|nfc|pvc|plastic|acrylic|wood|clear)' then 'other_material'
   when tx ~ '(note ?card|notecard|invitation|postcard|folder|label|sticker|box|envelope|letterhead|menu|coaster|flyer|brochure|5x7|4x6|booklet|packag|sleeve|bag|banner|poster|bookmark|place card|stationery)' then 'noncard'
   when tx ~ 'letterpress' then 'letterpress'
   when tx ~ '(raised (gold |silver |rose gold |holographic |copper )?foil|quick ship|sleek)' then 'raised_foil'
   when tx ~ 'foil' then 'hot_foil'
   when tx ~ '(emboss|deboss)' then 'emboss'
   when tx ~ 'spot ?uv' then 'spot_uv'
   when tx ~ '(edge ?paint|painted edge|edge colou?r)' then 'painted_edge'
   when tx ~ '(32 ?pt|48 ?pt|duplex|triplex|cotton|thick)' then 'thick_32pt'
   when tx ~ '(soft ?touch|suede)' then 'soft_touch'
   else 'std_or_unknown' end fam,
  coalesce(case when q >= 50 then q end, nullif(substring(tx from 'qty[:\s]*([0-9]{2,5})'),'')::int) qty
 from t)
select d, 'hank_order_cost', '74347316-559e-4735-aad3-b5e92602dfd5', id, fam,
 jsonb_build_object('order_number', order_number, 'sets', nl,
   'two_sides', tx ~ '(2 sides|both sides|two sides|f\s?\+\s?b|front and back|front & back)',
   'emboss_deboss', tx ~ '(emboss|deboss)', 'duplex', tx ~ '(duplex|triplex)', 'thick_48', tx ~ '48 ?pt',
   'edge', tx ~ '(edge ?paint|painted edge|gild|edge foil)', 'dyed_stock', tx ~ '(black|navy|dyed|colorplan|colou?red paper|kraft)',
   'letterpress', tx ~ 'letterpress', 'spot_uv', tx ~ 'spot ?uv', 'cotton', tx ~ 'cotton',
   'fixed_cost_note', 'add $30 fixed for landed', 'text', left(tx, 300)),
 qty, round(prod*100)::int, round(ship*100)::int
from c
where not exists (select 1 from cost_observations x where x.order_id=c.id and x.source='hank_order_cost')
returning product_family;
```

**b. New vendor quote answers.** Find them with:

```sql
select reference_number, vendor_id, specs, vendor_cost from vendor_quote_requests v
where vendor_cost is not null
  and not exists (select 1 from cost_observations c where c.spec->>'vqr' = v.reference_number);
```

For each row:
- Insert one row per entry in `vendor_cost->'tiers'`, with `production_cents` and `freight_cents` → `inbound_freight_cents`.
- Use `source='hank_vqr_quote'` for vendor `bb14a30f…`; for other vendors, `'<vendor>_vqr_quote'` with their `vendor_companies` id.
- Skip mangled tiers (`qty` over 100,000 or under 50). Read the real numbers from `notes` instead, e.g. "100=$50 ship=$15".
- Classify the family by hand from `specs`. Put `{vqr, build, sets, two_sides, emboss_deboss, duplex, dyed_stock, cotton…}` in `spec`.

## 2. Backtest

**Orders** → save the result as `orders.json` (`{"rows":[…]}`):

```sql
with h as (select order_id, sum(production_cost) prod, sum(shipping_cost) ship from vendor_assignments where vendor_id::text like 'bb14a30f%' and production_cost>0 group by order_id)
select o.order_number o, o.quote_id is not null hq, coalesce(o.payment_date,o.created_at)::date d, h.prod::int p, h.ship::int s,
 count(oi.*) filter (where oi.product_name !~* '(design|recreat|holdover|shipping|rush|proof|setup|fee|sample)') nl,
 sum(oi.quantity) filter (where oi.product_name !~* '(design|recreat|holdover|shipping|rush|proof|setup|fee|sample)') q,
 round(sum(oi.line_total) filter (where oi.product_name !~* '(design|recreat|holdover|shipping|rush|proof|setup|fee|sample)')/100.0) sell,
 left(lower(string_agg(oi.product_name||' '||coalesce(oi.product_options::text,''),' | ')),350) t
from h join orders o on o.id=h.order_id join order_items oi on oi.order_id=o.id
where o.status <> 'cancelled' group by 1,2,3,4,5 order by 3;
```

**Quotes, rolling 7 months, excluding the last 10 days** (too young to judge) → save as `quotes.json`:

```sql
select q.quote_number n, q.quoted_at::date d, q.status st, coalesce(q.lost_reason,'') lr, split_part(lower(q.email),'@',2) dom,
 exists(select 1 from orders o where o.quote_id=q.id and o.payment_date is not null) paid,
 (select string_agg((t->>'qty')||':'||((t->>'amount')::numeric/100)::int, ',') from jsonb_array_elements(case when jsonb_typeof(q.options)='array' then q.options else '[]'::jsonb end) with ordinality op(o,i), jsonb_array_elements(case when jsonb_typeof(o->'tiers')='array' then o->'tiers' else '[]'::jsonb end) t where i = coalesce((select min(i2) from jsonb_array_elements(q.options) with ordinality x(o2,i2) where (o2->>'recommended')::boolean), 1)) tiers,
 jsonb_array_length(case when jsonb_typeof(q.options)='array' then q.options else '[]'::jsonb end) nopt,
 left(lower(coalesce(q.project_type,'')||' | '||(select string_agg(coalesce(o->>'name','')||' '||coalesce((o->'specs')::text,''),' || ') from jsonb_array_elements(case when jsonb_typeof(q.options)='array' then q.options else '[]'::jsonb end) o)),260) t
from quote_requests q
where q.quoted_at between now() - interval '7 months' and now() - interval '10 days' and q.deleted_at is null and q.intent is distinct from 'invoice'
order by q.quoted_at;
```

The results are large, and the tool saves them to a file: copy that file to `orders.json` / `quotes.json`.

**Bands** → write `bands.csv` (`product_key,qty,comp_median`) from `claude/competitors/market-bands-2026-10.csv`, or from a newer band file if the competitor research has been refreshed.

**Run:** read project doc `claude/pricing/backtest.py`, save it locally, and run `python3 backtest.py`.

## 3. POSTURE compliance (quotes sent in the last 7 days)

```sql
select quote_number, quoted_amount/100 amt, pricing_markup_multiplier m,
 coalesce(internal_notes,'') ~ 'POSTURE:' has_posture,
 coalesce(internal_notes,'') ~* 'basis: ?benchmark' bench_basis,
 substring(internal_notes from 'POSTURE:[^\n]{0,400}') posture
from quote_requests where quoted_at > now() - interval '7 days' and deleted_at is null
order by quoted_at;
```

## 4. Log and report

Append a dated entry to `claude/pricing/calibration-log.md`:
- rows added to the cost book;
- headline numbers for tests A2 / C / B / E versus last week;
- POSTURE compliance %;
- band proposals.

**When to propose a band change:** a family or customer segment with 15 or more quotes in the window that wins over 50% (raise the band) or under 15% (lower it). Write it as a proposal, not a change.

Then send Austin a summary of five lines or fewer. Push only when POSTURE compliance is under 80% or a band proposal exists.
