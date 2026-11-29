# Studio grader dataset

`sessions.json` holds the Peppermint Studio sessions that Austin will grade. All data comes from **read-only** SQL against Lovable project `29d6005c-819c-4a6e-8805-422ccd239572`, pulled on 2026-10-03.

## Counts (pull of 2026-10-03)

| Engine | Sessions | Real | Test | Images | Converted to quote | Converted to order |
|---|---|---|---|---|---|---|
| v1 (old Studio, public images) | 600 | 600 | 0 (excluded) | 2,207 | 106 | 10 |
| gus (new Studio, signed images) | 59 | 17 | 42 | 96 | 1 (handoff with quote) | n/a |
| **Total** | **659** | | | **2,303** | | |

- **v1:** there are about 1,422 non-test v1 sessions with at least one mockup (1,489 including the 67 flagged `is_test_run`). The file keeps the **most recent 600**, which run from 2026-07-13 to 2026-10-01. Sessions with `is_test_run = true` are excluded. Some briefs still look like harness or staff tests (for example "ceramics studio in Portland") but carry no flag, so they are kept.
- **gus:** this covers every `sn_sessions` row from the last 7 days with at least one `render.final` image (2026-09-28 to 2026-10-03). Test runs are kept and marked `is_test: true`.
- **Signed URL expiry:** the gus image URLs come from the `render.final` events and expire 7 days after they were rendered. **24 of them expire on 2026-10-05**, and the rest expire between 2026-10-07 and 2026-10-10. To get fresh links, re-run the gus query. v1 URLs are public and do not expire.

## Output shape

```json
{ "id", "engine": "v1"|"gus", "created_at", "is_test": bool,
  "brief": "≤400 chars, emails→[email], phones→[phone]",
  "product",
  "concepts": [{ "name", "spec"?, "price", "images": [url, ...] }],
  "converted": bool, "converted_order": bool|null }
```

- `price` is the price the customer saw for that concept. For v1 it is the `pricing_tiers` ladder (e.g. "250 @ $310, 500 @ $410") or the ballpark range. For gus it comes from the latest `price.updated` event (e.g. "qty 50: $251-$361 (estimate)").
- `spec` (v1 only) is the concept's product/spec line, e.g. "Blind Deboss on Cotton 32pt".
- v1 `images` lists the concept's main mockup first, then every refine version from `visualizer_concept_versions`, in `version_index` order with duplicates removed.
- `converted`:
  - **v1:** true when `visualizer_sessions.converted_to_quote`, `quote_id` or `order_id` is set, or when any `quote_requests.visualizer_session_id` points at the session.
  - **gus:** true when an `sn_handoffs` row for the session has `quote_request_id` set.
- `converted_order`:
  - **v1:** true when `order_id` is set, when `orders.source_session_id` points at the session, or when an order exists for the linked quote.
  - **gus:** always null.
- Concepts with no image are dropped. Sessions left with no concepts are dropped.

## Schema found

### Old Studio v1
- **`visualizer_sessions`** (2,925 rows). Columns used: `id`, `created_at`, `is_test_run`, `business_description` (the brief), `preferences`, `intake_snapshot` (jsonb with `brief_text` and `product_id`), `product_name_freeform`, `session_kind` (card/boxes/wedding/generic), `flow_type`, `concepts` (jsonb array), `converted_to_quote`, `quote_id` (FK to `quote_requests`), `order_id` (FK to `orders`).
  - Also present: `customer_email`, `customer_name`, `contact_info`, `logo_file_path`, `design_analysis`, `recommendations`, `lanes`, `asset_kit`, `render_diagnostics`, `graded_at`, `grade_flagged`, plus UTM and attribution fields.
  - Each object in `concepts[]` has `concept_name`, `mockup_image_url`, `product_name`, `pricing_tiers` ([{qty, cards_price}]), `pricing_ballpark_low/high`, `price`, `paper`, `finishes`, `design_rationale`, `front_design`, `back_design`, `mockup_prompt`, `lane`, `flavor`, `typography`, `ref_bundle`, and more. Array position *n* (1-based) equals `concept_rank`.
- **`visualizer_concept_versions`**: `id`, `session_id`, `concept_rank` (1-based), `version_index` (0–5), `spec`, `mockup_image_url`, `refine_note`, `refine_chips`, `customer_note`, `pinned`, `archetype`, `ref_bundle`, `created_at`. It holds 593 image rows across 140 sessions, which are the refine versions.
- **Other `visualizer_*` tables:**
  - `visualizer_concept_feedback`: session_id, concept_index, rating, liked, disliked, freeform
  - `visualizer_image_ratings`: session_id, concept_index, rating, image_score, recommendation_score, notes
  - `visualizer_generation_prompts`: composed_prompt, image_url, model, pass
  - `visualizer_prompt_references`
  - `visualizer_drip_queue`
- **Conversion links:** `quote_requests.visualizer_session_id`, `orders.source_session_id` (FK to visualizer_sessions) and `orders.quote_id` (FK to quote_requests).

### New Studio "gus"
- **`sn_sessions`**: `id`, `created_at`, `updated_at`, `is_test_run`, `harness_run_id`, `brief`, `transcript`, `intent` (jsonb, where `productFamily.value` is business_card / invitation_suite / rigid_box), `design_brief` (jsonb with hardLocks, risks, moodWords), `entry` (describe/deeplink), `tier`, `status`, `email`, `early_email`, `user_id`, `cost_usd`, `rounds_used`, `refine_renders_used`, `ui`, plus UTM and attribution fields.
- **`sn_session_events`**: `id` (bigint), `session_id`, `type`, `payload` (jsonb), `created_at`.
  - `render.final` (96 rows): `payload.url` is the **final render** (signed `studio-next` URL), with `conceptId`, `qa`, `model` and `renderId`.
  - `render.started`: carries `platePreviewUrl`, which is a flat plate and not a render. Not used.
  - `render.fallback`: carries plate mask URLs. Not used.
  - `render.qa`: no URLs.
  - `concept.drafted`: `{name, role, index, conceptId, organizingIdea}`.
  - `price.updated`: `{conceptId, version, pricing:{qty, band:[lo,hi], method, tier, …}}`.
- **`sn_concepts`**: id, session_id, idx, direction_role, current_version, starred, dropped, drop_reason.
- **`sn_concept_versions`**: concept_id, version, spec, feasibility, pricing, suite.
- **`sn_renders`**: id, concept_id, version, tier, shot_id, vendor, model, storage_path, qa, passed, status, badge, cost_usd. The storage paths are private, and signed URLs exist only in events.
- **`sn_handoffs`**: session_id, concept_id, quote_request_id, quote_number, status. Only 2 rows have a quote attached.
- **Other `sn_` tables:** sn_leads, sn_shares, sn_refine_turns, sn_qa_labels, sn_plates, sn_marks, sn_uploads, sn_model_calls, sn_backplates and the sn_catalog_* tables.

## How to re-run

Run both queries with `mcp__Lovable__query_database` (project `29d6005c-819c-4a6e-8805-422ccd239572`). Each query returns `{rows:[{j: "<json>"}]}`. The v1 result is about 1 MB, so the tool saves it to a file. Then build the dataset:

```
python3 build_sessions.py <v1_result.json> <gus_result.json> sessions.json
```

`build_sessions.py` (in this folder) does these steps:
1. Replaces emails with [email] and phone numbers with [phone]. A phone number is any run of 9–15 digits; dates are skipped.
2. Truncates briefs to 400 characters.
3. Drops concepts that have no images.
4. Sorts newest first.

### SQL 1: v1 sessions (most recent 600 non-test with images)

```sql
with s as (
  select vs.* from visualizer_sessions vs
  where coalesce(vs.is_test_run,false) = false
    and jsonb_typeof(vs.concepts)='array'
    and (exists (select 1 from jsonb_array_elements(vs.concepts) c where c->>'mockup_image_url' like 'http%')
         or exists (select 1 from visualizer_concept_versions v where v.session_id=vs.id and v.mockup_image_url like 'http%'))
  order by vs.created_at desc limit 600
)
select jsonb_build_object(
  'id', s.id, 'engine','v1', 'created_at', s.created_at, 'is_test', false,
  'brief', left(trim(concat_ws(' | ', nullif(trim(s.business_description),''), case when nullif(trim(s.business_description),'') is null then nullif(trim(s.intake_snapshot->>'brief_text'),'') end, nullif(trim(s.preferences),''))), 600),
  'product', coalesce(nullif(s.product_name_freeform,''), nullif(s.intake_snapshot->>'product_id',''), s.session_kind, s.flow_type),
  'concepts', (select coalesce(jsonb_agg(jsonb_build_object(
       'name', c.v->>'concept_name',
       'spec', c.v->>'product_name',
       'price', case when jsonb_typeof(c.v->'pricing_tiers')='array' and jsonb_array_length(c.v->'pricing_tiers')>0
                     then (select string_agg((t->>'qty')||' @ $'||coalesce(t->>'cards_price',t->>'price',t->>'total'),', ') from jsonb_array_elements(c.v->'pricing_tiers') t)
                     when c.v->>'pricing_ballpark_low' is not null then '$'||(c.v->>'pricing_ballpark_low')||'-$'||(c.v->>'pricing_ballpark_high')||' (ballpark)'
                     when c.v ? 'price' then c.v->>'price' end,
       'images', (select coalesce(jsonb_agg(u order by o), '[]') from (
            select u, min(o) o from (
              select c.v->>'mockup_image_url' u, -1 o where c.v->>'mockup_image_url' like 'http%'
              union all
              select v.mockup_image_url, v.version_index from visualizer_concept_versions v
               where v.session_id=s.id and v.concept_rank=c.n and v.mockup_image_url like 'http%') x group by u) y)
     ) order by c.n), '[]') from jsonb_array_elements(s.concepts) with ordinality c(v,n) where jsonb_typeof(c.v)='object'),
  'converted', (s.converted_to_quote or s.quote_id is not null or s.order_id is not null or exists (select 1 from quote_requests q where q.visualizer_session_id=s.id)),
  'converted_order', (s.order_id is not null or exists (select 1 from orders o where o.source_session_id=s.id) or exists (select 1 from quote_requests q join orders o on o.quote_id=q.id where q.visualizer_session_id=s.id or q.id=s.quote_id))
)::text j from s order by s.created_at desc
```

### SQL 2: gus sessions (last 7 days, at least one final render, real and test)

```sql
with fin as (
  select e.session_id, e.payload->>'conceptId' cid, e.payload->>'url' url, e.id, e.created_at
  from sn_session_events e
  where e.type='render.final' and e.payload->>'url' like 'https://%/sign/studio-next/%'
    and e.created_at > now() - interval '7 days'
), s as (
  select ss.* from sn_sessions ss where ss.id in (select session_id from fin)
), names as (
  select distinct on (session_id, payload->>'conceptId') session_id, payload->>'conceptId' cid, payload->>'name' name, (payload->>'index')::int idx
  from sn_session_events where type='concept.drafted' and session_id in (select id from s)
  order by session_id, payload->>'conceptId', id desc
), prices as (
  select distinct on (payload->>'conceptId') payload->>'conceptId' cid, payload->'pricing' p
  from sn_session_events where type='price.updated' and session_id in (select id from s)
  order by payload->>'conceptId', id desc
), cids as (
  select session_id, cid from fin union select session_id, cid from names
)
select jsonb_build_object(
  'id', s.id, 'engine','gus', 'created_at', s.created_at, 'is_test', coalesce(s.is_test_run,false),
  'brief', left(trim(coalesce(nullif(trim(s.brief),''), nullif(trim(s.transcript),''), '')), 600),
  'product', coalesce(s.intent->'productFamily'->>'value', s.design_brief->>'productFamily'),
  'concepts', (select coalesce(jsonb_agg(jsonb_build_object(
        'name', n.name,
        'price', case when p.p is null then null
                      when p.p->'band' is not null and jsonb_typeof(p.p->'band')='array' then 'qty '||coalesce(p.p->>'qty','?')||': $'||(p.p->'band'->>0)||'-$'||(p.p->'band'->>1)||' ('||coalesce(p.p->>'method','')||')'
                      else 'qty '||coalesce(p.p->>'qty','?')||': $'||coalesce(p.p->>'total',p.p->>'total_usd',p.p->>'price','?') end,
        'images', (select coalesce(jsonb_agg(f.url order by f.id), '[]') from fin f where f.session_id=s.id and f.cid=c.cid)
      ) order by n.idx nulls last, c.cid), '[]')
      from cids c left join names n on n.session_id=c.session_id and n.cid=c.cid left join prices p on p.cid=c.cid
      where c.session_id=s.id and exists (select 1 from fin f where f.session_id=s.id and f.cid=c.cid)),
  'converted', exists (select 1 from sn_handoffs h where h.session_id=s.id and h.quote_request_id is not null),
  'converted_order', null
)::text j from s order by s.created_at desc
```

## Caveats
- The gus query takes only the final renders (`render.final`). It skips renders that failed QA (`sn_renders.status='failed'`, about 230 in the window) and plate previews.
- Four concepts have no name, because their render had no matching `concept.drafted` event.
- A few v1 briefs still contain social handles (@name) and street addresses. Only emails and phone numbers are scrubbed.
