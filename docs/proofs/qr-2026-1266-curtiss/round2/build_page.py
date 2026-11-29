import json, os, glob, shutil, html
OPTS=[
 ('1','H2b','H2b_sculpted-ai-leaf-lite','Sculpted leaf','pick','179M foil · one strike',
  'His crinkled leaf skin engraved into the foil die, with only the deepest creases cut out as thin black veins. One foil that reads as many golds as the light moves. Closest to his mockup, where almost nothing is black.',
  'Nano Banana Pro leaf plate matched to his mockup; the same plate is the die\'s height map and the source of the crease network (connected creases ≥ 1 mm, 0.20–0.24 mm wide). Crease-free 0.5 mm band each side of the cut keeps the CC outline crisp.',
  'The look depends on the sculpted die holding ~0.8 mm crinkle and on that relief surviving lamination. Get a die strike-off before we promise it. If the relief flattens, this becomes flat gold with thin black veins.', False),
 ('1b','H2','H2_sculpted-ai-leaf','Sculpted leaf, more cut','','179M foil · one strike',
  'Same die and skin as 1 with about 50% more cut creases, clustered in the older-looking zones. More black, more drama, and less dependent on the relief.',
  'Option 1 with a lower crease threshold.',
  'Same die caveat as 1.', False),
 ('2','N8','N8_two-gold-leaf','Two-gold leaf','up','179M + a brighter gold · two passes',
  'Hand-laid leaf squares with the sculpted skin; about a quarter of the gold is a second, brighter foil on smooth burnished squares. Real shade changes, like the bright and bronze patches in his picture.',
  'Leaf-square layout with torn seams, creases from option 1 in 179M only. Bright squares are inset from every seam and crease, with a 0.3 mm 179M trap ring under each one.',
  'Second foil pass: second die, make-ready and cost. Needs production to confirm a 0.3 mm gold-on-gold trap (our rules disagree on overlap; see below). QA saw the first version read as tiles.', False),
 ('3','N5','N5_ai-leaf','AI leaf, flat foil','','179M foil · flat die · or metallic ink',
  'The same AI crease network on plain flat foil, no sculpted die. The fallback if the die house can\'t sculpt: his crinkle as fine creases on gold.',
  'Nano Banana Pro plate, creases traced and redrawn at 0.20 mm, edge fade on the outline.',
  'Heavy black on flat gold (22%); reads as crackle. Needs the same cut-line band as option 1 before release. In ink, 31% black.', True),
 ('4','N3','N3_crinkled-leaf','Crinkled leaf','ink','179M foil or metallic ink',
  'Burnished leaf with bright open zones, darker crinkled clusters and a few long brushed scratches. The crease pattern that holds up best in metallic ink.',
  'Procedural: broken contour creases let in by a 3–8 mm density field, plus 24 tapered scratches.',
  'QA reads it as scratched brass more than crumpled leaf. No edge band yet.', True),
 ('5','N7','N7_distressed-gilding','Distressed gilding','ink','metallic ink',
  'Worn, flaked-off gilding: chips of black where the leaf has come away, denser in the older zones. The grungy, muted road you mentioned for metallic gold ink.',
  'Stochastic grain driven by your gold-leaf reference photo, plus its torn seams. Ink plate fattened so every chip is ≥ 0.25 mm.',
  'Least like his mockup. QA: the round chips can read as defects. Ink only.', True),
 ('6','N4','N4_strand-board','Strand board','','179M foil',
  'Gilded OSB: overlapping wood strands outlined in black, some hatched with grain so clusters read darker. Rugged and construction-y, but a different idea from his leaf.',
  'Procedural: about 150 overlapping strands, shading by grain hatching per strand.',
  'QA: reads as circuit board, most fragmented plate and the most ragged outline under a cut shift. Foil only.', False),
]
def rep(p): return json.load(open(f'out/{p}_rep.json'))
def fig(src,alt,cap=None): 
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure><img src="{src}" alt="{html.escape(alt)}" loading="lazy">{c}</figure>'
blocks=[]
for num,key,p,name,badge,build,desc,how,risk,ink in OPTS:
    r=rep(p)
    rend=sorted(glob.glob(f'renders/{key}_r*.jpg'))
    left=[]
    if rend:
        for i,f in enumerate(rend[:2]):
            left.append(fig('img/'+os.path.basename(f), f'{name} photo simulation', 'Photo simulation (our exact plate, AI lighting pass).' if i==0 else None))
    left.append(fig(f'img/{key}_card.jpg', f'{name} on the full card front', 'Full card front, exact plate, local foil simulation.'))
    if ink and os.path.exists(f'site/img/{key}_card-ink.jpg'):
        left.append(fig(f'img/{key}_card-ink.jpg', f'{name} in metallic gold ink', 'Same pattern in metallic gold ink (muted, sinks into the black paper).'))
    b={'pick':'<span class="badge pick">my pick</span>','up':'<span class="badge up">upgrade</span>','ink':'<span class="badge ink">ink-friendly</span>'}.get(badge,'')
    plate = fig(f'img/{key}_plate.jpg','plate','Plate, black = foil') if key!='N8' else fig('img/N8_plate179M.jpg','179M plate','179M plate')
    extra = fig('img/N8_plate2.jpg','second gold plate','Second-gold plate') if key=='N8' else ''
    ivr=r.get('ink_variant') or {}
    inkrow=f'<dt>In metallic ink</dt><dd>{ivr.get("black_pct")}% black, knockouts ≥ 0.25 mm</dd>' if ink and ivr else ''
    f2=f'<dt>Second gold</dt><dd>{r.get("foil2_share_of_gold_pct")}% of the gold</dd>' if key=='N8' else ''
    blocks.append(f'''
  <article class="opt" id="opt-{num}">
    <div class="left">{''.join(left)}</div>
    <div class="side">
      <div class="title"><span class="num">{num}</span><h3>{name}</h3>{b}</div>
      <div class="eyebrow">{build}</div>
      <p>{desc}</p>
      <div class="trio">{fig(f"img/{key}_foil.jpg",name+" foil sim","Foil sim")}{fig(f"img/{key}_2d.jpg",name+" flat","Flat 2D")}{fig(f"img/{key}_loupe.jpg",name+" loupe","Loupe 4×, 6 mm")}</div>
      <div class="trio">{plate}{extra}</div>
      <dl><dt>Black showing</dt><dd>{r["black_pct"]}% of the window</dd><dt>Knockouts</dt><dd>median {r["knock_mm"]["median"]} mm, p5 {r["knock_mm"]["p5"]} mm</dd><dt>Foil lines</dt><dd>median {r["foil_mm"]["median"]} mm, p5 {r["foil_mm"]["p5"]} mm</dd>{f2}{inkrow}<dt>How it's made</dt><dd>{how}</dd></dl>
      <p class="risk">{risk}</p>
    </div>
  </article>''')
s=open('site/index.html').read()
s=s.replace('<!--OPTIONS-->', '<section style="display:grid;gap:8px"><h2>The options</h2><p class="meta">Order is my ranking. Foil sims show the 179M antique gold as a screen stand-in; real foil moves with the light. 26 mm CC, true scale before zoom.</p></section>'+''.join(blocks))
qa=open('qa/QA_html.txt').read() if os.path.exists('qa/QA_html.txt') else '<p class="meta">QA pending.</p>'
s=s.replace('<!--QA-->',qa)
os.makedirs('pub',exist_ok=True); open('pub/index.html','w').write(s)
for f in glob.glob('renders/*.jpg'): shutil.copy(f,'site/img/'+os.path.basename(f))
print(len(s))
