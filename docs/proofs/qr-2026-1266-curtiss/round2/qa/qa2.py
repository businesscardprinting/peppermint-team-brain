import sys; sys.path.insert(0,'/home/claude/cc/qa')
from qa_check import *
import json
C={'H2':'H2_sculpted-ai-leaf','H2b':'H2b_sculpted-ai-leaf-lite','N8':'N8_two-gold-leaf','N5':'N5_ai-leaf','N3':'N3_crinkled-leaf','N7':'N7_distressed-gilding','N4':'N4_strand-board'}
def deep(a,dmm,zone):
    o=opn(a,dmm); lost=a&~o; far=lost&~dil(o,dmm/2)
    lab,n=ndi.label(far&zone,structure=np.ones((3,3)))
    sz=np.bincount(lab.ravel())[1:]
    return round(100*far[zone].sum()/max(1,(a&zone).sum()),2), int((sz>=4).sum()), round(far[zone].sum()/PX/PX,3)
def gone_components(a,dmm,zone):
    lab,n=ndi.label(a&dil(zone,0.5),structure=np.ones((3,3))); o=opn(a,dmm)
    keep=np.unique(lab[o]); inz=np.unique(lab[zone]); inz=inz[inz>0]
    return int(len(set(inz)-set(keep)))
base_g=np.ones_like(M)
def sliv(f,W): g=f&W; return (g&~opn(g,0.15)&(W&~ero(W,0.25))).sum()/PX/PX
res={}
for k,v in C.items():
    f=load(f'/home/claude/cc/out/{v}_foil.npy')
    if k=='N8': f=f|load(f'/home/claude/cc/out/{v}_foil2.npy')
    kn=~f; r={}
    r['knock_thin_lt015']=deep(kn,0.15,M); r['knock_vanish_015']=gone_components(kn,0.15,M)
    r['knock_thin_lt025']=deep(kn,0.25,M); r['knock_vanish_025']=gone_components(kn,0.25,M)
    r['foil_thin_lt010']=deep(f,0.10,M); r['foil_thin_lt015']=deep(f,0.15,M)
    sl=[]
    for (cx,cy) in [(0,0)]+DIRS:
        dx=int(round(cx*0.5*PX)); dy=int(round(cy*0.5*PX)); W=shift(M,dy,dx)
        sl.append(round(sliv(f,W)-sliv(base_g,W),3))
    r['edge_gold_slivers_mm2_nom_max']=(sl[0],max(sl))
    res[k]=r; print(k,r)
json.dump(res,open('/home/claude/cc/qa/qa_metrics2.json','w'),indent=1)
