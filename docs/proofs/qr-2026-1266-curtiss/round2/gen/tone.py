import sys; sys.path.insert(0,'/home/claude/cc'); from cc_lib import *
from cc_lib import _noise
def photo_tone(shape, path='/home/claude/cc/ref/e5157ec4-image.png', mm_wide=34.0, seed=0, blur_mm=0.25):
    """Gold-leaf photo luminance, mirrored to cover shape, scaled so the photo spans mm_wide mm. 0..1, equalised."""
    im=np.array(Image.open(path).convert('L')).astype(np.float32)
    s=mm(mm_wide)/im.shape[1]; im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    h,w=shape
    t=np.concatenate([im,im[:, ::-1]],1); t=np.concatenate([t,t[::-1]],0)
    while t.shape[0]<h or t.shape[1]<w: t=np.concatenate([t,t],0); t=np.concatenate([t,t],1)
    r=np.random.default_rng(seed); y0=r.integers(0,t.shape[0]-h+1); x0=r.integers(0,t.shape[1]-w+1)
    t=t[y0:y0+h,x0:x0+w]
    t=cv2.GaussianBlur(t,(0,0),mm(blur_mm))
    # flatten very-low-frequency lighting, keep leaf-scale tone
    lo=cv2.GaussianBlur(t,(0,0),mm(9)); t=t-lo+lo.mean()
    q=np.argsort(np.argsort(t.ravel())).reshape(t.shape)/t.size  # histogram equalise
    return q.astype(np.float32)
