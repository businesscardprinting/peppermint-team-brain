import json
SLUG='die-cut-placemats-seth-godin-by-the-way-bakery'
B='https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/portfolio/case-studies/seth-godin-btw-placemats/'
W='#0a0a0a'
def img(f,alt,cap=None):
    d={'alt':alt,'src':B+f,'kind':'image','well':W,'aspect':1.7778}
    if cap: d['caption']=cap
    return d
def prose(h,body,links=None):
    d={'kind':'prose','heading':h,'body':body}
    if links: d['links']=links
    return d
dec=[
 dict(n=1,label='Paper, not print',wanted='Placemats that feel like the bakery: bright, warm and handmade, with the food as the star.',
      constraint='Anything printed would compete with what is on the plate, and a logo on every mat turns a table into an ad.',
      chose='No ink at all. The colour comes from the paper and the character from the shape, so each mat is just a clean field of colour with a curved edge.'),
 dict(n=2,label='Cut to his file, not to a template',wanted='The exact outline Seth had drawn, curves and all.',
      constraint='Our first quote assumed a standard 18.5 × 15.5 in sheet. When we measured his vector file, the shape came out at 15.5 × 21 in.',
      chose='We re-quoted to the file and cut every sheet to the outline exactly as drawn, so the scallops and corners on all 250 mats match his art.'),
 dict(n=3,label='Five colours, fifty of each',wanted='A saturated palette with black in it: colours that look good stacked, mixed down a table or on their own.',
      constraint='Every colour had to come from one heavy cover stock so the mats feel the same in the hand and lie flat together.',
      chose='Neenah Astrobrights in Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange, 50 of each. Purple and orange made the cut.'),
 dict(n=4,label='A sample before 250',wanted='Certainty about colour and weight before a single sheet was cut.',
      constraint='Colour on a screen is not colour on paper, and a bright violet can read very differently under warm bakery light.',
      chose='We mailed a sample sheet first. The run went ahead only once the sample was approved.'),
]
def decsec(d): return prose(d['label'],['Wanted: '+d['wanted'],'Constraint: '+d['constraint'],'We chose: '+d['chose']])
S=[
 prose("A husband's order",[
   "At the end of 2023 Seth Godin booked a call with us. The order he placed in January 2024 was for 250 placemats, and they weren't for him. They were for his wife, Helene Godin, founder of By the Way Bakery.",
   "There is nothing printed on them. No logo, no ink. Just heavy coloured paper, die-cut to one curved, bracket-like outline that echoes the badge in the bakery's logo, in five colours."],
   [{'href':'https://www.btwbakery.com/','label':'By the Way Bakery →'},{'href':'https://seths.blog/','label':"Seth Godin's blog →"}]),
 {'alt':'Film: five colours of die-cut paper placemats on New York tables, a hand smoothing a violet mat by a window, challah on a Friday-night table, and a long table of friends passing bread',
  'src':B+'film_16x9-5.mp4','kind':'video','well':W,'sound':True,'aspect':1.7778,'poster':B+'film_poster-9.jpg',
  'caption':'Made for Helene. Ordered by Seth. Cut by Peppermint.','duration':'PT46S','uploadDate':'2026-10-24',
  'description':'A 46-second film about the 250 die-cut placemats Seth Godin ordered from Peppermint for his wife, Helene Godin of By the Way Bakery: unprinted Neenah Astrobrights paper in five colours, cut to one shape at 15.5 × 21 inches.'},
 img('still-01-long-table-five-colours-1600.webp','A long candlelit table of friends passing challah over placemats in black, blue, green, violet and orange','Five colours, one shape.'),
 prose('Who they were for: Helene Godin',[
   "Helene spent about 22 years as a lawyer, at Columbia Records, Reader's Digest, NBC, Bloomberg and Audible, where as General Counsel she and her team saw the company through its sale to Amazon.",
   "In 2011 she opened By the Way Bakery in Hastings-on-Hudson, New York: in its own words, “an old-fashioned bakery where everything is made by hand, from scratch, in small batches. And, by the way, all of our baked goods are gluten-free, dairy-free, and Kosher certified.” Challah, babka, cookies and cakes followed her into Manhattan, Greenwich and onto Whole Foods shelves.",
   "Her stated aim is to “bring more people to the table – literally.” And, as Forbes told it, Seth's first note on her logo was: “I love your logo, but I'd love it more in purple and orange.” The placemats have both."],
   [{'href':'https://www.btwbakery.com/our-story','label':'Our story, By the Way Bakery →'},
    {'href':'https://www.forbes.com/sites/micahsolomon/2019/03/10/she-sold-audible-to-amazon-now-she-dominates-the-gluten-free-bakery-scene-in-nyc-and-at-whole-foods/','label':'Helene Godin in Forbes, 2019 →'},
    {'href':'https://www.instagram.com/bythewaybakery/','label':'@bythewaybakery on Instagram →'}]),
 img('still-04-five-astrobrights-colours-challah-dough-1600.webp','Five die-cut placemats in black, blue, green, violet and orange fanned across a steel prep table beside a tray of braided challah dough'),
 decsec(dec[0]),
 img('still-03-die-line-1600.webp','A violet sheet with a thin cream line tracing the curved, scalloped die outline of the placemat','The outline from Seth\'s own file.'),
 decsec(dec[1]),
 img('still-06-orange-placemat-at-home-1600.webp','Two hands smoothing an orange die-cut placemat flat on a wooden dining table in a lamplit New York apartment'),
 decsec(dec[2]),
 img('still-05-butcher-block-stack-1600.webp','A stack of die-cut placemats in five colours on a butcher-block table, edges lined up so the curved outline repeats in layers'),
 decsec(dec[3]),
 img('still-08-friday-night-challah-violet-1600.webp','A braided challah on a violet placemat between two lit candles and wine glasses on a Friday-night table'),
 prose('About the paper: Neenah Astrobrights',[
   "Astrobrights is Neenah's range of bright, colour-through papers and cover stocks, in 25 colours. Because the colour runs through the sheet, a die-cut edge shows the same colour as the face, with no white core.",
   "The five shades here are Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange. Astrobrights is FSC certified, and Eclipse Black, Gamma Green and Orbit Orange contain 30% post-consumer fibre."],
   [{'href':'https://www.astrobrights.com/shop/colored-cardstock','label':'Astrobrights colours at Astrobrights →'},{'href':'/paper','label':'Browse our paper library'}]),
 img('still-07-blue-placemat-coffee-cookie-1600.webp','A blue die-cut placemat by a bakery window with a cup of black coffee and a chocolate-chip cookie'),
 prose('About the film',[
   "A 46-second portrait in the key of New York independent cinema: practical light, lived-in rooms, hands rather than faces, and a long Friday-night table. The die-cut sequence traces the real outline from Seth's file, and the five colours are the five that shipped. The score is original."]),
 img('still-02-violet-placemat-bakery-window-1600.webp','A hand smoothing a violet die-cut placemat on a wooden table by a window, a street outside'),
 prose('Make your own',[
   "Placemats, menus, coasters, table cards: if it sits on a table, we can cut it to your shape and your colours, printed or not. Send us the outline and we'll check it, sample it and cut it."],
   [{'href':'/menus-programs','label':'Menus and programs'},{'href':'/business-cards/die-cut/custom-die-cut','label':'Custom die-cutting'},
    {'href':'/samples','label':'Order a sample pack'},{'href':f'/custom-quote?product=menus-programs&source=case-study:{SLUG}','label':'Start a quote'},{'href':'/book','label':'Book a design consultation'}]),
]
faq=[
 ('What did Seth Godin order from Peppermint?','250 die-cut paper placemats for his wife, Helene Godin, founder of By the Way Bakery. They are unprinted: 15.5 × 21 in, cut to the outline in his own file, 50 each in five Neenah Astrobrights colours. He ordered them in January 2024.'),
 ('Who is Helene Godin?','The founder and CEO of By the Way Bakery. Before baking she was a lawyer for about 22 years, including General Counsel at Audible, where she and her team saw the company through its sale to Amazon. She opened the bakery in Hastings-on-Hudson, New York, in 2011.'),
 ('What is By the Way Bakery?','An old-fashioned bakery where everything is made by hand, from scratch, in small batches, and all baked goods are gluten-free, dairy-free and kosher certified. It is known for challah, babka, cookies and cakes, with shops in New York and Connecticut and products at Whole Foods.'),
 ('What paper are the placemats made from?','Neenah Astrobrights cover stock in Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange. Astrobrights is a colour-through paper, so the die-cut edges are the same colour as the face.'),
 ('Why are the placemats unprinted?','The colour and the shape do the work. Without ink the food stays the focus, and the curved outline, which echoes the bakery logo, is the only decoration.'),
 ('Can you die-cut placemats or menus to a custom shape?','Yes. Send a vector outline (AI, PDF or EPS). We measure the file, confirm the finished size, send a sample sheet if you want one, and cut every piece to the outline, printed or blank, on the paper you choose.'),
 ('Can I order placemats like these?','Yes. Order a sample pack to see the colours, start a quote with your shape and quantity, or book a design consultation and we will help you choose paper and size.'),
]
row=dict(
 slug=SLUG,
 title="Seth Godin ordered 250 die-cut placemats for his wife, Helene Godin of By the Way Bakery: five Astrobrights colours, no ink, one shape",
 display_title='250 placemats for Helene',
 idea='A husband\'s order for his wife: plain paper, cut to one shape, in five colours.',
 constraint_line="No ink and no printing: 250 placemats die-cut to Seth Godin's own file at 15.5 × 21 in, 50 each in five Neenah Astrobrights colours.",
 client_name='Seth Godin for By the Way Bakery', client_url='https://www.btwbakery.com/',
 product_family='menus-programs', cluster='story:die-cut-placemats',
 hero_image=B+'still-01-long-table-five-colours-1600.webp', hero_well=W, hero_aspect=1.7778, hero_fit='cover',
 summary="In January 2024 Seth Godin ordered 250 die-cut placemats for his wife, Helene Godin, founder of By the Way Bakery, the gluten-free, dairy-free, kosher bakery she opened in Hastings-on-Hudson in 2011. Nothing is printed on them. We cut every sheet to the outline in Seth's file, 15.5 × 21 in, 50 each in Neenah Astrobrights Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange.",
 sections=S, decisions=dec, swaps=[],
 spec_items=['Quantity: 250 placemats, 50 in each of five colours','Size: 15.5 × 21 in, die-cut to the customer\'s vector outline',
  'Paper: Neenah Astrobrights cover in Eclipse Black, Blast-Off Blue, Gamma Green, Venus Violet and Orbit Orange','Print: none; colour from the paper',
  'Ordered: January 2024, by Seth Godin for Helene Godin / By the Way Bakery'],
 paper_ids=[], foil_ids=[], ink_ids=[], cmyk_ids=[], technique_ids=['die-cut'],
 studio_recipe={'inkIds':[],'foilIds':[],'paperId':None,'product':'menus-programs','techniqueIds':['die-cut']},
 keywords=['die cut placemats','custom paper placemats','custom shape placemats','paper placemats for restaurants','die cut menus','Seth Godin','Helene Godin','By the Way Bakery','Neenah Astrobrights','Astrobrights paper','gluten-free bakery New York','kosher bakery NYC'],
 faq=[{'q':q,'a':a} for q,a in faq],
 seo_title='Die-Cut Placemats: Seth Godin × By the Way Bakery | Peppermint',
 seo_description="250 unprinted placemats die-cut to Seth Godin's file for Helene Godin of By the Way Bakery: 15.5 × 21 in, five Neenah Astrobrights colours. Film and FAQ.",
)
json.dump(row,open('/tmp/sg/cs/row.json','w'),ensure_ascii=False,indent=1)
print(len(row['seo_title']),len(row['seo_description']),len(S))
txt=json.dumps(row,ensure_ascii=False).lower()
for bad in ['china','vendor','factory','made with ai','ai-generated',' ai ','914','sunny','cost','margin','ups ']:
    if bad in txt: print('FLAG',bad)
