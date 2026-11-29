-- Hank calculator (exact port) + spec parser, as CTEs. Expects a CTE `src(kind, ref, ttl, t, qty, money, est, paid, styles_hint)`.
-- Appended after `src` in each query. t = lowercase spec text.
p as (
 select s.*,
  regexp_replace(s.t, '((gold|silver|copper|rose gold|holographic|matte gold|antique gold|champagne) )?foil(ed)? (on (all four |the |its )?)?edges?|edge foil(ing)?|foil(ed)? edges?|gilded edges?|edge gilding|gilding', ' EDGE ', 'g') t2
 from src s
),
f as (
 select p.*,
  (select max(m[1]::int) from regexp_matches(p.t,'(\d{2})\s?-?pt','g') m) pt,
  (select max(m[1]::int) from regexp_matches(p.t,'(\d{3,4})\s?(gsm|g\M)','g') m) gsm,
  regexp_match(p.t, '(\d+(?:\.\d+)?)\s*(?:"|in)?\s*(?:x|×)\s*(\d+(?:\.\d+)?)\s*(?:in\M|"|inch)') dims,
  regexp_match(p.t, '(\d{2,3})\s*(?:x|×)\s*(\d{2,3})\s*mm') mm
 from p
),
g as (
 select f.*,
  case when f.t ~ 'cotton|lettra|crane' then 'cotton'
       when f.t ~ '(dyed|true|jet|ultra|deep|pure|solid)[ -]?(through )?black|black (uncoated|stock|paper|card|cotton|suede|soft|duplex|dyed|all the way|throughout|plies)|\d{2} ?pt (dyed |true |jet )?black|black[- ]\d{2} ?pt|ebony|onyx|paper: ?black|stock: ?black' and f.t !~ 'black core' then 'black'
       when f.t ~ 'colorplan|gmund|sirio|mohawk|curious|keaykolour|conqueror|linen|felt|wove|import|pearlescent|kraft' then 'import'
       when f.t ~ 'dyed|coloured (stock|paper)|colored (stock|paper)|(navy|blue|green|red|pink|grey|gray|tan|burgundy|olive) (uncoated|stock|paper|card|ply)' then 'colored'
       else 'silk' end fam,
  case when coalesce(f.pt,0)>=40 or coalesce(f.gsm,0)>=900 or f.t ~ 'triplex|triple[- ](layer|ply|thick)|three (plies|sheets|layers)' then 48
       when coalesce(f.pt,0)>=24 or coalesce(f.gsm,0)>=500 or f.t ~ 'duplex|double[- ]thick|two sheets|2 plies|two plies|mounted|bonded|pressed together|two papers' then 32 else 16 end thick,
  f.t ~ 'soft[- ]?touch|suede|velvet|lamina' approx_lam,
  (f.ttl||' '||f.t) ~ '\m(nfc|metal|steel|stainless|aluminum|brass|plastic|pvc|wood|wooden|acrylic|stickers?|postcards?|flyers?|folders?|letterhead|envelopes?|invitations?|notecards?|note cards|insert cards?|coupon|hang ?tags?|boxes|box|labels?|bookmarks?|brochures?|menus?|catalog\w*|newsletter|rsvp|save the date|cr80|magnets?|coasters?)\M'
   or f.t ~ 'raised (\w+ )?foil|scodix|digital foil|sleek'
   or (f.dims is not null and (greatest(f.dims[1]::numeric,f.dims[2]::numeric)>3.6 or least(f.dims[1]::numeric,f.dims[2]::numeric)>2.25))
   or (f.mm is not null and (greatest(f.mm[1]::int,f.mm[2]::int)>92 or least(f.mm[1]::int,f.mm[2]::int)>56)) excluded
 from f
),
h as (
 select g.*,
  (g.thick=48 or (g.thick=32 and g.t ~ 'duplex|two sheets|2 plies|two plies|mounted|bonded|pressed together|double[- ]thick|two papers|plies')) duplex,
  case when g.t2 !~ 'foil' then 0 else least(4,
    (case when g.t2 ~ '(foil[^·]{0,80}(both sides|2 sides|two sides|front (and|&|\+) back|2-sided|double-sided|front/back|2/2))|((both sides|front (and|&) back|2 sides)[^·]{0,60}foil)|foil-sides:both'
            or (g.t2 ~ 'front[^:·]{0,12}: [^·]*foil' and g.t2 ~ 'back[^:·]{0,12}: [^·]*foil') then 2 else 1 end)
   *(case when g.t2 ~ 'dual[- ]foil|two foils|2 foils|two-foil|2-foil|foil 2:|foil 1:|second foil|multi-foil' or (g.t2 ~ 'clear|transparent' and g.t2 ~ '(gold|silver|black|copper|white|ivory) foil') then 2 else 1 end)) end foil_hits,
  (g.t ~ 'emboss')::int + (g.t ~ 'blind[- ]deboss|deboss(ed)? (pattern|only)|pattern[^·]{0,20}deboss|sculpted|blind[- ]debossed')::int press,
  case when g.t !~ 'letterpress|\mlp\M' then 0
       when g.t ~ '((2|two)[- ]colou?r|(2|two) inks|2/2|1/1|(2|two) pms)[^·]{0,40}(letterpress|\mlp\M)|(letterpress|\mlp\M)[^·]{0,60}((2|two)[- ]colou?r|(2|two) inks|both sides|2 sides|front (and|&) back|1/1|2/2)|pass 2|back: [^·]*letterpress' then 2 else 1 end lp,
  (g.t2 ~ 'EDGE|painted (\w+ )?(to match|edges?)|edge[- ]?paint|edges?: painted|edge colou?r' and g.t2 !~ 'edges?: (natural|white cotton core|black core|the cut edge|thin|plain|none|raw)' and g.t2 !~ 'available, \+\$')::int edge,
  (g.t ~ 'rounded|round corners')::int rnd,
  (g.t ~ 'die[- ]?cut|custom shape|notch|arch(ed)? (shape|die|card)|cut to your')::int die,
  g.t ~ 'raised (clear|spot|uv|gloss|varnish)' ruv,
  (g.t ~ 'raised[^·]{0,80}(both sides|front (and|&) back|2 sides)' or (g.t ~ 'front[^:·]{0,12}: [^·]*raised' and g.t ~ 'back[^:·]{0,12}: [^·]*raised')) ruv2,
  (g.t ~ 'spot uv|spot gloss' and g.t !~ 'raised') flatuv,
  (g.t2 ~ 'holo|clear foil|transparent|pearl|white foil|pigment|matte black foil|neon')::int special
 from g
),
k as (
 select h.*, greatest(h.qty::numeric/h.styles_hint, 100) qps,
  case when h.qty::numeric/h.styles_hint>=5000 then 6 when h.qty::numeric/h.styles_hint>=2000 then 5 when h.qty::numeric/h.styles_hint>=1000 then 4
       when h.qty::numeric/h.styles_hint>=500 then 3 when h.qty::numeric/h.styles_hint>=250 then 2 else 1 end i
 from h
),
c as (
 select k.*,
  (array[100,250,500,1000,2000,5000])[k.i] tierq,
  (case k.fam when 'silk' then '{25,20,40,60,100,220}' when 'cotton' then '{35,40,75,120,210,300}' when 'import' then '{45,50,85,130,220,310}' else '{5,5,5,5,5,5}' end)::int[] b16,
  (case k.fam when 'silk' then '{30,35,65,100,180,280}' when 'cotton' then '{40,55,95,160,250,390}' when 'import' then '{55,70,110,175,265,405}' else '{8,15,30,60,100,250}' end)::int[] b32
 from k
),
calc as (
 select c.*,
  (case c.thick when 16 then c.b16[c.i] when 32 then c.b32[c.i] else c.b16[c.i]+c.b32[c.i]-(case when c.fam in ('black','colored') then 0 else 10 end) end
   + (c.foil_hits + c.press) * ('{15,20,30,50,90,210}'::int[])[c.i]
   + c.lp * ('{30,35,60,100,190,400}'::int[])[c.i]
   + c.edge * ('{20,35,60,100,190,440}'::int[])[c.i]
   + c.rnd * ('{10,15,25,40,70,150}'::int[])[c.i]
   + c.die * ('{25,35,50,70,120,190}'::int[])[c.i]
   + case when c.duplex then 45 else 0 end
   + case when c.ruv and c.fam='silk' then (case when c.ruv2 then ('{30,35,50,90,160,400}'::int[])[c.i] else ('{15,20,30,50,90,230}'::int[])[c.i] end)
          when c.ruv then (case when c.ruv2 then ('{35,40,60,130,200,450}'::int[])[c.i] else ('{20,25,35,70,110,240}'::int[])[c.i] end) else 0 end
   + case when c.flatuv and c.fam='silk' then ('{110,110,110,110,130,130}'::int[])[c.i] else 0 end
  ) * (c.qps / c.tierq) * c.styles_hint * (case when c.styles_hint>=20 then 0.7 when c.styles_hint>=10 then 0.8 else 1 end)
  + (c.foil_hits + c.press + c.lp) * 5 + c.special * 30
  + greatest(1, ceil((0.0015925 + 0.0002) * c.qps * c.styles_hint * (case c.thick when 48 then 3 when 32 then 2 else 1 end))) * 15 hank_total
 from c
)
