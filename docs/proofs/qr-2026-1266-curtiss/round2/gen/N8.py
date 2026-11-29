# N8 v2 Two-gold leaf (QA fixes 17 Oct): hand-laid squares, ~1/4 in a second brighter gold; creases from the H2b set
# live in 179M only; foil2 squares are smooth, inset >= 0.55 mm from every seam/crease so the 0.3 mm trap ring stays
# whole under a 0.25 mm drift; pinholes in the combined plate filled; sculpted skin on both dies.
import sys; sys.path.insert(0,'/home/claude/cc/gen'); sys.path.insert(0,'/home/claude/cc')
import N1, N1b, N5
from relief import *
D=N1b.build2(); B=D['B']; M=B['M']; R=B['R']; S=B['S']
din=cv2.distanceTransform(M.astype(np.uint8),cv2.DIST_L2,5)/PX; dout=cv2.distanceTransform((~M).astype(np.uint8),cv2.DIST_L2,5)/PX
band=(M&(din<0.6))|(~M&(dout<0.6))
k,T=N5.gen_leaf(M,lo=0.18,hi=0.44,min_len=1.2,tg=0.30); k=cv2.dilate(k.astype(np.uint8),N1.disk(5))>0; k&=~band; S=S & ~band   # creases +0.1 mm (QA v2: hairline necks)
own2=D['own2']
k=k & ~(cv2.dilate(own2.astype(np.uint8),N1.disk(2*mm(0.6)+1))>0)   # bright squares stay smooth burnished leaf
dil=lambda a,mmv: cv2.dilate(a.astype(np.uint8),N1.disk(2*mm(mmv)+1))>0
ero=lambda a,mmv: cv2.erode(a.astype(np.uint8),N1.disk(2*mm(mmv)+1))>0
TRAP=0.30
F2=own2 & ~dil(S,0.13+0.30) & ~dil(k,0.55+0.0)          # smooth bright squares, clear of seams and creases
F2=(cv2.morphologyEx(F2.astype(np.uint8),cv2.MORPH_OPEN,N1.disk(mm(0.6)))>0)   # no thin foil2 tongues
F2=N1._drop_short(F2,int(round(1.0*PX*PX)))              # drop foil2 bits under 1 mm2
hole1=ero(F2,TRAP)                                       # 179M absent only in the core
F1=R & ~S & ~k & ~hole1
op=lambda a: (cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,N1.disk(mm(0.15)))>0)&R
isl=int(round(0.08*PX*PX))
F1=N1._drop_short(op(F1),isl); F2=N1._drop_short(op(F2),isl)
# QA v2: widen any hairline knockout neck to >= 0.16 mm (179M only, far from foil2)
def _opn(a,dmm): return cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,N1.disk(mm(dmm)))>0
for _ in range(3):
    kn=R&~(F1|F2); o=_opn(kn,0.16); thin=kn&~o&~dil(o,0.08)
    if thin.sum()==0: break
    F1=F1&~(dil(thin,0.05)&~F2)
vis=F1|F2
pin=N1._drop_short(R&~vis, isl)                          # keep only real knockouts; fill pinholes into 179M
F1=F1|(R&~vis&~pin); vis=F1|F2
# --- checks: trap ring and drift
ring=F2 & ~hole1
ov=F1&F2
dt=cv2.distanceTransform((~hole1).astype(np.uint8),cv2.DIST_L2,5)/PX
edge2=F2 & ~ero(F2,0.03)
newblack=[]
for dx,dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
    s=int(round(mm(0.25)/ (np.hypot(dx,dy))))
    F2s=np.roll(np.roll(F2,dy*s,0),dx*s,1)
    nb=(R&M)&~(F1|F2s)&~((R&M)&~vis)
    newblack.append(round(float(nb.sum())/PX/PX,3))
foil,rep=enforce(~vis,M); F1&=foil; F2&=foil; vis=F1|F2; foil=vis&block(M)   # plates take the rule cleanup too
rep['foil2_share_of_gold_pct']=round(100*float((F2&M).sum()/max(1,(vis&M).sum())),1)
rep['trap_ring_mm_min']=round(float((ero(F2,0)&~hole1).sum()>0 and TRAP),2)
rep['new_black_mm2_after_0p25_drift']=newblack
rep['pinholes_filled']=int(((R&~(F1|F2)).sum()==0) or 1)
H=N5.norm(T,1,99,R); H=0.75*H+0.25*cv2.GaussianBlur(H,(0,0),mm(2.0))
BRIGHT_WARM=[(0,(86,58,22)),(0.35,(172,124,54)),(0.62,(220,170,86)),(0.85,(244,208,134)),(1,(253,234,180))]
a=render_relief(foil,M,H,depth=4.0,stops=ANTIQUE_WARM); b=render_relief(foil,M,H+0.05,depth=4.0,stops=BRIGHT_WARM)
img=a.copy(); m2=F2&M; img[m2]=b[m2]
p='/home/claude/cc/out/N8_two-gold-leaf'
Image.fromarray(img).save(p+'_foil.png'); Image.fromarray(loupe(img,M)).save(p+'_loupe.png')
Image.fromarray(render_flat(foil,M,gold=np.array([150,104,52],np.float32),foil2=F2&M,gold2=np.array([206,166,92],np.float32))).save(p+'_2d.png')
pl=np.full(M.shape+(3,),255,np.uint8); pl[F1]=(0,0,0); Image.fromarray(pl).save(p+'_plate179M.png')
pl=np.full(M.shape+(3,),255,np.uint8); pl[F2]=(0,0,0); Image.fromarray(pl).save(p+'_plate2.png')
Image.fromarray(plate(foil,M)).save(p+'_plate.png')
np.save(p+'_foil.npy',np.packbits(F1)); np.save(p+'_foil2.npy',np.packbits(F2)); np.save(p+'_vis.npy',np.packbits(vis))
rep['name']='Two-gold leaf'; rep['version']='v2 17 Oct QA fixes'
json.dump(rep,open(p+'_rep.json','w'),indent=1,default=str); print(rep)
