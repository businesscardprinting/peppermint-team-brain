import sys,json,os; sys.path.insert(0,'/tmp/ppad')
from ppsvg import *
HX=json.load(open('/tmp/ppad/foilhex.json')); HX.update({'Antique Gold 176-2M':'#8c7447','Clear Gloss':'#00000000'})
PAIRS=[("Ebony","#0b0b0c","Matte Gold","171M","satin"),("Ebony","#0b0b0c","White","P92","pigment"),("Racing Green","#2f3d3b","Yellow Gold","101","mirror"),("Forest","#2e4a3d","Antique Gold","176-2M","satin"),
("Loch Blue","#2f3546","Silver","120","mirror"),("Sapphire","#344766","Champagne","P81","pigment"),("Cobalt","#3a4a5f","Matte Silver","123M","satin"),("Claret","#56333a","Rose Gold","117-3","mirror"),
("Bitter Chocolate","#463a34","LT Copper","194","mirror"),("Bark","#4b3d35","Warm Gold","104","mirror"),("Slate","#3a4044","Holographic","L2-004","holo"),("Smoke","#77736f","Black","162-9","gloss"),
("Candy Pink","#f2bcc2","Copper/Bronze","115-1","mirror"),("Mist","#efe6d4","Light Gold","113A","mirror"),("Natural","#f0eadb","Green","140-9","mirror"),("Pristine White","#f7f7f3","Blue Holographic","L5-004D","holo"),
("Factory Yellow","#f6d417","Black","162-9","gloss"),("Mandarin","#ec7032","White","P92","pigment"),("Bright Red","#c8282c","Matte Gold","171M","satin"),("Lavender","#b9aad3","Silver","120","mirror"),
("Marrs Green","#00807a","Clear Gloss","","clear"),("Adriatic","#33729f","Holo Glitter Silver","L2-010","holo"),("Real Grey","#bcbfb5","Red","130","mirror"),("Citrine","#f5ad36","Prussian Blue","P95","pigment")]
def fhex(n,c):
    k=f'{n} {c}'.strip()
    for kk,v in HX.items():
        if kk.replace('*','')==k or kk.startswith(k): return v
    return '#888888'
W,H=88.9,50.8
SER=('Libre Caslon Display',400)
out=[]
for i,(paper,phex,fn,fc,beh) in enumerate(PAIRS):
    no=f'{i+1:02d}'
    col=fhex(fn,fc)
    if beh=='clear':
        # preview: slightly darker glossy version of the paper
        import colorsys
        r,g,b=[int(phex[k:k+2],16)/255 for k in (1,3,5)]; col='#%02x%02x%02x'%tuple(int(v*255*0.86) for v in (r,g,b))
    pl=[]; el=[]
    def put(e): el.append(e); pl.append(e.replace(col,'#000'))
    t,_=text(f'PAIRING {no}','Geist',600,5.8,6,9.5,col,track=140); put(t)
    t,_=text('Aa',*SER,58,5.2,33.5,col); put(t)
    t,_=text(paper.upper(),'Geist',600,6.4,6,41.0,col,track=80); put(t)
    t,_=text(f'{fn} {fc}'.strip(),'Geist',500,6.4,6,44.6,col,track=20); put(t)
    put(f'<rect x="{W-6-34:.2f}" y="8.4" width="34" height="34" fill="{col}"/>')
    slug=f'pairing-{no}_{paper.lower().replace(" ","-")}_x_{(fn+" "+fc).strip().lower().replace(" ","-").replace("/","-")}'
    open(f'/tmp/ppad/pd/{slug}.svg','w').write(svg(W,H,''.join(el),bg=phex))
    open(f'/tmp/ppad/pd/plates/{slug}_foil.svg','w').write(svg(W,H,''.join(pl)))
    out.append(dict(no=no,paper=paper,paper_hex=phex,foil=f'{fn} {fc}'.strip(),behaviour=beh,slug=slug,preview_hex=col))
json.dump(out,open('/tmp/ppad/pd/pairs.json','w'),indent=1)
import cairosvg
for o in out: cairosvg.svg2png(url=f"/tmp/ppad/pd/{o['slug']}.svg",write_to=f"/tmp/ppad/pd/{o['slug']}.png",output_width=1400)
print(len(out))
