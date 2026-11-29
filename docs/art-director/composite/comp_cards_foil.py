import cv2, numpy as np
def warp(layer, quad, shape, ss=2):
    h,w=layer.shape[:2]
    src=np.float32([[0,0],[w,0],[w,h],[0,h]]); dst=np.float32(quad)*ss
    M=cv2.getPerspectiveTransform(src,dst)
    out=cv2.warpPerspective(layer.astype(np.float32),M,(shape[1]*ss,shape[0]*ss),flags=cv2.INTER_LINEAR)
    return cv2.resize(out,(shape[1],shape[0]),interpolation=cv2.INTER_AREA)
def comp(scene_path, cards, out_path, ink_rgb=(46,46,48)):
    sc=cv2.imread(scene_path)[:,:,::-1].astype(np.float32)
    H,W=sc.shape[:2]; out=sc.copy()
    for quad,ink,foil in cards:
        h,w=ink.shape
        face=warp(np.ones((h,w),np.float32),quad,(H,W))
        # inset slightly so art never touches the edge pixels
        a_ink=warp(ink,quad,(H,W)); a_f=warp(foil,quad,(H,W))
        lum=sc.mean(2); m=face>0.99
        paper=np.median(sc[m],0); shade=(sc/paper).clip(0,1.3)
        inkc=np.array(ink_rgb,np.float32)*shade*1.05
        out=out*(1-a_ink[...,None])+inkc*a_ink[...,None]
        # foil: gradient along card diagonal (light from upper left), bite shading from mask gradient
        u=warp(np.tile(np.linspace(0,1,w,dtype=np.float32),(h,1)),quad,(H,W))
        v=warp(np.tile(np.linspace(0,1,h,dtype=np.float32)[:,None],(1,w)),quad,(H,W))
        t=(0.6*u+0.4*v)
        g=0.62+0.55*np.exp(-((t-0.32)/0.18)**2)+0.18*np.exp(-((t-0.75)/0.12)**2)
        rng=np.random.default_rng(1); n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.2)*0.035
        base=np.array([212,172,98],np.float32)
        fc=base*(g+n)[...,None]*shade.mean(2,keepdims=True)**0.5
        # deboss bite: emboss-style edge from blurred mask
        fb=cv2.GaussianBlur(a_f,(0,0),1.6)
        gx=cv2.Sobel(fb,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(fb,cv2.CV_32F,0,1,ksize=3)
        bite=(-(gx*0.7+gy*0.7))*0.9   # recessed: upper-left walls darker
        fc=fc*(1+np.clip(bite,-0.5,0.5)[...,None]*0.5)
        out=out*(1-a_f[...,None])+fc.clip(0,255)*a_f[...,None]
        # soft shadow ring on paper just outside foil
        ring=np.clip(cv2.GaussianBlur(a_f,(0,0),2.5)-a_f,0,1)
        out=out*(1-0.18*ring[...,None])
    cv2.imwrite(out_path,out.clip(0,255)[:,:,::-1].astype(np.uint8))
