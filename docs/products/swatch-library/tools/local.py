import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/ppad')
from fcpatch import lab,normconv,FRONT,BACK,PAPER_F,PAPER_B,MM
from fcwarp import sift_matches
def gray(x): return cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
def patch_rects(R,F,P,H,rects_mm,out=None,dark=True,ecc_pad=60,sig=35,g_pow=0.35,blur=0.7,ecc=True,occl=None):
    h,w=R.shape[:2]; Rf=R.astype(np.float32); o=Rf.copy()
    for (x0,y0,x1,y1) in rects_mm:
        rm=np.zeros(F.shape[:2],np.float32); rm[int(y0*MM):int(y1*MM),int(x0*MM):int(x1*MM)]=1
        mw=cv2.warpPerspective(rm,H,(w,h))
        ys,xs=np.where(mw>0.5); bx0,bx1,by0,by1=max(xs.min()-ecc_pad,0),min(xs.max()+ecc_pad,w),max(ys.min()-ecc_pad,0),min(ys.max()+ecc_pad,h)
        Fw=cv2.warpPerspective(F,H,(w,h),borderValue=tuple(float(v) for v in P)).astype(np.float32)
        A=np.eye(2,3,dtype=np.float32)
        if ecc and (occl is None or occl[by0:by1,bx0:bx1].mean()<0.02):
            a=gray(Fw[by0:by1,bx0:bx1]); b=gray(Rf[by0:by1,bx0:bx1])
            a=cv2.GaussianBlur(a,(0,0),2); b=cv2.GaussianBlur(b,(0,0),2)
            try:
                _,A=cv2.findTransformECC(a,b,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),None,5)
            except cv2.error as e: print('ecc fail',e)
        print('rect',(x0,y0,x1,y1),'shift',A[:,2].round(1))
        T=np.vstack([A,[0,0,1]]); T0=np.array([[1,0,-bx0],[0,1,-by0],[0,0,1]],float); Hl=np.linalg.inv(T0)@np.linalg.inv(T)@T0@H if False else np.linalg.inv(T0)@T@T0@H
        # ECC warp maps template coords->input coords: b(x') with x'=A x; so content at a(x) appears at b(Ax)
        Fw=cv2.warpPerspective(F,Hl,(w,h),borderValue=tuple(float(v) for v in P)).astype(np.float32)
        mw=cv2.warpPerspective(rm,Hl,(w,h))
        lum=Rf.mean(2); L=lab(R); chroma=np.linalg.norm(L[...,1:]-128,axis=2)
        if dark:
            lmin=cv2.GaussianBlur(cv2.erode(lum,np.ones((61,61),np.uint8)),(0,0),15)
            pap=((chroma<12)&(lum<lmin*1.3+6)).astype(np.float32)
            if occl is not None: pap*=(1-occl)
        else:
            lmax=cv2.GaussianBlur(cv2.dilate(lum,np.ones((61,61),np.uint8)),(0,0),15)
            pap=((chroma<10)&(lum>0.9*lmax)).astype(np.float32)
        S=normconv(Rf,pap,sig)
        if dark:
            g=np.clip(S.mean(2)/P.mean(),0.6,2.0)**g_pow
            new=(Fw-P)*g[...,None]*0.93+S
        else:
            new=Fw/P*S
        new=cv2.GaussianBlur(new,(0,0),blur)
        resid=(Rf-S)*pap[...,None]; sd=np.sqrt((resid**2).sum()/max(pap.sum()*3,1))
        new+=np.random.normal(0,min(sd,5)*0.6,new.shape).astype(np.float32)
        m=cv2.GaussianBlur(mw,(0,0),3)
        if occl is not None: m=m*(1-occl)
        m=m[...,None]
        o=o*(1-m)+new*m
    if out: cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8))
    return o
