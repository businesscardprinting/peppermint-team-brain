# H2 Sculpted AI leaf (hybrid): N5's crease knockouts + the same AI leaf skin engraved as relief into the foil die (one strike).
import sys; sys.path.insert(0,'/home/claude/cc/gen'); sys.path.insert(0,'/home/claude/cc')
import N5
from relief import *
from relief import _noise
M=load_mask()
k,T=N5.gen_leaf(M, lo=0.46, hi=0.66)
foil,rep=enforce(k,M); print(rep)
R=block(M)
H=N5.norm(T,1,99,R)
lo=cv2.GaussianBlur(H,(0,0),mm(2.0)); H=0.75*H+0.25*lo   # keep the bronze/bright patches as low/high zones
p='/home/claude/cc/out/H2b_sculpted-ai-leaf-lite'
f=render_relief(foil,M,H,depth=4.0,stops=ANTIQUE_DEEP)
Image.fromarray(f).save(p+'_foil.png'); Image.fromarray(loupe(f,M)).save(p+'_loupe.png')
Image.fromarray(render_flat(foil,M)).save(p+'_2d.png'); Image.fromarray(plate(foil,M)).save(p+'_plate.png')
Image.fromarray((np.clip(H,0,1)*255).astype(np.uint8)).save(p+'_height.png')
np.save(p+'_foil.npy',np.packbits(foil)); np.save(p+'_height.npy',H.astype(np.float16))
rep['name']='Sculpted leaf, light cut'; rep['build']='N5 knockouts + sculpted texture die, same strike'
json.dump(rep,open(p+'_rep.json','w'),indent=1)
