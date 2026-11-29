# T4 (Austin 17 Oct): Recraft trace B of Andre's own mockup veins, used as-is and inverted (black lines = cut out of the foil),
# warped onto our CC; built at 100 px/mm so 0.07 mm lines are real. Variants: as traced (~0.07 mm), fattened to >=0.10, >=0.12.
import sys; sys.path.insert(0,'/home/claude/cc')
from relief import *
from relief import _noise, ANTIQUE_WARM
from skimage.morphology import skeletonize
T='/home/claude/cc/trace/'; OUT='/home/claude/cc/out/'
M40=load_mask(); H40,W40=M40.shape; F=2.5; P=40*F   # 100 px/mm
H,W=int(H40*F),int(W40*F)
M=cv2.resize(M40.astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST)>0
R=cv2.resize(block(M40).astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST)>0
warps=np.load(T+'warps.npy'); S=np.diag([1/F,1/F,1.0])
ys,xs=np.where(M); cx=(xs.min()+xs.max())/2
side=np.zeros((H,W),np.int8); side[:,int(cx):]=1
def to_ours(img,interp=cv2.INTER_LINEAR):
    out=np.zeros((H,W),np.float32)
    for i,Wp in enumerate(warps):
        A=(np.vstack([Wp,[0,0,1]])@S)[:2]        # our 100px/mm coords -> his px
        w=cv2.warpAffine(img.astype(np.float32),A,(W,H),flags=cv2.WARP_INVERSE_MAP|interp,borderValue=0)
        out[side==i]=w[side==i]
    return out
src=sys.argv[1] if len(sys.argv)>1 else 'B'
rc=np.load(T+f'rc_{src}.npy')
lines=(to_ours(rc)>0.5)&R
def widths_mm(a):
    dt=cv2.distanceTransform(a.astype(np.uint8),cv2.DIST_L2,5); sk=skeletonize(a)
    k=np.ones((3,3),np.float32)
    for _ in range(int(P*0.08)):
        nb=cv2.filter2D(sk.astype(np.float32),-1,k)-sk; sk=sk&(nb>1)
    w=2*dt[sk]/P; return w
def fatten(a,min_mm):
    sk=skeletonize(a); d=int(round(min_mm*P)); d+=1-d%2
    return (a|cv2.dilate(sk.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d)))>0)&R
def drop_small(a,mm2):
    n,lab,st,_=cv2.connectedComponentsWithStats(a.astype(np.uint8),connectivity=8)
    keep=np.zeros(n,bool); keep[1:]=st[1:,4]>=mm2*P*P; return keep[lab]
Hh=np.load(OUT+'T_height.npy').astype(np.float32)
def printed40(foil40,spread_mm=0.03,seed=5):
    s=np.clip(0.5+0.5*_noise((H40,W40),mm(1.5),seed),0,1)*mm(spread_mm)
    kn=(block(M40)&~foil40).astype(np.uint8); dt=cv2.distanceTransform(kn,cv2.DIST_L2,3)
    return block(M40)&~(kn.astype(bool)&(dt>s))
for tag,mn in [('asis',None),('min010',0.10),('min012',0.12)]:
    k=lines if mn is None else fatten(lines,mn)
    foil=R&~k
    foil=drop_small(foil,0.01)|(~R)            # only remove gold flecks under 0.01 mm2; everything else may 'fail' on press
    foil&=R
    kn=R&~foil
    w=widths_mm(kn&M)
    rep=dict(name=f'T4_{src}_{tag}', black_pct=round(100*float(kn[M].mean()),1),
             line_mm=dict(p10=round(float(np.percentile(w,10)),3),median=round(float(np.median(w)),3),mean=round(float(w.mean()),3),p90=round(float(np.percentile(w,90)),3)),
             build='Recraft trace of his mockup veins, inverted: black lines cut out of 179M; no foil-neck cleanup (failing allowed)', px_per_mm=P)
    p=OUT+f'T4{src}_{tag}'
    pl=np.full((H,W),255,np.uint8); pl[foil]=0; Image.fromarray(pl).save(p+'_plate_100ppmm.png')
    np.save(p+'_foil100.npy',np.packbits(foil))
    f40=cv2.resize(foil.astype(np.float32),(W40,H40),interpolation=cv2.INTER_AREA)>0.5
    Image.fromarray(render_flat(f40,M40,gold=np.array([150,104,52],np.float32))).save(p+'_2d.png')
    fl=render_relief(f40,M40,np.zeros_like(Hh),depth=0.0,stops=ANTIQUE_WARM); Image.fromarray(fl).save(p+'_foil.png')
    pr=printed40(f40); rep['printed_black_pct']=round(100*float((~pr)[M40].mean()),1)
    sc=render_relief(pr,M40,Hh,depth=3.5,stops=ANTIQUE_WARM); Image.fromarray(sc).save(p+'_sculpt.png'); Image.fromarray(loupe(sc,M40)).save(p+'_sculpt_loupe.png')
    # 100 px/mm loupe of the drawn plate (true line widths)
    y0,x0=int(H*0.28),int(W*0.27); Image.fromarray(pl[y0:y0+600,x0:x0+600]).save(p+'_plate_loupe6mm.png')
    json.dump(rep,open(p+'_rep.json','w'),indent=1); print(rep)
