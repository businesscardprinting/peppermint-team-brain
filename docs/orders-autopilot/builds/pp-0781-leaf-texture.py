# PP-2026-0781 Andre @ Curtiss: leaf texture v08 + front render for proof v7 (Orders Autopilot run 245, 14 Oct 2026).
# Inputs: proofs/<order>/proof_v6_master.svg (sign with files.sign) -> masks.py rasterises reveal/word/window at 10 px/pt.
# Run order: masks.py -> leaf.py (die texture PNG + height map) -> render.py (front_v7.png) -> sheet7.py (page 1 = v6 sheet with new cards/rows) -> page2.py.
# Tuning that passed Pressman: relief-only broken veins (seam gate), patch tilt 0.22, colour darkening 0.12, palette v7 ((74,53,26),(152,118,64),(234,196,124)).

######## masks.py
import re, io, cairosvg, numpy as np
from PIL import Image
S=10  # px per pt
SRC='../in/v6master.svg'
s=open(SRC).read()
paths=re.findall(r'<path d="([^"]*)"([^>]*)>',s)
W,H=int(261*S),int(153*S)
def rast(d,fill_rule='nonzero'):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 261 153"><rect width="261" height="153" fill="black"/><path d="{d}" fill="white" fill-rule="{fill_rule}"/></svg>'
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('L'))
if __name__=='__main__':
    reveal=rast(paths[0][0]); word=rast(paths[1][0],'evenodd'); window=rast(paths[2][0],'evenodd')
    for n,a in [('reveal',reveal),('word',word),('window',window)]:
        Image.fromarray(a).save(f'm_{n}.png'); ys,xs=np.where(a>127); print(n, a.mean(), xs.min()/S, ys.min()/S, xs.max()/S, ys.max()/S)

######## leaf.py
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
rng=np.random.default_rng(781)
S=10
win=(np.array(Image.open('m_window.png'))>127)&(np.array(Image.open('m_reveal.png'))>127)
H,W=win.shape
def noise(h,w,scale,seed):
    r=np.random.default_rng(seed); small=r.standard_normal((h//scale+3,w//scale+3)).astype(np.float32)
    return cv2.resize(cv2.GaussianBlur(small,(0,0),1),(w,h),interpolation=cv2.INTER_CUBIC)
# --- seeds: poisson-ish via jittered grid
sp=62  # px ≈ 6.2 pt ≈ 2.2 mm patch spacing (CC height ~88 pt → ~7%)
ys=np.arange(0,H+sp,sp); xs=np.arange(0,W+sp,sp)
pts=[(x+rng.uniform(-0.45,0.45)*sp+ (sp/2 if (i%2) else 0), y+rng.uniform(-0.45,0.45)*sp) for i,y in enumerate(ys) for x in xs]
pts=np.array(pts,np.float32)
# --- domain warp for irregular edges
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
wx=xx+18*noise(H,W,110,1)+6*noise(H,W,26,2)+2.0*noise(H,W,6,11); wy=yy+18*noise(H,W,110,3)+6*noise(H,W,26,4)+2.0*noise(H,W,6,12)
# nearest seed labels (chunked)
from scipy.spatial import cKDTree
tree=cKDTree(pts)
_,lab=tree.query(np.stack([wx.ravel(),wy.ravel()],1),k=1,workers=-1)
lab=lab.reshape(H,W).astype(np.int32)
# merge ~30% of cells into a neighbour → larger irregular patches
n=len(pts); parent=np.arange(n)
_,nn=tree.query(pts,k=4)
for i in range(n):
    if rng.random()<0.42:
        j=nn[i,rng.integers(1,4)]; parent[i]=parent[j] if parent[j]!=i else parent[i]
for _ in range(5): parent=parent[parent]
lab=parent[lab]
# seams
edge=(np.roll(lab,1,0)!=lab)|(np.roll(lab,1,1)!=lab)
dist=ndi.distance_transform_edt(~edge).astype(np.float32)   # px to nearest seam
gate=np.clip((noise(H,W,30,21)+0.35)*2.2,0,1)   # ~35-40% of each seam missing → broken veins
seam=np.exp(-(dist/0.9)**2)*gate        # crack ~3 px wide (0.3 pt ≈ 0.1 mm)
# per-patch tilt + gentle dome (leaf laid down, smooth interior)
u=np.unique(lab); tx=dict(zip(u,rng.normal(0,0.9,len(u)))); ty=dict(zip(u,rng.normal(0,0.9,len(u)))); tb=dict(zip(u,rng.normal(0,0.06,len(u))))
TX=np.vectorize(tx.get)(lab).astype(np.float32); TY=np.vectorize(ty.get)(lab).astype(np.float32); TB=np.vectorize(tb.get)(lab).astype(np.float32)
cx=ndi.mean(xx,lab,u); cy=ndi.mean(yy,lab,u); CX=dict(zip(u,cx)); CY=dict(zip(u,cy))
dX=(xx-np.vectorize(CX.get)(lab))/sp; dY=(yy-np.vectorize(CY.get)(lab))/sp
dome=np.minimum(dist/14.0,1.0)
lip=np.exp(-((dist-2.0)/1.2)**2)*0.08
# short crinkle creases near seams
cr=np.zeros((H,W),np.float32)
for k in range(900):
    x=rng.uniform(0,W); y=rng.uniform(0,H); a=rng.uniform(0,np.pi); L=rng.uniform(8,22)
    cv2.line(cr,(int(x),int(y)),(int(x+L*np.cos(a)),int(y+L*np.sin(a))),1.0,1,cv2.LINE_AA)
cr=cr*np.exp(-dist/10)
h=0.06*dome + 0.22*(TX*dX+TY*dY) - 0.7*seam + lip - 0.45*cr*gate + 0.04*noise(H,W,60,7) + 0.09*noise(H,W,10,8) + 0.07*noise(H,W,3,9)
h=cv2.GaussianBlur(h,(0,0),0.8)
np.save('leaf_h.npy',h.astype(np.float32)); np.save('leaf_seam.npy',seam.astype(np.float32)); np.save('leaf_tb.npy',TB)
# die texture reference (600 dpi = 600/72 px per pt = 8.333): resample from S=10
hn=(h-h[win].min())/(h[win].max()-h[win].min()); hn=np.clip(hn,0,1)
die=np.where(win,(hn*255),255).astype(np.uint8)
die600=cv2.resize(die,(int(W*600/72/S),int(H*600/72/S)),interpolation=cv2.INTER_AREA)
Image.fromarray(die600).save('PP-2026-0781_PATINA-REF_LEAF_600dpi_v08.png',dpi=(600,600))
print('patches in window',len(np.unique(lab[win])), 'die px',die600.shape)

######## render.py
import numpy as np, cv2, sys
from PIL import Image
from scipy import ndimage as ndi
S=10
win=(np.array(Image.open('m_window.png'))>127)&(np.array(Image.open('m_reveal.png'))>127)
word=np.array(Image.open('m_word.png')).astype(np.float32)/255
H,W=win.shape
h=np.load('leaf_h.npy'); seam=np.load('leaf_seam.npy'); TB=np.load('leaf_tb.npy')
def gold_palette(name):
    return {'v7':((74,53,26),(152,118,64),(234,196,124)),   # muted antique
            'v6':((96,66,28),(160,112,52),(214,166,92))}[name]
def shade_gold(hmap,pal,amp=2.1):
    gy,gx=np.gradient(hmap*amp)
    nz=np.ones_like(hmap); nx,ny=-gx,-gy; n=np.sqrt(nx**2+ny**2+nz**2); nx/=n;ny/=n;nz/=n
    L=np.array([-0.55,-0.6,0.58]); L/=np.linalg.norm(L)
    d=nx*L[0]+ny*L[1]+nz*L[2]
    t=np.clip(0.6+(d-0.58)*2.4,0,1)   # flat = mid
    sh,mid,hi=[np.array(c,np.float32) for c in pal]
    col=np.where(t[...,None]<0.6, sh+(mid-sh)*(t[...,None]/0.6), mid+(hi-mid)*((t[...,None]-0.6)/0.4))
    return col
def render(pal_name='v7', texture=True, out='front_v7.png'):
    pal=gold_palette(pal_name)
    rng=np.random.default_rng(3)
    paper=np.full((H,W,3),22,np.float32)
    fib=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),1.3)*5+cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),6)*3
    paper+=fib[...,None]
    img=paper.copy()
    # ---- CC: recessed gold middle layer seen through the window
    hh=h+0.0 if texture else np.zeros_like(h)
    g=shade_gold(hh,pal)
    g*= (1-0.12*seam)[...,None]
    mott=cv2.GaussianBlur(np.random.default_rng(9).standard_normal((H,W)).astype(np.float32),(0,0),45); mott=mott/ (mott.std()+1e-6)
    g*= (1+0.06*mott)[...,None]
    grain=cv2.GaussianBlur(np.random.default_rng(10).standard_normal((H,W)).astype(np.float32),(0,0),0.9); g*= (1+0.04*grain/grain.std())[...,None]           # cracks read darker
    g*= (1+TB)[...,None]                  # slight tone per leaf
    # top-sheet wall shadow: light from upper-left → shadow along upper/left inner edges
    wf=win.astype(np.float32)
    sh=cv2.GaussianBlur(np.roll(np.roll(wf,9,0),9,1),(0,0),4)
    shadow=np.clip(1-(wf-sh*wf),0,1)  # ~1 inside except near upper-left edges
    occl=np.clip(wf - cv2.GaussianBlur(np.roll(np.roll(1-wf,-0,0),0,1),(0,0),5)*0,0,1)
    edge_dark=np.clip((wf-np.minimum(wf,cv2.GaussianBlur(np.roll(np.roll(wf,10,0),10,1),(0,0),3))),0,1)
    g*= (1-0.75*edge_dark)[...,None]
    inner=ndi.distance_transform_edt(win)
    g*= (0.82+0.18*np.clip(inner/12,0,1))[...,None]
    img=np.where(win[...,None],g,img)
    # cut wall highlight on lower-right edges of the hole (top sheet edge catching light)
    ring=(cv2.dilate(win.astype(np.uint8),np.ones((5,5),np.uint8))>0)&~win
    lit=np.clip(cv2.GaussianBlur(np.roll(np.roll(wf,-5,0),-5,1),(0,0),1.5)-wf,0,1)
    img+= (ring*lit*28)[...,None]
    # ---- wordmark: smooth gold foil, debossed
    wm=word
    wg=np.zeros((H,W,3),np.float32)
    sh,mid,hi=[np.array(c,np.float32) for c in pal]
    ramp=np.linspace(0,1,H)[:,None]
    base=mid+(hi-mid)*0.35 - (mid-sh)*0.25*ramp[...,None]
    wg[:]=base
    dark=np.clip(wm-cv2.GaussianBlur(np.roll(np.roll(wm,5,0),5,1),(0,0),2),0,1)
    light=np.clip(wm-cv2.GaussianBlur(np.roll(np.roll(wm,-4,0),-4,1),(0,0),2),0,1)
    wg=wg*(1-0.5*dark)[...,None]+ (light*40)[...,None]
    img=img*(1-wm[...,None])+wg*wm[...,None]
    img=np.clip(img,0,255).astype(np.uint8)
    trim=img[45:45+1440,45:45+2520]
    Image.fromarray(trim).save(out)
    return trim
if __name__=='__main__':
    render('v7',True,'front_v7.png'); render('v6',True,'front_v7tex_v6gold.png')
