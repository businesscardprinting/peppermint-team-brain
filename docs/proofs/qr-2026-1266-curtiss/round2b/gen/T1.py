# T-series (17 Oct, Austin): Andre's own mockup veins, upscaled (Recraft crisp x2 x2 -> 4096), extracted (blackhat+Sato),
# traced by Recraft vectorize, warped per letter (bbox + ECC affine) onto our CC window, re-stroked at chosen widths.
import sys; sys.path.insert(0,'/home/claude/cc')
from relief import *
from relief import _noise, ANTIQUE_WARM
from skimage.morphology import skeletonize
T='/home/claude/cc/trace/'
M=load_mask(); H,W=M.shape; R=block(M)
warps=np.load(T+'warps.npy')
ys,xs=np.where(M); cx=(xs.min()+xs.max())/2
side=np.zeros((H,W),np.int8); side[:, int(cx):]=1
def to_ours(img, interp=cv2.INTER_LINEAR):
    out=np.zeros((H,W),np.float32)
    for i,Wp in enumerate(warps):
        w=cv2.warpAffine(img.astype(np.float32),Wp,(W,H),flags=cv2.WARP_INVERSE_MAP|interp,borderValue=0)
        out[side==i]=w[side==i]
    return out
G=np.load(T+'his_gold.npy'); cov=to_ours(G.astype(np.float32))>0.5
im=np.array(Image.open(T+'crisp4x_rgb.png')); Lh=cv2.cvtColor(im,cv2.COLOR_RGB2LAB)[...,0].astype(np.float32)/255
Lo=to_ours(Lh)   # his leaf luminance in our frame (for the sculpted variant)
print('our window covered by his gold: %.1f%%'%(100*(cov&M).sum()/M.sum()))
def lines(name, w_mm):
    rc=np.load(T+(f'sk_{name}.npy' if SRC=='skel' else f'rc_{name}.npy'))
    a=to_ours(rc.astype(np.float32))>0.35
    sk=skeletonize(a&R)
    # keep his lines but never let two run closer than gap_mm: accept longest lines first, trim the rest where crowded
    gap=mm(max(0.26, w_mm+0.16))
    n,lab,st,_=cv2.connectedComponentsWithStats(sk.astype(np.uint8),connectivity=8)
    order=np.argsort(-st[1:,4])+1
    acc=np.zeros((H,W),np.uint8)
    for i in order:
        if st[i,4]<mm(0.25): break
        y0,x0,hh,ww=st[i,1],st[i,0],st[i,3],st[i,2]
        pad=int(gap)+2; ya,yb=max(0,y0-pad),min(H,y0+hh+pad); xa,xb=max(0,x0-pad),min(W,x0+ww+pad)
        comp=(lab[ya:yb,xa:xb]==i)
        dist=cv2.distanceTransform((1-acc[ya:yb,xa:xb]).astype(np.uint8),cv2.DIST_L2,3)
        keep=comp&(dist>gap)
        # drop leftovers shorter than 0.25 mm
        n2,l2,s2,_=cv2.connectedComponentsWithStats(keep.astype(np.uint8),connectivity=8)
        ok=np.zeros(n2,bool); ok[1:]=s2[1:,4]>=mm(0.25); keep=ok[l2]
        acc[ya:yb,xa:xb]|=keep.astype(np.uint8)
    d=int(round(mm(w_mm))); d=d+1-d%2
    k=cv2.dilate(acc,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d)))>0
    k&=R
    E=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    for _ in range(6):   # foil necks under 0.15 mm inside a branchy crack: give the gold back, shorten the crack
        f=R&~k
        o=cv2.morphologyEx(f.astype(np.uint8),cv2.MORPH_OPEN,E(7))>0
        thin=f&~o&~(cv2.dilate(o.astype(np.uint8),E(3))>0)
        if thin.sum()<5: break
        k&=~(cv2.dilate(thin.astype(np.uint8),E(5))>0)
    return k
def printed(foil_mask, spread_max_mm=0.05, seed=5):
    """How hairlines may print: foil spreads 0..spread_max per side, varying across the card -> some lines close."""
    s=np.clip(0.5+0.5*_noise((H,W),mm(1.5),seed),0,1)*mm(spread_max_mm)
    kn=(R&~foil_mask).astype(np.uint8)
    dt=cv2.distanceTransform(kn,cv2.DIST_L2,3)
    return R & ~(kn.astype(bool) & (dt>s))   # foil creeps in by s from each side; lines narrower than 2s close
SRC=sys.argv[1] if len(sys.argv)>1 else 'recraft'
OUT='/home/claude/cc/out/'+('skel_' if SRC=='skel' else '')
VAR={'T1_his-veins-hairline':('A',0.11,True),'T2_his-veins-and-skin-hairline':('B',0.10,True),'T3_his-veins-safe':('A',0.17,False)}
for p,(src,w,hair) in VAR.items():
    k=lines(src,w)
    foil,rep=enforce(k,M,min_knock_mm=(0.08 if hair else 0.16),island_mm2=0.03)
    rep.update(name=p, source=f'recraft_{src}.svg', line_mm=w, hairline=hair)
    save_all(OUT+p,foil,M,rep,name=p,ink_ok=False)
    if hair:
        pf=printed(foil); Image.fromarray(render_foil(pf,M)).save(OUT+p+'_printed.png')
        rep['printed_black_pct']=round(100*float((~pf)[M].mean()),1)
    # sculpted variant: his own leaf skin as the die height map
    Hh=np.where(cov,Lo,np.median(Lo[cov])); Hh=cv2.GaussianBlur(Hh,(0,0),1.0)
    lo_,hi_=np.percentile(Hh[M],[2,98]); Hh=np.clip((Hh-lo_)/(hi_-lo_),0,1)
    f=render_relief(foil if not hair else printed(foil),M,Hh,depth=3.5,stops=ANTIQUE_WARM)
    Image.fromarray(f).save(OUT+p+'_sculpt.png'); Image.fromarray(loupe(f,M)).save(OUT+p+'_sculpt_loupe.png')
    json.dump(rep,open(OUT+p+'_rep.json','w'),indent=1)
    print(p, rep['black_pct'], rep.get('printed_black_pct'), rep['knock_mm'])
np.save(OUT+'T_height.npy',Hh.astype(np.float16)); Image.fromarray((Hh*255).astype(np.uint8)).save(OUT+'T_height.png')
