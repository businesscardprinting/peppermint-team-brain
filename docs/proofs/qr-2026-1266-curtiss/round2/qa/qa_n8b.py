import sys; sys.path.insert(0,'/home/claude/cc/qa')
from qa_check import *
from PIL import Image
F1=load('/home/claude/cc/out/N8_two-gold-leaf_foil.npy'); F2=load('/home/claude/cc/out/N8_two-gold-leaf_foil2.npy'); U=F1|F2
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))
F1c=cv2.morphologyEx(F1.astype(np.uint8),cv2.MORPH_CLOSE,k)>0   # creases (<=0.3mm) filled -> the F1 "underlay" outline
b2=F2 & ~(cv2.erode(F2.astype(np.uint8),np.ones((3,3),np.uint8))>0)
outside_gold=(cv2.dilate((F1&~F2).astype(np.uint8),np.ones((3,3),np.uint8))>0)
seam=b2&outside_gold&dil(M,0.25)
t=ndi.distance_transform_edt(F1c)[seam]/PX
print('trap vs F1 underlay (creases filled): p1/p5/p10/p50',np.round(np.percentile(t,[1,5,10,50]),3),'frac<0.25 %.1f%%  <0.29 %.1f%%'%(100*(t<0.25).mean(),100*(t<0.29).mean()))
# is there F1 underlay anywhere under F2 at all?  F2 area with no F1c under it
print('F2 area with F1 underlay %.1f%%'%(100*(F2&F1c).sum()/F2.sum()))
# butt joins: seam px where F1c absent 1px inside
print('seam px with zero overlap (butt join): %d of %d'%((t<0.03).sum(),t.size))
# worst drift visual
dx,dy=0,10
S=shift(F2,dy,dx); V=F1|S; nb=M&~V&U
img=np.zeros(M.shape+(3,),np.uint8); img[:]=30
img[F1&M]=(150,120,60); img[F2&M]=(230,200,110); img[nb]=(255,0,0); img[M&~U]=(0,0,0)
sp=np.load('/home/claude/cc/qa/n8_specks.npy'); img[dil(sp,0.1)&M&~(F1|F2)]=(0,255,255)
c=boundary(M); img[c]=(0,160,255)
Image.fromarray(img).save('/home/claude/cc/qa/N8_drift_down025_newblack.png')
lab,n=ndi.label(nb,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())[1:]
for i in np.argsort(-sz)[:5]:
    ys,xs=np.where(lab==i+1); print('bit %.3f mm2 at x=%.1f y=%.1f mm, bbox %.2fx%.2f mm, F2 underlay there? %s'%(sz[i]/1600,xs.mean()/40,ys.mean()/40,(np.ptp(xs)+1)/40,(np.ptp(ys)+1)/40, F1c[ys,xs].mean().round(2)))
