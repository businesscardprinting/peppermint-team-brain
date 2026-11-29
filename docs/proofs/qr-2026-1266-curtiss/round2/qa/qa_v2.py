import sys; sys.path.insert(0,'/home/claude/cc/qa')
from qa_check import *
import json
from skimage.morphology import skeletonize
def deep(a,dmm,zone):
    o=opn(a,dmm); far=a&~o&~dil(o,dmm/2)&zone
    return round(far.sum()/PX/PX,3)
def vanish(a,dmm,zone):
    lab,n=ndi.label(a&dil(zone,0.5),structure=np.ones((3,3))); o=opn(a,dmm)
    inz=set(np.unique(lab[zone]))-{0}; return len(inz-set(np.unique(lab[o])))
band=dil(M,0.5)&~ero(M,0.5)
def seglen(kn):
    lab,n=ndi.label(kn&dil(M,0.5),structure=np.ones((3,3)))
    sk=skeletonize(kn&dil(M,0.5)); L=np.bincount(lab[sk],minlength=n+1)[1:]/PX
    inz=np.unique(lab[M]); inz=inz[inz>0]; L=L[inz-1]
    return len(L), int((L<1.0).sum()), round(float(np.median(L)),2) if len(L) else 0
out={}
for k,files in {'H2':['H2_sculpted-ai-leaf_foil.npy'],'H2b':['H2b_sculpted-ai-leaf-lite_foil.npy'],'N8':['N8_two-gold-leaf_foil.npy','N8_two-gold-leaf_foil2.npy']}.items():
    f=np.zeros_like(M)
    for x in files: f|=load('/home/claude/cc/out/'+x)
    kn=~f; r={}
    r['black']=round(100*(M&kn).sum()/M.sum(),2)
    r['k<0.15 mm2']=deep(kn,0.15,M); r['k vanish .15']=vanish(kn,0.15,M)
    r['k<0.25 mm2']=deep(kn,0.25,M); r['k<0.25 share%']=round(100*deep(kn,0.25,M)/max(1e-9,(kn&M).sum()/1600),1); r['k vanish .25']=vanish(kn,0.25,M)
    r['f<0.10']=deep(f,0.10,M); r['f<0.15']=deep(f,0.15,M)
    n,ns,mn,_,_=comps(f,ZONE); r['foil comps']=n; r['islands<.08']=ns; r['min comp']=mn
    n2,ns2,mn2,_,_=comps(kn&ZONE,M); r['black specks<.08']=ns2
    r['black in ±0.5 band mm2']=round((kn&band).sum()/1600,3); r['black in ±0.6 band']=round((kn&dil(M,0.6)&~ero(M,0.6)).sum()/1600,3)
    r['segments n/<1mm/median mm']=seglen(kn)
    sil=silhouette(f); r['edge black% nom/max']=(sil[0]['edge_black_pct'],max(s['edge_black_pct'] for s in sil[1:]))
    r['notches nom/max']=(sil[0]['notches'],max(s['notches'] for s in sil[1:])); r['black% shifted min/max']=(min(s['black_pct'] for s in sil[1:]),max(s['black_pct'] for s in sil[1:]))
    mr=[]
    for (cx,cy) in [(0,0)]+DIRS:
        dx=int(round(cx*0.5*PX)); dy=int(round(cy*0.5*PX)); tot,blk,runs=contour_runs(shift(M,dy,dx),f); mr.append(runs.max()/PX if runs.size else 0)
    r['max edge run mm nom/max']=(round(mr[0],2),round(max(mr[1:]),2))
    out[k]=r; print(k,r); sys.stdout.flush()
json.dump(out,open('/home/claude/cc/qa/qa_v2_metrics.json','w'),indent=1,default=str)
