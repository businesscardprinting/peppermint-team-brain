# PP-2026-0759 proof v3 (TEST under PREPRESS-LAW v1): page 1 customer proof, page 2 Production Key.
import numpy as np, io, cairosvg, hashlib, cv2, json, re
from PIL import Image, ImageDraw, ImageFont
from pp_brand import proof_header, proof_footer
IF='/usr/share/fonts/opentype/inter/'
def f(sz,b=False): return ImageFont.truetype(IF+('Inter-SemiBold.otf' if b else 'Inter-Regular.otf'),sz)
INK=(32,30,30); MUTE=(110,104,98); PAPER=(250,248,245); LINE=(200,195,188); RED=(196,52,52); AMB=(186,120,20); GRN=(46,125,70)
BLEED=4.5; PW,PH=252+2*BLEED,144+2*BLEED
order=json.load(open('order_0759.json')); pf=json.load(open('preflight_v3.json'))
opts=dict(re.findall(r'(Back|Size|Front|Paper|Artwork|Includes|Turnaround): ([^·]+)', order['items'][0]['options']))
opts={k:v.strip() for k,v in opts.items()}
FOIL_CUST='Raised Scodix Silver Foil'; FOIL_CODE='RF-SCX-SILVER'
V='v03'; FILES={s:{'ink':f'PP-2026-0759_{s}_1-CMYK_{V}','foil':f'PP-2026-0759_{s}_2-RF-SCX-SILVER_{V}'} for s in ('FRONT','BACK')}
W=2400; CARD_W=1000; k=CARD_W/252.0
def foil_mask(side):
    svg=open(f'PP-2026-0759_{side}_master_v1.svg').read()
    svg=svg.replace('stroke="#ff00ff"','stroke="none"').replace('fill="#0b0b0c"','fill="#000"').replace('fill="#c9ccd1"','fill="#fff"')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),scale=k*72/96))).convert('L')
def card_sim(side):
    m=foil_mask(side); b=round(BLEED*k); m=m.crop((b,b,b+CARD_W,b+round(144*k)))
    a=np.array(m).astype(np.float32)/255; h,w=a.shape
    rng=np.random.default_rng(3); base=np.full((h,w,3),(17,17,19),np.float32)+rng.normal(0,1.2,(h,w,1))
    yy,xx=np.mgrid[0:h,0:w]; grad=0.72+0.22*np.sin((xx*0.9+yy*1.6)/w*3.1)+0.06*np.sin(xx/7.0)
    blur=cv2.GaussianBlur(a,(0,0),2.2); gx=cv2.Sobel(blur,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(blur,cv2.CV_32F,0,1,ksize=3)
    light=np.clip(1+(-gx-gy)*1.6,0.55,1.45); silver=np.stack([200*grad*light,203*grad*light,209*grad*light],-1)
    sh=cv2.GaussianBlur(np.roll(np.roll(a,3,0),3,1),(0,0),3)*0.55; base=base*(1-sh[...,None])
    return Image.fromarray(np.clip(base*(1-a[...,None])+silver*a[...,None],0,255).astype(np.uint8))
def dashed_trim(im,kk,col=(150,150,150)):
    dd=ImageDraw.Draw(im); b=BLEED*kk; X1=b+252*kk; Y1=b+144*kk
    for i in range(0,int(252*kk),14): dd.line([b+i,b,min(b+i+7,X1),b],fill=col); dd.line([b+i,Y1,min(b+i+7,X1),Y1],fill=col)
    for i in range(0,int(144*kk),14): dd.line([b,b+i,b,min(b+i+7,Y1)],fill=col); dd.line([X1,b+i,X1,min(b+i+7,Y1)],fill=col)
    return im
def plate_tile(svgpath,TW):
    kk=TW/PW; im=Image.open(io.BytesIO(cairosvg.svg2png(url=svgpath,output_width=TW,background_color='white'))).convert('RGB'); return dashed_trim(im,kk)
def comp_tile(side,TW):
    kk=TW/PW; c=card_sim(side).resize((round(252*kk),round(144*kk)))
    can=Image.new('RGB',(TW,round(PH*kk)),(17,17,19)); can.paste(c,(round(BLEED*kk),round(BLEED*kk))); return dashed_trim(can,kk)
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w_ in words:
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=font)>maxw and cur: lines.append(cur); cur=w_
        else: cur=t
    if cur: lines.append(cur)
    return lines
# ================= PAGE 1: customer proof =================
P1=Image.new('RGB',(W,4200),PAPER); d=ImageDraw.Draw(P1)
y=proof_header(P1,100,70,W-100,f'PROOF v3  ·  {order["order_number"]}','Restockbox  ·  Mike & Mary  ·  500 business cards, raised silver foil both sides',f(40,True),f(26))
d.line([100,y-20,W-100,y-20],fill=(225,220,214),width=2); y+=10
for i,side in enumerate(('FRONT','BACK')):
    x=100+i*(CARD_W+200); d.text((x,y),f'{side}  ·  3.5 x 2 in finished',font=f(30,True),fill=INK)
    c=card_sim(side); P1.paste(c,(x,y+50)); dd=ImageDraw.Draw(P1); s=round(1/8*72*k)
    dd.rectangle([x+s,y+50+s,x+CARD_W-1-s,y+50+c.height-1-s],outline=(80,160,255),width=2)
    d.rectangle([x-1,y+49,x+CARD_W,y+50+c.height],outline=LINE,width=1)
    d.text((x,y+60+c.height),'Blue line = safe area (1/8 in inside the cut).' if i==0 else f'Silver = {FOIL_CUST}. Black = rich black, edge to edge.',font=f(22),fill=MUTE)
y=y+50+round(144*k)+80
# spec block from the live order
d.text((100,y),'Your order',font=f(30,True),fill=INK); d.text((W-100,y+6),f'Specs read live from order {order["order_number"]} · {order["read_at"]}',font=f(19),fill=MUTE,anchor='ra'); y+=50
inhand = order['in_hand_date'] or ('No hard date' if order['no_hard_date'] else 'Not given yet: we print as soon as you approve')
specs=[('Product',order['items'][0]['name']),('Quantity',str(order['items'][0]['qty'])),('Finished size',opts['Size']),
       ('Paper',opts['Paper']),('Inks (both sides)','CMYK process: rich black C60 M40 Y40 K100, edge to edge'),('Foil (both sides)',f'{FOIL_CUST}  ·  code {FOIL_CODE}'),
       ('Front',opts['Front']),('Back',opts['Back']),('In-hand date',inhand),('Turnaround',opts['Turnaround'])]
colw=(W-200)//2; rowh=86
d.rectangle([100,y,W-100,y+rowh*5+20],outline=LINE,width=2)
for i,(kk_,v) in enumerate(specs):
    cx=130+(i%2)*colw; cy=y+18+(i//2)*rowh
    d.text((cx,cy),kk_.upper(),font=f(17,True),fill=MUTE)
    ln=wrap(d,v,f(21),colw-60); d.text((cx,cy+24),ln[0]+(' …' if len(ln)>2 else ''),font=f(21),fill=INK)
    if len(ln)>1: d.text((cx,cy+50),ln[1],font=f(21),fill=INK)
y+=rowh*5+60
# chips
d.text((100,y),'Colours and finishes',font=f(26,True),fill=INK); y+=44
chips=[((14,14,16),'Rich black','C60 M40 Y40 K100 (CMYK ink, both sides)'),(None,FOIL_CUST,f'{FOIL_CODE} · one raised foil colour, both sides')]
for i,(col,t1,t2) in enumerate(chips):
    x=100+i*1100; sw=Image.new('RGB',(90,90),col or (0,0,0))
    if col is None:
        g=np.linspace(150,235,90); arr=np.stack([np.tile(g,(90,1))]*3,-1).astype(np.uint8); sw=Image.fromarray(arr)
    P1.paste(sw,(x,y)); d.rectangle([x,y,x+89,y+89],outline=LINE)
    d.text((x+110,y+12),t1,font=f(24,True),fill=INK); d.text((x+110,y+48),t2,font=f(20),fill=MUTE)
y+=130
# separations
d.text((100,y),'Print separations: what prints where',font=f(30,True),fill=INK); y+=46
d.text((100,y),'Each ink and each finish gets its own file. Foil masks are black and white: black (K 100%) is where the foil goes, white gets nothing.',font=f(22),fill=MUTE); y+=50
TW=680
for side in ('FRONT','BACK'):
    d.text((100,y),side,font=f(26,True),fill=INK); y+=40
    tiles=[('Composite (what you hold)','Ink + foil together',comp_tile(side,TW),''),
           ('1 · Ink: CMYK process','Rich black C60 M40 Y40 K100, edge to edge',plate_tile(f'plates_v3/{FILES[side]["ink"]}.svg',TW),FILES[side]['ink']),
           (f'2 · Foil mask: {FOIL_CUST}',f'{FOIL_CODE} · black = foil, white = nothing',plate_tile(f'plates_v3/{FILES[side]["foil"]}.svg',TW),FILES[side]['foil'])]
    th=max(t[2].height for t in tiles)
    for i,(t1,t2,im,fn) in enumerate(tiles):
        x=100+i*(TW+80); P1.paste(im,(x,y)); d.rectangle([x-1,y-1,x+im.width,y+im.height],outline=LINE,width=1)
        d.text((x,y+th+12),t1,font=f(22,True),fill=INK); d.text((x,y+th+42),t2,font=f(20),fill=MUTE)
        if fn: d.text((x,y+th+70),fn+'.pdf',font=f(19),fill=(120,114,108))
    y+=th+120
d.text((100,y),'Dashed grey line = the cut (3.5 x 2 in). Art past it is 1/16 in bleed and is trimmed off. The black runs solid under the foil; the foil is applied on top.',font=f(21),fill=MUTE); y+=64
d.text((100,y),'What we did for press',font=f(26,True),fill=INK); y+=44
notes=['1. Your RB cube is redrawn as clean vector art: every cube edge runs dead straight with crisp corners, and the R and B curves are smooth.',
'2. RESTOCKBOX is re-set in a real serif typeface matched to your letters, so the foil edges come out crisp.',
'3. The chrome bevel becomes real raised mirror-silver foil. The metal does the shining.',
'4. The back is set from your file, letter for letter, with the fine serifs a hair heavier so the raised foil holds them.']
for n in notes: d.text((100,y),n,font=f(23),fill=INK); y+=40
y+=20; d.text((100,y),'Questions before we print',font=f(26,True),fill=INK); y+=44
qs=['A. Your file says "eBAY"; eBay writes its own name "eBay". Keep it as you have it, or switch?',
'B. Is there a date you need these in hand? If not, we print as soon as you approve.']
for q in qs: d.text((100,y),q,font=f(23),fill=INK); y+=40
y+=24
d.text((100,y),'Foil and black on screen are a simulation. Nothing prints until you approve: click Approve Proof on your order page, or reply "approved".',font=f(23,True),fill=INK); y+=60
proof_footer(P1,100,y,f(20)); d.text((W-100,y+11),'Page 1 of 2 · Proof',font=f(19),fill=MUTE,anchor='rm'); y+=50
P1=P1.crop((0,0,W,y))
# ================= PAGE 2: Production Key =================
P2=Image.new('RGB',(W,3400),PAPER); d=ImageDraw.Draw(P2)
y=proof_header(P2,100,70,W-100,f'PRODUCTION KEY  ·  {order["order_number"]}  ·  {V}','For the press: read this page before you run the job',f(40,True),f(26))
d.line([100,y-20,W-100,y-20],fill=(225,220,214),width=2); y+=10
# job box
pri = 'PRIORITY' if order['design_priority'] not in (None,'normal') else 'Normal priority'
job=[('Order',f'{order["order_number"]}  (quote {order["quote_number"]})'),('Line','Quick Ship, raised digital foil'),('Quantity','500'),
     ('Finished size','3.5 x 2 in, square corners · page 3.625 x 2.125 in (1/16 in bleed), TrimBox set'),('Stock','16pt smooth matte, both sides printed'),
     ('In-hand date','None given (asked the customer 4 Oct) · run as soon as the proof is approved'),('Priority',pri),('Turnaround','About 4 business days from approval, then ground')]
d.rectangle([100,y,W-100,y+4*86+20],outline=LINE,width=2)
for i,(kk_,v) in enumerate(job):
    cx=130+(i%2)*colw; cy=y+18+(i//2)*86
    d.text((cx,cy),kk_.upper(),font=f(17,True),fill=MUTE); d.text((cx,cy+24),wrap(d,v,f(21),colw-60)[0],font=f(21),fill=INK)
y+=4*86+60
# plate table
d.text((100,y),'Plates (press order) · all plates share one page and register by position',font=f(26,True),fill=INK); y+=46
cols=[100,260,1010,1560]; hdr=['Seq','File (PDF = print file, SVG = review copy)','Process / code','What it is']
for c_,h_ in zip(cols,hdr): d.text((c_,y),h_.upper(),font=f(17,True),fill=MUTE)
y+=34
rows=[]
for s in ('FRONT','BACK'):
    rows.append((f'{s} 1',FILES[s]['ink']+'.pdf','CMYK','Rich black C60 M40 Y40 K100 flood, full bleed'))
    rows.append((f'{s} 2',FILES[s]['foil']+'.pdf',FOIL_CODE,'Mask: K100 = raised silver foil, white = none. Prints ON TOP of the black.'))
for r in rows:
    d.line([100,y-8,W-100,y-8],fill=(225,220,214))
    for c_,v in zip(cols,r): d.text((c_,y),v,font=f(20 if c_!=260 else 19),fill=INK)
    y+=44
y+=24
rules=['• No knockout under the foil: the black prints solid and the raised foil lays over it.',
'• Foil = Raised Scodix Silver (RF-SCX-SILVER), one foil colour, both sides. Not a hot-foil Chenhui code.',
'• Masks are pure K100 (0/0/0/100). Any other colour in a mask file is an error: stop and tell us.',
'• Small text and hairlines in the CMYK files are K100. Rich black only for floods.']
for r_ in rules: d.text((100,y),r_,font=f(21),fill=INK); y+=36
y+=30
# pay attention
d.text((100,y),'Pay attention to',font=f(26,True),fill=AMB); y+=44
pay=['• Front tagline PREMIUM RESELL DROPS: caps about 7 pt tall (≈10 pt type), right at the raised-foil text floor. Hold the letter edges; tell us before running if it fills in.',
'• Back fine serifs and the tapered rule tips: ~3.6% of the stroke length is under 0.5 pt. The tips may round slightly; that is accepted.',
'• Open customer questions: "eBAY" vs "eBay" on the back, and in-hand date. Run only from the files of the APPROVED proof version.',
'• Order notes: none.']
for p_ in pay:
    for ln in wrap(d,p_,f(21),W-260): d.text((100,y),ln,font=f(21),fill=INK); y+=34
    y+=6
y+=24
# preflight
d.text((100,y),'Preflight (PREPRESS-LAW §6)',font=f(26,True),fill=INK); s_=pf['summary']
d.text((W-100,y+6),f'Automated file checks: {s_["PASS"]} pass · {s_["RISK"]} risk · {s_["FAIL"]} fail',font=f(20),fill=MUTE,anchor='ra'); y+=46
data_checks=[('A1','RISK','Order spec vs art: matches on product, size, stock, both-side raised silver, rich-black flood, 500. One mismatch: the order text says "eBay", the art says "eBAY" (asked).'),
('A3','PASS','No OPEN item blocks print files; the in-hand date is OPEN (asked) and is not needed to print.'),
('A4','PASS','PP number on every page and file.'),
('D4','PASS','One raised foil colour (silver), on the Quick Ship list.'),
('D5','PASS','Raised foil on a laminated 16pt smooth matte sheet (Quick Ship standard).'),
('I3','PASS','Every name, number and email matches the customer file letter for letter (checked v1).')]
auto=[(c['id'],c['status'],c['detail']) for c in pf['checks'] if c['status']!='PASS' or c['id'] in ('B1','D2','D3','B2','B5b')]
seen=set(); auto2=[]
for c in auto:
    key=(c[0],c[2][:40])
    if key not in seen: seen.add(key); auto2.append(c)
def tidy(t): return t.replace('[(0.0, 0.0, 0.0, 1.0)]','K100 only (0/0/0/100)')
for cid,st,det in [(a,b,tidy(c)) for a,b,c in data_checks+auto2[:9]]:
    col={'PASS':GRN,'RISK':AMB,'FAIL':RED}[st]
    d.text((100,y),cid,font=f(20,True),fill=INK); d.text((180,y),st,font=f(20,True),fill=col)
    for j,ln in enumerate(wrap(d,det,f(19),W-420)[:2]): d.text((300,y+j*28),ln,font=f(19),fill=INK)
    y+=62
y+=20
d.text((100,y),'If the press makes a judgment call (stock swap, foil change, size tweak), log it as an AS-BUILT note on the order so our records and reorders stay true.',font=f(21,True),fill=INK); y+=60
proof_footer(P2,100,y,f(20)); d.text((W-100,y+11),'Page 2 of 2 · Production Key',font=f(19),fill=MUTE,anchor='rm'); y+=50
P2=P2.crop((0,0,W,y))
P1.save('PP-2026-0759_proof_v3_p1.jpg',quality=92); P2.save('PP-2026-0759_proof_v3_p2.jpg',quality=92)
P1.save('PP-2026-0759_proof_v3.pdf',resolution=200,save_all=True,append_images=[P2])
print(P1.size,P2.size,hashlib.sha256(open('PP-2026-0759_proof_v3_p1.jpg','rb').read()).hexdigest()[:12])
