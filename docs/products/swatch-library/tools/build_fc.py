import sys,json,os,re; sys.path.insert(0,'/tmp/ppad')
from ppsvg import *
HX=json.load(open('/tmp/ppad/foilhex.json'))
HX.update({'Antique Gold 176-2M':'#8c7447','Satin Gold 177M':'#b58e55','Clear Gloss':'#f1f0ea'})
SER=('Libre Caslon Display',400); SANS=('Geist',500); SANSR=('Geist',400)
W,H=127,177.8; M=9
OUT='/tmp/ppad/fc/'; os.makedirs(OUT+'plates',exist_ok=True)
ROWS=[[('Matte Gold','171M','SATIN'),('Yellow Gold','101','MIRROR'),('Warm Gold','104','MIRROR'),('Light Gold','113A','MIRROR'),('Antique Gold','176-2M','SATIN')],
 [('Champagne','P81','PIGMENT'),('Rose Gold','117-3','MIRROR'),('LT Copper','194','MIRROR'),('Copper/Bronze','115-1','MIRROR'),('Satin Gold','177M','SATIN')],
 [('Silver','120','MIRROR'),('Matte Silver','123M','SATIN'),('White','P92','PIGMENT'),('Black','162-9','GLOSS'),('Clear Gloss','','CLEAR')],
 [('Red','130','MIRROR'),('Orange','117-7','MIRROR'),('Blue','150-5','MIRROR'),('Prussian Blue','P95','PIGMENT'),('Green','140-9','MIRROR')],
 [('Baby Pink','P83-2-2','PIGMENT'),('Cyan','144-1','MIRROR'),('Holographic','L2-004','HOLO'),('Blue Holographic','L5-004D','HOLO'),('Holo Glitter Silver','L2-010','HOLO')]]
ROWNAMES=['GOLDS','WARM METALS','SILVER, WHITE, BLACK, CLEAR','COLOURS','SOFT & HOLOGRAPHIC']
def key(n,c): return f'{n} {c}'.strip()
def hexof(n,c):
    k=key(n,c)
    for kk in HX:
        if kk.replace('*','').startswith(k) or kk==k: return HX[kk]
    return HX.get(k,'#999999')
INK='#1a1a1a'
plates={}
def add_plate(code,el): plates.setdefault(code,[]).append(el)
# ---------- FRONT
fb=[]; defs=['<defs>']
fb.append(logo(M,9,4.0,mark='#FF4D5E',word=INK))
t,_=text('EDITION 02',*SANS,5.5,W-M,12.6,INK,track=180,anchor='end'); fb.append(t)
t,_=text('The Foil Card',*SER,30,M,29.5,INK); fb.append(t)
t,_=text('25 hot foils, sorted by how they move in the light.',*SANSR,6.6,M,35.5,'#4a4a48'); fb.append(t)
gx0,gy0=M,41.5; px=(W-2*M-17)/4; sw=17; py=26.6
for r,row in enumerate(ROWS):
    y=gy0+r*py
    for c,(n,code,beh) in enumerate(row):
        x=gx0+c*px; col=hexof(n,code); pid=f'foil-{(code or "clear").replace("/","-")}'
        fill=col
        if beh=='HOLO':
            gid=f'g{r}{c}'; defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{col}"/><stop offset=".45" stop-color="#d8c8e8"/><stop offset=".7" stop-color="#a8e0d0"/><stop offset="1" stop-color="{col}"/></linearGradient>'); fill=f'url(#{gid})'
        el=f'<rect id="{pid}" x="{x:.3f}" y="{y:.3f}" width="{sw}" height="{sw}" fill="{fill}"/>'
        if beh=='CLEAR': el=f'<rect id="{pid}" x="{x:.3f}" y="{y:.3f}" width="{sw}" height="{sw}" fill="{fill}" stroke="#d9d7cf" stroke-width="0.15"/>'
        fb.append(el); add_plate(pid,f'<rect x="{x:.3f}" y="{y:.3f}" width="{sw}" height="{sw}" fill="#000"/>')
        t,_=text(n,*SANS,5.4,x,y+sw+3.0,INK,track=60,upper=True); fb.append(t)
        t,_=text((code+' · ' if code else '')+beh,*SANSR,5.0,x,y+sw+5.7,'#6b6a66',track=60); fb.append(t)
defs.append('</defs>')
front=svg(W,H,''.join(defs)+''.join(fb),bg='#f6f5f0')
open(OUT+'foil-card-ed02_front.svg','w').write(front)
# ---------- BACK
WF='#ece7da'  # White P92 foil preview
bb=[]
bb.append(logo(M,9,4.0,mark=WF,word=WF)); add_plate('foil-P92',logo(M,9,4.0,mark='#000',word='#000'))
t,_=text('The Foil Card · Edition 02','Geist',600,5.8,W-M,12.6,WF,track=120,anchor='end'); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
t,_=text('On black.',*SER,30,M,29.5,WF); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
t,_=text('Foil is opaque, so it stays crisp on dark paper. Ink doesn’t.','Geist',500,6.8,M,35.5,WF); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
EIGHT=[('Matte Gold','171M'),('Yellow Gold','101'),('Rose Gold','117-3'),('Copper/Bronze','115-1'),('Silver','120'),('Matte Silver','123M'),('White','P92'),('Holographic','L2-004')]
tw=(W-2*M-3*4)/4
for i,(n,code) in enumerate(EIGHT):
    r,c=divmod(i,4); x=M+c*(tw+4); y=43+r*37
    col=hexof(n,code); pid='foil-'+code
    t,_=text('Aa',*SER,40,x-0.3,y+13.5,col); bb.append(t); add_plate(pid,t.replace(col,'#000'))
    el=f'<rect x="{x:.3f}" y="{y+17:.3f}" width="{tw:.3f}" height="7" fill="{col}"/>'; bb.append(el); add_plate(pid,el.replace(col,'#000'))
    t,_=text(n,'Geist',600,5.8,x,y+27.6,WF,track=60,upper=True); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
    t,_=text(code,'Geist',600,5.6,x,y+30.3,WF,track=60); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
# detail strip in 171M
G=hexof('Matte Gold','171M'); y0=120
t,_=text('FINE DETAIL · MATTE GOLD 171M','Geist',600,5.8,M,y0,WF,track=80); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
for k,lw in enumerate([0.1,0.15,0.25,0.5]):
    yy=y0+4+k*3.2
    el=f'<rect x="{M}" y="{yy:.3f}" width="34" height="{lw}" fill="{G}"/>'; bb.append(el); add_plate('foil-171M',el.replace(G,'#000'))
    t,_=text(f'{lw} mm','Geist',600,5.6,M+36,yy+1.2,WF); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
for k,pt in enumerate([6,8,10]):
    yy=y0+4.5+k*4.6+pt*0.12
    t,_=text(f'Very particular printing, {pt} pt','Geist',500,pt,M+58,yy+2,G); bb.append(t); add_plate('foil-171M',t.replace(G,'#000'))
# footer
q=qr('https://www.printpeppermint.com/foil?utm_source=foilcard&utm_medium=print&utm_campaign=fc02',M,147,18,WF); bb.append(q); add_plate('foil-P92',q.replace(WF,'#000'))
for k,(s,f,pt) in enumerate([('About 300 foils in the full collection.',SANSR,6.4),('Scan to see every one of them move.',SANSR,6.4)]):
    t,_=text(s,*f,pt,M+23,152+k*3.4,WF); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
t,_=text('Very particular printing.','Castoro',400,13,M+23,163.5,WF); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
t,_=text('printpeppermint.com','Geist',600,5.8,W-M,168.5,WF,track=100,anchor='end'); bb.append(t); add_plate('foil-P92',t.replace(WF,'#000'))
back=svg(W,H,''.join(bb),bg='#141414')
open(OUT+'foil-card-ed02_back.svg','w').write(back)
for pid,els in plates.items():
    open(OUT+f'plates/{pid}.svg','w').write(svg(W,H,''.join(els)))
import cairosvg
for s in ['front','back']:
    cairosvg.svg2png(url=OUT+f'foil-card-ed02_{s}.svg',write_to=OUT+f'foil-card-ed02_{s}.png',output_width=2000)
print(len(plates),'plates')
