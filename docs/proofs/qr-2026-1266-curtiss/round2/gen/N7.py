# N7 Gilt grain: stochastic grain (mezzotint-like) whose density follows a gold-leaf tone map; leaf seams kept as torn lines.
import sys; sys.path.insert(0,'/home/claude/cc/gen'); from tone import *
from tone import _noise
M=load_mask(); h,w=M.shape
src=sys.argv[1] if len(sys.argv)>1 else '/home/claude/cc/ref/e5157ec4-image.png'
T=photo_tone(M.shape, path=src, seed=5, blur_mm=0.35)
lowf=cv2.GaussianBlur(T,(0,0),mm(0.9)); lowf=0.6*lowf+0.4*(0.5+0.5*np.tanh(1.3*_noise((h,w),mm(2.5),73)))
g=_noise((h,w),mm(0.2),71)+0.25*_noise((h,w),mm(0.5),72)          # grain field, clumps ~0.25-0.5 mm
g=(g-g.mean())/g.std()
dark=1-lowf
target=np.clip(0.07+0.36*np.clip((dark-0.25)/0.75,0,1)**1.2,0,0.5)   # local black share by tone
from scipy.stats import norm
thr=norm.ppf(1-np.clip(target,1e-4,0.999))
k=g>thr
# torn seams: strongest dark ridges in the photo tone at leaf scale
ridge=cv2.GaussianBlur(T,(0,0),mm(0.15))-cv2.GaussianBlur(T,(0,0),mm(0.9))
seam=cv2.dilate((ridge< np.percentile(ridge,2.5)).astype(np.uint8),np.ones((5,5),np.uint8))>0
seam=cv2.morphologyEx(seam.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
k|=seam
foil,rep=enforce(k,M); print(rep)
tag=sys.argv[2] if len(sys.argv)>2 else 'N7_distressed-gilding'
save_all('/home/claude/cc/out/'+tag,foil,M,rep,'Distressed gilding')
