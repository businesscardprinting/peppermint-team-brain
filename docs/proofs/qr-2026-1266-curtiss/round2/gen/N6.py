# N6 Engraved leaf: banknote / old-Bible line engraving of a gold-leaf tone map. Lines = knockouts.
import sys; sys.path.insert(0,'/home/claude/cc/gen'); from tone import *
from tone import _noise
M=load_mask(); h,w=M.shape; rng=np.random.default_rng(606)
T=photo_tone(M.shape, seed=3)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)/PX  # mm
warp=0.7*_noise((h,w),mm(4.5),61)+0.08*_noise((h,w),mm(1.0),62)   # mm of line displacement: undulating like crinkled leaf
def lines(theta, pitch, wfun):
    ph=(xx*np.cos(theta)+yy*np.sin(theta)+warp)/pitch
    d=np.abs(ph-np.round(ph))*pitch      # mm from line centre
    return d < wfun/2
pitch=0.40
dark=1-T
brk=_noise((h,w),mm(0.5),63)
w1=np.where(dark+0.18*brk>0.52, 0.18+0.06*np.clip((dark-0.52)/0.48,0,1), 0.0)   # main hatch: absent in highlights
w2=np.where(dark>0.90, 0.18, 0.0)  # cross-hatch only in the deepest tones
k=lines(np.deg2rad(-28),pitch,w1) | lines(np.deg2rad(38),pitch*1.15,w2)
foil,rep=enforce(k,M); print(rep)
save_all('/home/claude/cc/out/N6_engraved-leaf',foil,M,rep,'Engraved leaf')
