# H2/H2b v2 (QA fixes 17 Oct): connected crease segments that follow the die's own valleys (min length 1 mm),
# a 0.5 mm crease-free band each side of the CC cut line, warmer antique gold in the sim.
import sys; sys.path.insert(0,'/home/claude/cc/gen'); sys.path.insert(0,'/home/claude/cc')
import N5
from relief import *
M=load_mask(); R=block(M)
din=cv2.distanceTransform(M.astype(np.uint8),cv2.DIST_L2,5)/PX; dout=cv2.distanceTransform((~M).astype(np.uint8),cv2.DIST_L2,5)/PX
band=(M&(din<0.5))|(~M&(dout<0.5))
VARS={'H2b_sculpted-ai-leaf-lite':dict(lo=0.18,hi=0.44,min_len=1.2,tg=0.30,name='Sculpted leaf'),
      'H2_sculpted-ai-leaf':dict(lo=0.13,hi=0.38,min_len=1.0,tg=0.30,name='Sculpted leaf, more cut')}
for p,v in VARS.items():
    name=v.pop('name')
    k,T=N5.gen_leaf(M,**v); k&=~band
    foil,rep=enforce(k,M)
    H=N5.norm(T,1,99,R); H=0.75*H+0.25*cv2.GaussianBlur(H,(0,0),mm(2.0))
    q='/home/claude/cc/out/'+p
    f=render_relief(foil,M,H,depth=4.0,stops=ANTIQUE_WARM)
    Image.fromarray(f).save(q+'_foil.png'); Image.fromarray(loupe(f,M)).save(q+'_loupe.png')
    Image.fromarray(render_flat(foil,M,gold=np.array([150,104,52],np.float32))).save(q+'_2d.png'); Image.fromarray(plate(foil,M)).save(q+'_plate.png')
    Image.fromarray((np.clip(H,0,1)*255).astype(np.uint8)).save(q+'_height.png')
    np.save(q+'_foil.npy',np.packbits(foil)); np.save(q+'_height.npy',H.astype(np.float16))
    rep.update(name=name, build='N5 crease network (connected, >=1 mm) + sculpted texture die, one strike; 0.5 mm crease-free band at the cut', version='v2 17 Oct QA fixes')
    json.dump(rep,open(q+'_rep.json','w'),indent=1); print(p,rep['black_pct'],rep['knock_mm'],rep['foil_mm'])
