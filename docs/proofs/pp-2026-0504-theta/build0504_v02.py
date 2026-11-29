# PP-2026-0504 THETA v02 rebuild: symmetric, smooth vector from James's 750x930 rendering.
# Logo (y<732): soft masks mirrored about the axis and averaged (exact symmetry), 8x upsample, gentle blur, potrace.
# Geometry overrides: frame bars, posts, beads, falling dots, underline + dot = exact primitives on the axis.
# THETA wordmark: traced as-is (no symmetrising, no refit) with the same smooth pipeline. Not redrawn.
import numpy as np, cv2, potrace, sys
from PIL import Image
SRC='/home/claude/r92/0504/in/src.jpeg'; OUT='/home/claude/r92/0504/out'
AX=372.0; UP=8
a=np.array(Image.open(SRC).convert('RGB')).astype(np.float32)
r,g,b=a[...,0],a[...,1],a[...,2]; lum=0.299*r+0.587*g+0.114*b
goldS=np.clip(((r-b)-22)/(55-22),0,1)*np.clip((r-90)/40,0,1)
blkS=np.clip((215-lum)/(215-45),0,1)*(1-goldS)
H,W=lum.shape
def mirror(m):
    M=np.float32([[-1,0,2*AX],[0,1,0]]); return cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=0)
LOGO_Y=732
def S(v): return int(round(v*UP))
def prep(m, sym, sigma=0.75):
    m=m.copy()
    if sym: m=(m+mirror(m))/2
    big=cv2.resize(m,(W*UP,H*UP),interpolation=cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(big,(0,0),sigma*UP)
    return big>0.5
# --- logo region
gl=goldS.copy(); gl[LOGO_Y:]=0
bl=blkS.copy(); bl[LOGO_Y:]=0
GB=prep(gl,True,1.4); BB=prep(bl,True,0.6)
GB2=prep(gl,True,2.6); GB[S(548):]=GB2[S(548):]       # bottom sand mound: smoother top edge
BB[S(341.6):S(416.6), S(AX-6.5):S(AX+6.5)]=True            # neck: black bar runs under the falling sand (no white halos)
# remove traced versions of geometric parts from gold, then draw primitives
geo=np.zeros_like(GB,dtype=np.uint8)
erase=np.zeros_like(GB,dtype=np.uint8)
HW=190; BAR=[(70,96.6),(654,680.6)]; POST=158.0; PW=7.6; BEAD_R=11.4; BEADS=[368.6,393.4]
for y0,y1 in BAR:
    cv2.rectangle(erase,(S(AX-HW-4),S(y0-3)),(S(AX+HW+4),S(y1+3)),1,-1)
for sx in (-1,1):
    cx=AX+sx*POST
    cv2.rectangle(erase,(S(cx-9),S(96)),(S(cx+9),S(655)),1,-1)
    for by in BEADS: cv2.circle(erase,(S(cx),S(by)),S(BEAD_R+5),1,-1)
# falling dots (below the neck) + their exact sizes (centre y, diameter)
DOTS=[(435.0,9.4),(455.4,9.2),(476.4,9.6),(498.6,9.8),(520.1,8.4),(541.2,7.6)]
for y,d in DOTS: cv2.circle(erase,(S(AX),S(y)),S(d/2+3),1,-1)
cv2.rectangle(erase,(S(AX-9),S(337)),(S(AX+9),S(424)),1,-1)
GB=GB&(erase==0)
def rrect(img,x0,y0,x1,y1,rad):
    x0,y0,x1,y1,rad=S(x0),S(y0),S(x1),S(y1),S(rad)
    cv2.rectangle(img,(x0+rad,y0),(x1-rad,y1),1,-1); cv2.rectangle(img,(x0,y0+rad),(x1,y1-rad),1,-1)
    for cx,cy in [(x0+rad,y0+rad),(x1-rad,y0+rad),(x0+rad,y1-rad),(x1-rad,y1-rad)]: cv2.circle(img,(cx,cy),rad,1,-1,lineType=cv2.LINE_AA)
for y0,y1 in BAR: rrect(geo,AX-HW,y0,AX+HW,y1,3.0)
for sx in (-1,1):
    cx=AX+sx*POST
    cv2.rectangle(geo,(S(cx-PW/2),S(95)),(S(cx+PW/2),S(656)),1,-1)
    for by in BEADS: cv2.circle(geo,(S(cx),S(by)),S(BEAD_R),1,-1,lineType=cv2.LINE_AA)
for y,d in DOTS: cv2.circle(geo,(S(AX),S(y)),S(d/2),1,-1,lineType=cv2.LINE_AA)
# neck: dot, down-pointing drop, dot, up-pointing drop (exact, on the axis)
def drop(img,cy,w,h,point):   # teardrop: round end radius w/2, pointed end at distance h
    rr=w/2; pts=[]
    if point=='up': tip=cy-h/2; c=cy+h/2-rr
    else: tip=cy+h/2; c=cy-h/2+rr
    import math
    for t in np.linspace(0,math.pi*2,400):
        x=math.sin(t); yv=-math.cos(t)          # t=0 top
        # blend circle -> tip: y beyond centre towards the tip stretched
        if point=='up':
            y=c+rr*yv if yv>0 else c+(c-tip)*yv; xx=AX+rr*x*(1 if yv>0 else (1+yv)**0.85*1.0+0*(x))
            if yv<=0: xx=AX+rr*x*((1+yv)**0.7)
        else:
            y=c+rr*yv if yv<0 else c+(tip-c)*yv; xx=AX+rr*x*(1 if yv<0 else (1-yv)**0.7)
        pts.append([S(xx),S(y)])
    cv2.fillPoly(img,[np.array(pts,np.int32)],1,lineType=cv2.LINE_AA)
cv2.circle(geo,(S(AX),S(343.9)),S(5.0),1,-1,lineType=cv2.LINE_AA)
drop(geo,357.0,6.0,13.0,'down')
cv2.circle(geo,(S(AX),S(380.3)),S(5.0),1,-1,lineType=cv2.LINE_AA)
drop(geo,406.5,9.0,22.0,'up')
GB=GB|(geo>0)
# --- THETA wordmark (black, not symmetrised), underline (gold, geometric)
tw=blkS.copy(); tw[:LOGO_Y]=0; tw[890:]=0
TB=prep(tw,False,0.55)
UL=np.zeros_like(GB,dtype=np.uint8)
ULW_MM=0.25; FRONT_S=102.05/708.0          # pt per src px on the front (36 mm lockup)
ulw=ULW_MM/25.4*72/FRONT_S                 # in src px
ULY=908.4; L_OUT=275.0; L_IN=32.0; DOT_R=6.6
cv2.rectangle(UL,(S(AX-L_OUT),S(ULY-ulw/2)),(S(AX-L_IN),S(ULY+ulw/2)),1,-1)
cv2.rectangle(UL,(S(AX+L_IN),S(ULY-ulw/2)),(S(AX+L_OUT),S(ULY+ulw/2)),1,-1)
cv2.circle(UL,(S(AX),S(ULY)),S(DOT_R),1,-1,lineType=cv2.LINE_AA)
def trace(mask, alphamax=1.0):
    bm=potrace.Bitmap(~mask.astype(bool))
    pl=bm.trace(turdsize=60, alphamax=alphamax, opticurve=True, opttolerance=0.25)
    d=[]
    for c in pl:
        sp=c.start_point; d.append(f'M{sp.x/UP:.3f},{sp.y/UP:.3f}')
        for seg in c.segments:
            if seg.is_corner: d.append(f'L{seg.c.x/UP:.3f},{seg.c.y/UP:.3f}L{seg.end_point.x/UP:.3f},{seg.end_point.y/UP:.3f}')
            else: d.append(f'C{seg.c1.x/UP:.3f},{seg.c1.y/UP:.3f} {seg.c2.x/UP:.3f},{seg.c2.y/UP:.3f} {seg.end_point.x/UP:.3f},{seg.end_point.y/UP:.3f}')
        d.append('Z')
    return ''.join(d)
paths={'gold_logo':trace(GB),'black_logo':trace(BB),'theta_word':trace(TB),'underline':trace(UL>0,alphamax=1.0)}
import json; json.dump(paths,open(f'{OUT}/paths_src.json','w'))
np.save(f'{OUT}/GB.npy',np.packbits(GB)); np.save(f'{OUT}/BB.npy',np.packbits(BB))
print({k:len(v) for k,v in paths.items()}, GB.shape)

# ===== plates (run after the build above; reloads GB/BB from out/) =====
import json, numpy as np, cv2, pikepdf, potrace, sys
sys.path.insert(0,'/home/claude/r92/scripts')
D='/home/claude/r92/0504/out'; UP=8; AX=372.0
P=json.load(open(f'{D}/paths_src.json'))
GB=np.unpackbits(np.load(f'{D}/GB.npy'))[:7440*6000].reshape(7440,6000).astype(bool)
BB=np.unpackbits(np.load(f'{D}/BB.npy'))[:7440*6000].reshape(7440,6000).astype(bool)
PW,PH,BL=162.0,270.0,9.0
SF=102.05/708.0; SB=0.115
def mm2srcpx(mm,s): return mm/25.4*72/s
def trace(mask):
    bm=potrace.Bitmap(~mask); pl=bm.trace(turdsize=60,alphamax=1.0,opticurve=True,opttolerance=0.25); d=[]
    for c in pl:
        sp=c.start_point; d.append(f'M{sp.x/UP:.3f},{sp.y/UP:.3f}')
        for seg in c.segments:
            if seg.is_corner: d.append(f'L{seg.c.x/UP:.3f},{seg.c.y/UP:.3f}L{seg.end_point.x/UP:.3f},{seg.end_point.y/UP:.3f}')
            else: d.append(f'C{seg.c1.x/UP:.3f},{seg.c1.y/UP:.3f} {seg.c2.x/UP:.3f},{seg.c2.y/UP:.3f} {seg.end_point.x/UP:.3f},{seg.end_point.y/UP:.3f}')
        d.append('Z')
    return ''.join(d)
def disk(r): r=max(1,int(round(r))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
# theta symbol only (ring + bar): open away the ~3 px glass outline
sym=cv2.morphologyEx(BB.astype(np.uint8),cv2.MORPH_OPEN,disk(5*UP/2))>0
glass=BB&~sym
def choke(m,mm,s): return m & ~(cv2.dilate(GB.astype(np.uint8),disk(mm2srcpx(mm,s)*UP))>0)
uvF=choke(sym,0.30,SF)
# back UV: glass outline thickened to ~0.2 mm so the gloss line holds (Pressman note 1)
glass_thick=cv2.dilate(glass.astype(np.uint8),disk(mm2srcpx(0.045,SB)*UP))>0
uvB=choke(BB|glass_thick,0.20,SB)
# front ink runs 0.15 mm under the foil where they meet (no white slivers if foil shifts)
spread=cv2.dilate(BB.astype(np.uint8),disk(mm2srcpx(0.15,SF)*UP))>0
P['black_logo_spread']=trace(BB|(spread&GB))
uvB=cv2.morphologyEx(uvB.astype(np.uint8),cv2.MORPH_OPEN,disk(1.0*UP))>0   # drop slivers < ~2 px
P['uv_front']=trace(uvF); P['uv_back']=trace(uvB)
json.dump(P,open(f'{D}/paths_all.json','w'))
def pdops(d):
    import re; out=[]
    for cmd,args in re.findall(r'([MLCZ])([^MLCZ]*)',d):
        nums=[float(v) for v in re.findall(r'-?\d+\.?\d*',args)]
        if cmd=='M': out.append(f'{nums[0]:.3f} {nums[1]:.3f} m')
        elif cmd=='L': out.append(f'{nums[0]:.3f} {nums[1]:.3f} l')
        elif cmd=='C': out.append(' '.join(f'{v:.3f}' for v in nums)+' c')
        else: out.append('h')
    return '\n'.join(out)
def plate(name, parts, s, cy_src, cy_pt=135.0, flood=None):
    e=81-AX*s; f=PH-(cy_pt-cy_src*s)
    body=''
    if flood: body+=f'q {flood} k 0 0 {PW} {PH} re f Q\n'
    if parts:
        body+=f'q 0 0 0 1 k {s:.6f} 0 0 {-s:.6f} {e:.4f} {f:.4f} cm\n'+'\n'.join(pdops(P[k]) for k in parts)+'\nf* Q\n'
    pdf=pikepdf.new()
    pg=pikepdf.Dictionary(Type=pikepdf.Name.Page,MediaBox=[0,0,PW,PH],TrimBox=[BL,BL,PW-BL,PH-BL],BleedBox=[0,0,PW,PH],Resources=pikepdf.Dictionary(),Contents=pdf.make_stream(body.encode()))
    pdf.pages.append(pikepdf.Page(pg)); pdf.docinfo['/Title']=name
    pdf.save(f'{D}/{name}.pdf'); return name
# front: lockup centre y = (33+915)/2 = 474 src
F=dict(s=SF,cy_src=474.0); Bk=dict(s=SB,cy_src=375.0)
plate('PP-2026-0504_FRONT_1-K_v02',['black_logo_spread','theta_word'],**F)
plate('PP-2026-0504_FRONT_2-FOIL-GOLD_v02',['gold_logo','underline'],**F)
plate('PP-2026-0504_FRONT_3-SPOT-UV_v02',['uv_front'],**F)
plate('PP-2026-0504_BACK_1-CMYK_v02',[],**Bk,flood='0.6 0.4 0.4 1')
plate('PP-2026-0504_BACK_2-FOIL-GOLD_v02',['gold_logo'],**Bk)
plate('PP-2026-0504_BACK_3-SPOT-UV_v02',['uv_back'],**Bk)
# master SVGs (layered, for the review desk)
def master(side,layers,s,cy_src,bg):
    e=81-AX*s; f=135.0-cy_src*s
    g=''.join(f'<g id="{lid}" fill="{col}" fill-rule="evenodd" opacity="{op}" transform="matrix({s:.6f} 0 0 {s:.6f} {e:.4f} {f:.4f})"><path d="{P[k]}"/></g>' for lid,k,col,op in layers)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW}pt" height="{PH}pt"><title>PP-2026-0504 {side} master v02 (2 x 3.5 in portrait + 1/8 in bleed)</title><rect id="PAPER" width="{PW}" height="{PH}" fill="{bg}"/>{g}</svg>'
    open(f'{D}/PP-2026-0504_{side}_master_v02.svg','w').write(svg)
master('FRONT',[('INK_K','black_logo','#1a1a1a',1),('INK_K_WORD','theta_word','#1a1a1a',1),('SPOT_UV','uv_front','#3a3a40',0.35),('FOIL_GOLD','gold_logo','#c9a35a',1),('FOIL_GOLD_RULE','underline','#c9a35a',1)],SF,474.0,'#ffffff')
master('BACK',[('SPOT_UV','uv_back','#34343a',1),('FOIL_GOLD','gold_logo','#c9a35a',1)],SB,375.0,'#141414')
# stats
px_mm=lambda s: 25.4/72*s/UP
print('uvF px',uvF.sum(),'uvB px',uvB.sum(),'glass px',glass.sum())
# thinnest glass line (distance transform)
dt=cv2.distanceTransform(glass.astype(np.uint8),cv2.DIST_L2,5); sk=dt[(dt>0)]
print('glass line width est (mm, back scale):', 2*np.percentile(dt[dt>0.5*dt.max()*0+1],50)*px_mm(SB))
