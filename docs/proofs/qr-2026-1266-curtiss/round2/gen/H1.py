# H1 Sculpted leaf (hybrid): crinkled-leaf relief engraved into the foil die + only the deepest creases knocked out.
import sys; sys.path.insert(0,'/home/claude/cc'); from relief import *
from relief import _noise
M=load_mask(); h,w=M.shape
def ridged(sig,seed,warp=0.0):
    n=_noise((h,w),mm(sig),seed)
    if warp:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        wx=(xx+mm(warp)*_noise((h,w),mm(sig*2.5),seed+1)).astype(np.float32); wy=(yy+mm(warp)*_noise((h,w),mm(sig*2.5),seed+2)).astype(np.float32)
        n=cv2.remap(n,wx,wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return 1-np.abs(n)/3
r1=ridged(0.55,11,0.5); r2=ridged(0.25,21,0.25); r3=ridged(1.6,31,1.0)
height=0.5*r1**3+0.25*r2**3+0.35*r3**2
height=(height-height.min())/(np.ptp(height))
patch=0.5+0.5*np.tanh(1.2*_noise((h,w),mm(3),41))     # tone patches: some areas more crumpled
height=height*(0.45+0.55*patch)
# knock out the deepest valleys only (where leaf has split), more in crumpled patches
valley=cv2.GaussianBlur(height,(0,0),mm(0.08))
lap=cv2.Laplacian(cv2.GaussianBlur(height,(0,0),mm(0.06)),cv2.CV_32F)
crease=(lap>np.percentile(lap,96))&(valley<np.percentile(valley,45))
crease=cv2.morphologyEx(crease.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); crease=cv2.dilate(crease,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))>0
k=crease & (patch>0.40)
foil,rep=enforce(k,M); print(rep)
import os; os.makedirs('out',exist_ok=True)
Image.fromarray(render_relief(foil,M,height,depth=5.0)).save('out/H1_sculpted-leaf_foil.png')
Image.fromarray(render_flat(foil,M)).save('out/H1_sculpted-leaf_2d.png')
Image.fromarray(plate(foil,M)).save('out/H1_sculpted-leaf_plate.png')
Image.fromarray((height*255).astype(np.uint8)).save('out/H1_sculpted-leaf_height.png')
f=render_relief(foil,M,height,depth=5.0); Image.fromarray(loupe(f,M)).save('out/H1_sculpted-leaf_loupe.png')
rep['name']='Sculpted leaf'; rep['build']='foil + sculpted texture die (one strike) + knockout of deepest creases'
json.dump(rep,open('out/H1_sculpted-leaf_rep.json','w'),indent=1); np.save('out/H1_sculpted-leaf_height.npy',height.astype(np.float16))
