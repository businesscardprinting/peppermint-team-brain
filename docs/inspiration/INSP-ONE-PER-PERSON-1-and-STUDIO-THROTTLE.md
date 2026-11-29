# INSP-ONE-PER-PERSON-1 + STUDIO-THROTTLE-1 (26 Oct 2026, Austin in Cowork)

Trigger: "Trust CPA Advisory" (aabufarhauni@gmail.com) ran 12 classic-Studio (v1) sessions on 22 Oct, and 33 near-identical cards went onto /inspiration. He also sent 3 quote requests the same morning (05:17, 09:08, 09:44 UTC), all now `closed`, with no order. Closer: check whether these were closed as duplicates without a human reply. He's a lead, not just noise.

## 1. Inspiration wall: one card per person (READY, needs approval to run)
**Root cause:** `inspiration_wall_page` caps only `source='studio'` (V3) at 2 per session. Classic Studio (`source='v1'`) cards are never capped, and each v1 session publishes about 3 cards.

**Fix:** person key = session email, else customer id, else the session itself. Show 1 card per person for the last 30 days and at most 3 per person in the older archive. Pick the most-liked card, then the highest quality score, then the newest. The Saved view is never capped. Nothing is deleted, and the detail pages and sitemap don't change.

**Dry run (26 Oct):** listed cards go from 5,514 to 3,438. Last 30 days go from 434 to 113. The CPA goes from 33 to 1. 19 people had more than 3 cards in the last 30 days.

**Why not run yet:** the Cowork safety check blocked the live `CREATE OR REPLACE` from chat ("modify shared resources"). Either Austin OKs it in chat and it runs as SQL (live instantly, no publish), or it goes in as a Lovable migration.

**Rollback:** re-run the same function with the previous cap logic:
- in `base`, add `row_number() OVER (PARTITION BY c.sn_session_id ORDER BY c.quality_score DESC NULLS LAST, c.concept_number) AS session_rank` (no session joins, no person_key);
- drop `ranked`;
- set `capped` to `SELECT b.* FROM base b WHERE b.source <> 'studio' OR b.sn_session_id IS NULL OR b.session_rank <= 2`.

Everything else (scored, ordered, the JSON output) is unchanged.

```sql
CREATE OR REPLACE FUNCTION public.inspiration_wall_page(p_sort text DEFAULT 'top'::text, p_category text DEFAULT NULL::text, p_industry text DEFAULT NULL::text, p_finish text[] DEFAULT NULL::text[], p_material text DEFAULT NULL::text, p_saved uuid[] DEFAULT NULL::uuid[], p_page integer DEFAULT 1)
 RETURNS jsonb LANGUAGE sql STABLE SECURITY DEFINER SET search_path TO 'public'
AS $function$
-- INSP-ONE-PER-PERSON-1: one card per person in the last 30 days, max 3 per person older. Saved view never capped.
WITH base AS (
  SELECT c.*,
    coalesce(nullif(lower(vs.customer_email),''), vs.customer_id::text, nullif(lower(sn.email),''), nullif(lower(sn.contact_email),''), sn.user_id::text, vs.id::text, sn.id::text, c.id::text) AS person_key
  FROM public.inspiration_cards c
  LEFT JOIN public.visualizer_sessions vs ON vs.id = c.session_id
  LEFT JOIN public.sn_sessions sn ON sn.id = c.sn_session_id
  WHERE c.is_public AND NOT c.is_hidden AND c.indexable AND NOT c.brand_flagged AND c.mockup_image_url IS NOT NULL
    AND (p_category IS NULL
      OR (p_category = 'wedding-invitations' AND (c.product_slug = 'wedding-invitations' OR c.industry = 'wedding'))
      OR (p_category = 'boxes' AND (c.product_slug = 'boxes' OR c.industry = 'packaging'))
      OR (p_category = 'business-cards' AND c.product_slug IS DISTINCT FROM 'boxes' AND c.product_slug IS DISTINCT FROM 'wedding-invitations')
      OR p_category NOT IN ('wedding-invitations','boxes','business-cards'))
    AND (p_industry IS NULL OR c.industry = p_industry)
    AND (p_finish IS NULL OR c.finish_tags @> p_finish)
    AND (p_material IS NULL OR c.paper ILIKE '%' || p_material || '%')
    AND (p_saved IS NULL OR c.id = ANY(p_saved))
), ranked AS (
  SELECT b.*, row_number() OVER (PARTITION BY b.person_key, (b.created_at >= now() - interval '30 days')
    ORDER BY b.like_count DESC NULLS LAST, b.quality_score DESC NULLS LAST, b.created_at DESC, b.id) AS person_rank
  FROM base b
), capped AS (
  SELECT r.* FROM ranked r
  WHERE p_saved IS NOT NULL
     OR (r.created_at >= now() - interval '30 days' AND r.person_rank = 1)
     OR (r.created_at <  now() - interval '30 days' AND r.person_rank <= 3)
), scored AS (
  SELECT k.*,
    3 * (SELECT count(*) FROM public.inspiration_likes l WHERE l.card_id = k.id AND l.created_at >= now() - interval '7 days')
      + (SELECT count(*) FROM public.inspiration_daily_views v WHERE v.card_id = k.id AND v.viewed_on >= (now() AT TIME ZONE 'UTC')::date - 6) AS top_score,
    md5(k.id::text || to_char(now() AT TIME ZONE 'UTC', 'YYYY-MM-DD')) AS daily_seed
  FROM capped k
), ordered AS (
  SELECT s.*, row_number() OVER (ORDER BY
    CASE WHEN p_sort = 'top' THEN s.top_score END DESC NULLS LAST,
    CASE WHEN p_sort = 'loved' THEN s.like_count END DESC NULLS LAST,
    CASE WHEN p_sort = 'random' THEN s.daily_seed END ASC,
    s.created_at DESC, s.id) AS pos
  FROM scored s
)
SELECT jsonb_build_object(
  'count', (SELECT count(*) FROM ordered),
  'cards', coalesce((SELECT jsonb_agg(jsonb_build_object(
    'id',o.id,'slug',o.slug,'concept_name',o.concept_name,'product_name',o.product_name,'card_type',o.card_type,'product_slug',o.product_slug,'paper',o.paper,'thickness',o.thickness,'finishes',o.finishes,'finish_tags',o.finish_tags,'material_tag',o.material_tag,'industry',o.industry,'industry_tag',o.industry_tag,'shape',o.shape,'color_palette',o.color_palette,'design_rationale',o.design_rationale,'mockup_image_url',o.mockup_image_url,'extra_images',o.extra_images,'created_at',o.created_at,'price_hidden',o.price_hidden,'price_low_cents',o.price_low_cents,'price_high_cents',o.price_high_cents,'price_quantity',o.price_quantity,'price_tiers_v2',o.price_tiers_v2,'like_count',o.like_count,'session_id',o.session_id,'sn_session_id',o.sn_session_id,'source',o.source,'source_inspiration_slug',o.source_inspiration_slug,'indexable',o.indexable) ORDER BY o.pos)
    FROM ordered o WHERE o.pos > (greatest(p_page,1) - 1) * 24 AND o.pos <= greatest(p_page,1) * 24), '[]'::jsonb));
$function$;
```

**Follow-up (SEO):** non-primary sibling cards (the same artwork re-rolled) should go `noindex` so Google doesn't index 30 near-duplicate pages per person. This needs a separate small job.

## 2. What the data says (90 days, classic Studio, emails matched to quotes/orders)
| Sessions per person | People | Quoted | Ordered | Order rate |
|---|---|---|---|---|
| 1 | 301 | 105 | 40 | 13% |
| 2–3 | 87 | 42 | 13 | 15% |
| 4+ | 18 (107 sessions) | 10 | 1 | 6% |

Attribution is loose: any order on the same email in the window counts. `visualizer_sessions.converted_to_quote` is never set (0 rows), so Studio conversion tracking is broken; fix it in the throttle job.

**Spend:** the ledger shows about $48 in 30 days for Studio-related calls, and V3 sessions record $69.53 across 310 sessions. That's roughly $0.20–0.25 per session, about $4/day. Caveat: renders billed through Higgsfield or ElevenLabs credits (the 24 Oct ElevenLabs top-ups) may not be in `ai_call_ledger`. Today the money isn't the leak; the risk is the unbounded tail (rerollers, bots, pricier render paths).

## 3. STUDIO-THROTTLE-1 (proposed, defaults to confirm)
V3 already has caps (`sn_config.budgets`: $4 per session, $150 a day, breaker at 70/90/100%; max 6 concepts and 4 redraws per session). **Classic Studio v1 has no per-person or daily cap.**
1. **Per-person ladder (v1 and V3, shared counter via `sn_rate_limits`, keyed on email, device hash and IP hash):**
   - Anonymous: 1 session per device per day.
   - Email given: 3 sessions per day, 8 per 30 days.
   - Past that, the next session becomes a handoff instead of a render: "You've explored a lot. Let's lock one in: send your favourite to a designer (free) or book a 10-min call." It creates or attaches the quote and pings the Closer.
   - After a paid order or deposit: unlimited.
2. **Global breaker for v1:** match V3, with a daily cap of about $25 (roughly 6x today's real spend). At 90% it serves draft-model renders; at 100% it queues "we'll email your concepts".
3. **Heavy-explorer alert:** a 4th session in 24 h fires a Closer note. These people are rare (18 in 90 days) and high-intent but stuck, so treat them as a lead.
4. **Fix tracking:** set `converted_to_quote`/`quote_id` when a Studio user submits a quote (match by session or email), so ROI per session is real.
5. **Austin-only (pricing):** whether to add a refundable "design deposit" (e.g. credited to the order) for people who want more after the cap. The default is no deposit; the handoff alone.
