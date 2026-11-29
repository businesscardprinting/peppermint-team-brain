import sys; sys.path.insert(0,'/home/claude/cc/qa')
from qa_check import *
F1=load('/home/claude/cc/out/N8_two-gold-leaf_foil.npy'); F2=load('/home/claude/cc/out/N8_two-gold-leaf_foil2.npy')
U=F1|F2; Z=ZONE
print('F2 share of window gold %.1f'%(100*(F2&M).sum()/(U&M).sum()))
print('F2 outside F1-block coverage: F2&~F1 area mm2 %.2f, F1&F2 overlap mm2 %.2f'%((F2&~F1).sum()/1600,(F1&F2).sum()/1600))
# per plate rules
for nm,P in [('F1',F1),('F2',F2)]:
    n,ns,mn,lab,sz=comps(P,Z)
    print(nm,'components',n,'lt0.08',ns,'min mm2',mn,'foil thin<0.10 area mm2 %.3f'%((P&~opn(P,0.10)&~dil(opn(P,0.10),0.05)&Z).sum()/1600),
          '<0.15 %.3f'%((P&~opn(P,0.15)&~dil(opn(P,0.15),0.075)&Z).sum()/1600),'widths p1/p5/p50',widths(P,Z))
# trap: at F2 boundary pixels whose outside neighbour is F1 gold, F1 must extend under F2 by >=0.3mm
b2=F2&~ero(F2,0.0) if False else (F2 & ~(cv2.erode(F2.astype(np.uint8),np.ones((3,3),np.uint8))>0))
out_nb=(cv2.dilate((F1&~F2).astype(np.uint8),np.ones((3,3),np.uint8))>0)
seam=b2&out_nb&dil(M,0.5)
dtF1=ndi.distance_transform_edt(F1)/PX
t=dtF1[seam]
print('seam px',seam.sum(),'trap (F1 under F2) mm p1/p5/p10/p50:',np.round(np.percentile(t,[1,5,10,50]),3),'frac<0.25 %.1f%% frac<0.30 %.1f%%'%(100*(t<0.25).mean(),100*(t<0.3-0.013).mean()))
# also F2 edges that border black directly (F2-only next to knockout) -> drift exposes
bk=~U
nbk=(cv2.dilate(bk.astype(np.uint8),np.ones((3,3),np.uint8))>0)
e2=b2&nbk&M; print('F2 edge px bordering black (in window):',e2.sum(), ' of which F1 absent under it within 0.25mm:', (e2 & (dtF1<0.25)).sum())
# drift
base_black=M&~U; base_area=base_black.sum()/1600
lab_n8=[]
for (cx,cy) in DIRS:
    dx=int(round(cx*0.25*PX)); dy=int(round(cy*0.25*PX))
    S=shift(F2,dy,dx); V=F1|S
    nb=M&~V&U  # newly black
    closed=M&V&~U  # knockout filled
    lab,n=ndi.label(nb,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())[1:]
    # where: near F2 knockouts (inside F2core) vs on seams
    near_seam=(nb&dil(seam,0.3)).sum()
    knock_after=M&~V
    w=widths(knock_after,M)
    thin=(knock_after&~opn(knock_after,0.15)&~dil(opn(knock_after,0.15),0.075)&M).sum()/1600
    lab_n8.append((dx,dy))
    print(f'drift ({dx:+d},{dy:+d})px: new black {nb.sum()/1600:.3f} mm2 in {n} bits (largest {sz.max()/1600 if n else 0:.3f} mm2, bits>=0.02mm2: {(sz>=32).sum()}), on seams {near_seam/1600:.3f}; knockout filled {closed.sum()/1600:.3f} mm2; black {100*(M&~V).sum()/M.sum():.1f}%; knock <0.15 area {thin:.3f} mm2; knock w p5 {w[1]}')
# foil2 slivers: visible F2-only regions that are thin
vis2=F2&M
o=opn(vis2,0.15); sl=vis2&~o&~dil(o,0.075)
print('visible F2 thin(<0.15) mm2 %.3f'%(sl.sum()/1600))
# F2-only parts (not over F1) thin
f2only=F2&~F1
o=opn(f2only,0.10); print('F2-only area mm2 %.2f, thin<0.10 %.3f'%(f2only.sum()/1600,(f2only&~o&~dil(o,0.05)).sum()/1600))
# tiny black specks in union
lab,n=ndi.label(~U&dil(M,0.5),structure=np.ones((3,3))); sz=np.bincount(lab.ravel()); sz[0]=0
inz=np.unique(lab[M]); inz=inz[inz>0]; small=[i for i in inz if sz[i]<128]
pos=[ndi.center_of_mass(lab==i) for i in small[:40]]
spk=np.isin(lab,small)
print('black specks <0.08mm2 in window:',len(small),'sizes mm2',sorted([round(sz[i]/1600,4) for i in small])[:30])
print('specks touching F2 boundary:',sum(((lab==i)&dil(b2,0.05)).any() for i in small),'touching F1-only region boundary',sum(((lab==i)&dil(F1&~F2,0.05)).any() for i in small))
np.save('/home/claude/cc/qa/n8_specks.npy',spk)
