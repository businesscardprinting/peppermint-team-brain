-- Pinterest lane, 11 Oct 2026: queue section (macro/detail) images from real published case studies
-- into the empty keyword boards. 3 extra pins/day at 17:00, 17:02, 01:00 UTC from Mon 12 Oct (~67 pins, to ~3 Nov).
-- Rules applied: portrait only (<=0.85 or 4x5/3x4/2x3), png/jpg only, hero excluded, firewall regex excluded,
-- mug/cap/wood excluded, founder-wedding explorations limited to 5 (one per direction, ai_modified=true, labelled).
-- Status: RUN 12 Oct 2026 ~04:32 UTC (Austin confirmed). 64 rows. Then re-timed to 6/day, see 00-status.md.
with imgs as (
 select c.slug, c.product_family pf, regexp_replace(coalesce(c.seo_title, c.display_title, c.title),'\s*\|\s*Print Peppermint\s*$','') t, c.summary,
  s->>'src' src, s->>'alt' alt, s->>'caption' cap,
  row_number() over (partition by c.slug order by s->>'src') rk
 from case_studies c, jsonb_array_elements(c.sections) s
 where c.published_at is not null and not coalesce(c.is_concept,false) and s->>'kind'='image' and s->>'src' is not null and s->>'src' <> coalesce(c.hero_image,'')
   and (s->>'aspect' in ('4x5','3x4','2x3') or (s->>'aspect' ~ '^0\.\d+$' and (s->>'aspect')::numeric <= 0.85))
   and s->>'src' ~* '\.(png|jpe?g)$'
), x as (
 select *, lower(coalesce(alt,'')||' '||coalesce(cap,'')||' '||t||' '||coalesce(summary,'')) z from imgs
 where lower(coalesce(alt,'')||coalesce(cap,'')||coalesce(summary,'')) !~ '(chenhui|hank|vigor|\mclf\M|jinlicai|elegante|4over|xiechen|shenzhen|dongguan)'
   and (slug <> 'dina-austin-wedding-suite-two-runs' or src ~ 'da(02|06|11|16|21)\.png$')
   and slug not in ('paper-boyz-dye-sublimation-mug','peppermint-3d-puff-embroidered-cap','peppermint-wood-business-cards-eight-species')
   and src !~ 'minor-figures-barista-chai-nfc-card/hero\.png$'
), b as (
 select x.*, case
  when slug='dina-austin-wedding-suite-two-runs' then case when src ~ 'da02' then '543106105003295089' when src ~ 'da06' then '543106105003295083' when src ~ 'da11' then '543106105003295071' when src ~ 'da16' then '543106105003295082' else '543106105003295091' end
  when slug='herbst-construction-superintendent-business-cards' then '543106105002412216'
  when slug='sun-tarot-card-gold-foil-stipple' then '543106105003299128'
  when pf='business-cards' then case
   when z ~ 'nfc' then '543106105003295395'
   when z ~ '(plastic|pvc)' then '543106105002583066'
   when z ~ 'black[- ]coated' then '543106105003295076'
   when z ~ 'brushed' and z ~ '(steel|stainless|metal)' then '543106105003295077'
   when z ~ '(stainless|brass|metal card)' then '543106105003295078'
   when z ~ '(painted edge|edge[s]? painted|edge paint)' and z ~ '48pt' then '543106105003295079'
   when z ~ '(painted edge|edge[s]? painted|edge paint)' and z ~ 'black' then '543106105003295090'
   when z ~ '(painted edge|edge[s]? painted|edge paint|edge foil|foiled edge)' then '543106105003295080'
   when z ~ 'holographic' then '543106105003295067'
   when z ~ 'rose gold' then '543106105003295068'
   when z ~ 'copper' then '543106105003295066'
   when z ~ 'silver' and z ~ 'black' then '543106105003295069'
   when z ~ 'gold' and z ~ 'foil' and z ~ 'black' then '543106105003295064'
   when z ~ 'die[- ]cut' then '543106105003295075'
   when z ~ 'letterpress' and z ~ 'colorplan' then '543106105003295070'
   when z ~ 'letterpress' and z ~ 'duplex' then '543106105003295060'
   when z ~ 'deboss' and z ~ 'cotton' then '543106105003295063'
   when z ~ '(emboss|deboss)' then '543106105003295085'
   when z ~ 'foil' and z ~ 'cotton' then '543106105003295061'
   when z ~ 'letterpress' then '543106105002412216'
   when z ~ 'foil' then '543106105003295065'
   when z ~ '(spot uv|spot gloss|varnish|raised gloss)' then '543106105002619310'
   else null end
  when pf='wedding-invitations' then case when z ~ 'letterpress' then '543106105003295071' when z ~ 'foil' then '543106105003295056' else '543106105003295091' end
  when pf in ('boxes','wrapping-paper','bags') then '543106105003299126'
  when pf in ('labels','hangtags','hang-tags','stickers') then '543106105003299129'
  when pf in ('notecards','letterhead','stationery') then '543106105003299128'
  else '543106105003299127' end board
 from x
), o as (
 select b.*, row_number() over (order by rk, md5(slug)) - 1 n from b where board is not null
), ins as (
insert into publish_queue (id, channel, product_family, destination, payload, image_variant, image_url, image_source_url, image_key, link, post_kind, status, scheduled_at, attempts, created_at, updated_at)
select gen_random_uuid(), 'pinterest', pf, board,
 case when slug='dina-austin-wedding-suite-two-runs' then jsonb_build_object(
   'ai_modified', true,
   'title', 'Blind Emboss River-Map Wedding Invitation: ' || initcap(substring(cap from 'run 2 — (\w+)')) || ' Direction (Design Exploration)',
   'description', 'Design exploration for our founder''s Berlin wedding: a blind-embossed river map of the Nile delta and the Spree, with the couple''s names letterpressed in English and Arabic. One of five directions, each in its own palette and mood. See how it was made, and start your own at Peppermint.',
   'alt', 'Wedding invitation design exploration with a blind-embossed river map and letterpressed names, ' || substring(cap from 'run 2 — (\w+)') || ' direction',
   'case_study_slug', slug, 'seed', 'case_study_sections_2026-10')
 else jsonb_build_object(
   'ai_modified', false,
   'title', left(replace(replace(t,' — ',' '),'Print Peppermint','Peppermint') || case when src ~ 'macro\.png$' then ': Close-Up' else '' end, 100),
   'description', left(replace(trim(coalesce(cap, alt,'') || ' ' || coalesce(summary,'')),'Print Peppermint','Peppermint') || ' See how it was made, and start your own at Peppermint.', 800),
   'alt', left(replace(coalesce(alt, cap, t),'Print Peppermint','Peppermint'), 500),
   'case_study_slug', slug, 'seed', 'case_study_sections_2026-10') end,
 'section', src, src, slug || '/' || regexp_replace(src,'^.*/',''),
 'https://www.printpeppermint.com/case-studies/' || slug || '?utm_source=pinterest&utm_medium=social&utm_campaign=cs_sections_q4&utm_content=' || slug,
 'case_study', 'cc_queued',
 timestamptz '2026-10-12 17:00:00+00' + ((n/3) * interval '1 day') + case n%3 when 0 then interval '0' when 1 then interval '2 minutes' else interval '8 hours' end,
 0, now(), now()
from o returning destination, scheduled_at)
select count(*) n, min(scheduled_at), max(scheduled_at), count(distinct destination) boards from ins;
