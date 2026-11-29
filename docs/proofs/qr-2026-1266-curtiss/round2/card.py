"""Full card front composite (exact art): pattern CC window + smooth debossed gold wordmark on black uncoated."""
import sys; sys.path.insert(0,'/home/claude/cc')
from cc_lib import *
from cc_lib import _paper, _noise, _inner_shadow, _ramp
CW,CH=88.9,50.8
def wordmark_mask():
    a=np.load('/home/claude/cc/full.npy')[3490:3800]
    ys,xs=np.where(a); a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]
    tw=int(mm(50)); th=int(round(a.shape[0]*tw/a.shape[1]))
    return cv2.resize(a.astype(np.uint8)*255,(tw,th),interpolation=cv2.INTER_AREA)>127
def card(cc_img, M, cc_top_mm=7.0, gap_mm=4.2):
    """cc_img: rendered CC canvas (from render_foil/render_ink/relief) same shape as M."""
    W,H=int(mm(CW)),int(mm(CH))
    img=_paper((H,W),3)
    ys,xs=np.where(M); y0,x0=ys.min(),xs.min(); hh,ww=ys.max()-y0+1, xs.max()-x0+1
    ox=W//2-ww//2-x0; oy=int(mm(cc_top_mm))-y0
    sub=cc_img.astype(np.float32); Mm=M
    # paste the window area (and its inner shadow) only
    yy0,xx0=max(0,oy),max(0,ox)
    ch,cw=M.shape
    reg=img[yy0:yy0+ch, xx0:xx0+cw]
    m=Mm[:reg.shape[0],:reg.shape[1]]
    reg[m]=sub[:reg.shape[0],:reg.shape[1]][m]
    wm=wordmark_mask(); wh,ww2=wm.shape
    wy=int(mm(cc_top_mm+26+gap_mm)); wx=W//2-ww2//2
    big=np.zeros((H,W),bool); big[wy:wy+wh, wx:wx+ww2]=wm
    yyy,xxx=np.mgrid[0:H,0:W].astype(np.float32)
    t=0.55+0.2*np.sin((xxx*0.6+yyy)/(W*0.9)*np.pi)+0.1*_noise((H,W),mm(4),9)
    g=_ramp(t,ANTIQUE)
    # deboss: shadow on the upper-left inner edge, light on lower-right
    sh=np.zeros_like(big); d=3; sh[d:,d:]=big[:-d,:-d]
    s=cv2.GaussianBlur((big&~sh).astype(np.float32),(0,0),1.5)
    img[big]=g[big]
    img*= (1-0.55*s*big)[...,None]
    return np.clip(img,0,255).astype(np.uint8)
