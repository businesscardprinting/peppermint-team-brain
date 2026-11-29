# Local composite: customer flats -> material maps -> cards on an empty Higgsfield plinth plate (no customer data leaves us).
import cv2, numpy as np, sys
from PIL import Image
S=2400/1400.0
# slab top corners in preview px (1400 wide): TL, TR, BR, BL (BL extrapolated)
slab_px=np.float32([[175,190],[1325,345],[905,860],[-148,586]])*S
SW,SH=8.0,5.5
H=cv2.getPerspectiveTransform(np.float32([[0,0],[SW,0],[SW,SH],[0,SH]]),slab_px)
def to_img(pts):
    p=np.hstack([pts,np.ones((len(pts),1))]).astype(np.float64)@H.T.astype(np.float64)
    return (p[:,:2]/p[:,2:3]).astype(np.float32)
def card_quad(cx,cy,ang,w=3.5,h=2.0):
    a=np.deg2rad(ang); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    c=np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])@R.T+[cx,cy]
    return to_img(c)
def paper_tex(h,w,amp,seed,blur=1.2):
    r=np.random.default_rng(seed)
    n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),blur)
    n2=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),6)
    return 1+amp*(n*0.7+n2*0.6)
def relief(cov,depth,sigma=3.0):
    # +depth = raised, -depth = pressed in; light from upper left in art space
    bl=cv2.GaussianBlur(cov,(0,0),sigma); gy,gx=np.gradient(bl)
    return np.clip((gx+gy)*depth,-0.5,0.5)
def place(scene,rgb,shade,quad,edge_cols,thick=5,gloss=None):
    h,w=rgb.shape[:2]; src=np.float32([[0,0],[w,0],[w,h],[0,h]])
    M=cv2.getPerspectiveTransform(src,quad); sz=(scene.shape[1],scene.shape[0])
    # shadow
    m=np.zeros(scene.shape[:2],np.float32); cv2.fillConvexPoly(m,(quad+[22,18]).astype(np.int32),1.0)
    m=cv2.GaussianBlur(m,(0,0),22); scene=scene*(1-0.62*m[...,None])
    m2=np.zeros(scene.shape[:2],np.float32); cv2.fillConvexPoly(m2,(quad+[3,3]).astype(np.int32),1.0)
    m2=cv2.GaussianBlur(m2,(0,0),3); scene=scene*(1-0.5*m2[...,None])
    # edge plies (bottom first)
    n=len(edge_cols)
    for i,col in enumerate(reversed(edge_cols)):
        off=thick*(n-i)/n
        mm=np.zeros(scene.shape[:2],np.uint8)
        hull=cv2.convexHull(np.vstack([quad,quad+[0,off]]).astype(np.float32)*8).astype(np.int32)
        cv2.fillConvexPoly(mm,hull,255,lineType=cv2.LINE_AA,shift=3)
        a=(mm.astype(np.float32)/255)[...,None]
        scene=scene*(1-a)+a*(np.array(col,np.float32)/255*0.6)
    # top face
    face=cv2.warpPerspective(rgb,M,sz,flags=cv2.INTER_AREA)
    sh=cv2.warpPerspective(shade,M,sz,flags=cv2.INTER_LINEAR)
    mask=cv2.warpPerspective(np.ones((h,w),np.float32),M,sz,flags=cv2.INTER_AREA)
    # light falloff: key upper-left
    yy,xx=np.mgrid[0:sz[1],0:sz[0]].astype(np.float32)
    fall=1.06-0.22*((xx/sz[0])*0.6+(yy/sz[1])*0.8)
    out=face*(1+sh[...,None])*fall[...,None]
    if gloss is not None:
        g=cv2.warpPerspective(gloss,M,sz,flags=cv2.INTER_LINEAR)
        streak=np.clip(1-np.abs((xx/sz[0]-yy/sz[1]*0.9)-0.02)/0.10,0,1)**2
        out=out+g[...,None]*(0.10+0.42*streak[...,None])
    scene=scene*(1-mask[...,None])+np.clip(out,0,1)*mask[...,None]
    return scene
