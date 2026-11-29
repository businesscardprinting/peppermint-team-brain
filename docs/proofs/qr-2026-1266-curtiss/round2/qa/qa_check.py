import numpy as np, cv2, json, sys
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
PX=40
M=np.load('/home/claude/cc/ccmask.npy')
def load(f): return np.unpackbits(np.load(f))[:M.size].reshape(M.shape).astype(bool)
def disk_d(dmm):  # disk of diameter dmm
    d=int(round(dmm*PX))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d))
def opn(a,dmm): return cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,disk_d(dmm))>0
def dil(a,mmv):
    r=int(round(mmv*PX)); return cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def ero(a,mmv):
    r=int(round(mmv*PX)); return cv2.erode(a.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
Min=ero(M,0.0)
ZONE=dil(M,0.5)   # anything that could ever be seen through a shifted window
def widths(a,zone):
    dt=cv2.distanceTransform(np.pad(a,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]
    sk=skeletonize(a)&zone
    w=2*dt[sk]/PX
    if w.size==0: return (0,0,0)
    return tuple(np.round(np.percentile(w,[1,5,50]),3))
def loss(a,dmm,zone):
    A=(a&zone).sum(); return round(100*float((a&zone&~opn(a,dmm)).sum())/max(1,A),2)
def comps(a,zone,thr_mm2=0.08):
    lab,n=ndi.label(a,structure=np.ones((3,3)))
    sz=np.bincount(lab.ravel()); sz[0]=0
    inz=np.unique(lab[zone]); inz=inz[inz>0]
    small=[i for i in inz if sz[i]<thr_mm2*PX*PX]
    return n,len(small),(round(min(sz[inz])/PX/PX,4) if len(inz) else None), lab, sz
def shift(a,dy,dx):
    out=np.zeros_like(a); H,W=a.shape
    ys=slice(max(0,dy),H+min(0,dy)); yd=slice(max(0,-dy),H+min(0,-dy))
    xs=slice(max(0,dx),W+min(0,dx)); xd=slice(max(0,-dx),W+min(0,-dx))
    out[ys,xs]=a[yd,xd]; return out
DIRS=[(np.cos(t),np.sin(t)) for t in np.arange(8)*np.pi/4]
def boundary(m): return m & ~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
def contour_runs(m,foil):
    cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    tot=0;blk=0;runs=[]
    for c in cs:
        p=c[:,0,:]; v=~foil[p[:,1],p[:,0]]; tot+=len(v); blk+=v.sum()
        if v.all(): runs.append(len(v)); continue
        if not v.any(): continue
        k=np.argmin(v); v=np.roll(v,-k)  # start on gold
        d=np.diff(np.r_[0,v.astype(int),0]); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
        runs+=list(e-s)
    return tot,blk,np.array(runs)
def silhouette(foil):
    res=[]
    for (cx,cy) in [(0,0)]+DIRS:
        dx=int(round(cx*0.5*PX)); dy=int(round(cy*0.5*PX))
        W=shift(M,dy,dx)
        tot,blk,runs=contour_runs(W,foil)
        # notch = black run on the edge whose run-length < 0.5 mm (step ~ 1px ~ 0.025mm)
        notch=int(((runs>=2)&(runs<0.5*PX)).sum()) if runs.size else 0
        # black area hugging the edge: black inside window within 0.15 mm of cut
        rim=W & ~ero(W,0.15); rimblk=100*float((rim&~foil).sum())/rim.sum()
        blkshare=100*float((W&~foil).sum())/W.sum()
        res.append(dict(d=(dx,dy),edge_black_pct=round(100*blk/tot,2),notches=notch,runs=int(runs.size),rim015_black_pct=round(rimblk,2),black_pct=round(blkshare,2)))
    return res
def analyse(name,foil,extra=None):
    knock=~foil
    r=dict(name=name)
    r['black_in_window_pct']=round(100*float((M&knock).sum())/M.sum(),2)
    r['knock_w_p1_p5_p50']=widths(knock&ZONE,M)
    r['foil_w_p1_p5_p50']=widths(foil,M)
    r['knock_loss_open015_pct']=loss(knock,0.15,M); r['knock_loss_open020_pct']=loss(knock,0.20,M)
    r['knock_loss_open025_pct']=loss(knock,0.25,M)
    r['foil_loss_open010_pct']=loss(foil,0.10,M)
    r['foil_loss_open015_pct']=loss(foil,0.15,M)
    n,ns,mn,lab,sz=comps(foil,ZONE); r['foil_islands_total']=n; r['foil_islands_lt008']=ns; r['foil_min_comp_mm2']=mn
    # islands that are free-floating inside the window region (not tied to the outer block)
    n2,ns2,mn2,_,_=comps(knock&ZONE,M); r['knock_specks_lt008']=ns2; r['knock_min_comp_mm2']=mn2
    # area of foil necks that vanish at 0.10 opening AND split components -> count components after opening
    r['silhouette']=silhouette(foil)
    return r
if __name__=='__main__':
    C={'H2':'H2_sculpted-ai-leaf','H2b':'H2b_sculpted-ai-leaf-lite','N8':'N8_two-gold-leaf','N5':'N5_ai-leaf','N3':'N3_crinkled-leaf','N7':'N7_distressed-gilding','N4':'N4_strand-board'}
    out={}
    for k,v in C.items():
        f=load(f'/home/claude/cc/out/{v}_foil.npy')
        if k=='N8': f=f|load(f'/home/claude/cc/out/{v}_foil2.npy')
        out[k]=analyse(k,f); print(json.dumps(out[k],default=str)); sys.stdout.flush()
    json.dump(out,open('/home/claude/cc/qa/qa_metrics.json','w'),indent=1,default=str)
