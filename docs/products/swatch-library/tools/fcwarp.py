import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/ppad')
from fcpatch import lab,normconv,FRONT,BACK,PAPER_F,PAPER_B,MM,GX,GY
from fcface import detect,flat_corners,proj
from scipy.interpolate import RBFInterpolator
def dense_map(Hbase,src_flat,dst_rend,shape,step=16,smooth=50.0):
    """returns mapx,mapy: render px -> flat px"""
    Hinv=np.linalg.inv(Hbase)
    base=proj(Hinv,dst_rend); resid=src_flat-base
    rbf=RBFInterpolator(dst_rend.astype(np.float64),resid.astype(np.float64),kernel='thin_plate_spline',smoothing=smooth)
    h,w=shape; ys,xs=np.mgrid[0:h+step:step,0:w+step:step]
    pts=np.stack([xs.ravel(),ys.ravel()],1).astype(np.float64)
    b=proj(Hinv,pts); r=rbf(pts); m=(b+r).reshape(ys.shape+(2,)).astype(np.float32)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    u=xx/step; v=yy/step
    mx=cv2.remap(np.ascontiguousarray(m[...,0]),u,v,cv2.INTER_LINEAR); my=cv2.remap(np.ascontiguousarray(m[...,1]),u,v,cv2.INTER_LINEAR)
    return mx,my
def front(R,init,out,region_mm=(-2,-2,129,180),sig=45,thr=14,smooth=50.0,keep_pad=5):
    src=np.float32([[GX(c),GY(r)] for (r,c),_ in init]); dst=np.float32([p for _,p in init])
    H0,_=cv2.findHomography(src,dst,0)
    f=detect(R,H0,thr)
    S_=np.concatenate([flat_corners(*k) for k in f]); D_=np.concatenate([f[k] for k in f])
    Hb,_=cv2.findHomography(S_,D_,cv2.LMEDS)
    # drop gross outliers (bad detections) 
    for k in list(f):
        if np.linalg.norm(proj(Hb,flat_corners(*k))-f[k],axis=1).mean()>80: f.pop(k)
    S_=np.concatenate([flat_corners(*k) for k in f]); D_=np.concatenate([f[k] for k in f])
    Hb,_=cv2.findHomography(S_,D_,0)
    print('swatches',len(f),'H resid med',np.median(np.linalg.norm(proj(Hb,S_)-D_,axis=1)).round(1))
    h,w=R.shape[:2]; Rf=R.astype(np.float32)
    mx,my=dense_map(Hb,S_,D_,(h,w),smooth=smooth)
    Fw=cv2.remap(FRONT,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(v) for v in PAPER_F)).astype(np.float32)
    x0,y0,x1,y1=[v*MM for v in region_mm]
    region=((mx>x0)&(mx<x1)&(my>y0)&(my<y1)).astype(np.float32)
    # keep render swatches: flat swatch squares in flat coords -> via map
    sq=np.zeros(FRONT.shape[:2],np.uint8)
    for r in range(5):
        for c in range(5):
            x,y=int(GX(c)),int(GY(r)); sq[y-268-keep_pad:y+268+keep_pad,x-268-keep_pad:x+268+keep_pad]=1
    sqw=cv2.remap(sq,mx,my,cv2.INTER_NEAREST).astype(np.float32)
    for k,q in f.items(): cv2.fillConvexPoly(sqw,q.astype(np.int32),1.0)
    sqw=cv2.dilate(sqw,np.ones((5,5),np.uint8))
    L=lab(R); paper=np.median(L[R.mean(2)>150].reshape(-1,3),0)
    lum=Rf.mean(2); chroma=np.linalg.norm(L[...,1:]-128,axis=2)
    lmax=cv2.GaussianBlur(cv2.dilate(lum,np.ones((81,81),np.uint8)),(0,0),20)
    pap=((chroma<9)&(lum>0.88*lmax)&(lum>90)).astype(np.float32)
    pap=cv2.erode(pap,np.ones((9,9),np.uint8))*(1-sqw)
    S=normconv(Rf,pap,sig); W2=pap*(Rf.mean(2)>0.93*S.mean(2)); S=normconv(Rf,W2,sig)
    den=cv2.GaussianBlur(W2,(0,0),sig)
    region=region*np.clip((den-0.02)/0.06,0,1)*(1-sqw)
    new=Fw/PAPER_F*S
    new=cv2.GaussianBlur(new,(0,0),0.6)
    resid=(Rf-S)*W2[...,None]; sd=np.sqrt((resid**2).sum()/max(W2.sum()*3,1))
    new+=np.random.normal(0,min(sd,6)*0.7,new.shape).astype(np.float32)
    cv2.imwrite(out.replace('.png','_reg.jpg'),cv2.resize((region*255).astype(np.uint8),None,fx=0.25,fy=0.25)); cv2.imwrite(out.replace('.png','_den.jpg'),cv2.resize((np.clip(den,0,1)*255).astype(np.uint8),None,fx=0.25,fy=0.25))
    region=cv2.GaussianBlur(region,(0,0),1.5)[...,None]
    o=Rf*(1-region)+new*region
    cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8)); return o

def sift_matches(F,R,sc=0.35,ratio=0.75,thr=12,roi=None):
    a=cv2.cvtColor(cv2.resize(F,None,fx=sc*0.9,fy=sc*0.9),cv2.COLOR_BGR2GRAY)
    b=cv2.cvtColor(cv2.resize(R,None,fx=sc,fy=sc),cv2.COLOR_BGR2GRAY)
    s=cv2.SIFT_create(10000); ka,da=s.detectAndCompute(a,None); kb,db=s.detectAndCompute(b,None)
    m=cv2.BFMatcher().knnMatch(da,db,k=2); good=[x for x,y in m if x.distance<ratio*y.distance]
    sp=np.float32([ka[g.queryIdx].pt for g in good])/(sc*0.9); dp=np.float32([kb[g.trainIdx].pt for g in good])/sc
    H,inl=cv2.findHomography(sp,dp,cv2.RANSAC,thr); inl=inl.ravel().astype(bool)
    print('sift',len(good),inl.sum()); return H,sp[inl],dp[inl]
def back(R,out,keep_rows=True,sig=45,tps=True,smooth=200.0,H=None,occl=None):
    h,w=R.shape[:2]; Rf=R.astype(np.float32)
    Hs,sp,dp=sift_matches(BACK,R)
    if H is None: H=Hs
    if tps and len(sp)>20: mx,my=dense_map(H,sp,dp,(h,w),smooth=smooth)
    else:
        Hi=np.linalg.inv(H); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        pts=np.stack([xx.ravel(),yy.ravel()],1); q=proj(Hi,pts); mx=q[:,0].reshape(h,w); my=q[:,1].reshape(h,w)
    Fw=cv2.remap(BACK,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(v) for v in PAPER_B)).astype(np.float32)
    keep=np.zeros(BACK.shape[:2],np.uint8)
    if keep_rows:
        for y0 in (43,80): keep[int((y0-0.5)*MM):int((y0+24.5)*MM),:]=1
        keep[int(18*MM):int(31*MM),:int(70*MM)]=1
    kw=cv2.remap(keep,mx,my,cv2.INTER_NEAREST).astype(np.float32)
    region=((mx>-2*MM)&(mx<129*MM)&(my>-2*MM)&(my<180*MM)).astype(np.float32)*(1-kw)
    L=lab(R); lum=Rf.mean(2); chroma=np.linalg.norm(L[...,1:]-128,axis=2)
    lmin=cv2.GaussianBlur(cv2.erode(lum,np.ones((81,81),np.uint8)),(0,0),20)
    pap=((chroma<10)&(lum<lmin*1.25+6)&(lum<90)).astype(np.float32)
    if occl is not None: pap*=1-occl
    pap=cv2.erode(pap,np.ones((9,9),np.uint8))
    S=normconv(Rf,pap,sig); den=cv2.GaussianBlur(pap,(0,0),sig)
    region=region*np.clip((den-0.05)/0.1,0,1)
    if occl is not None: region*=1-occl
    g=np.clip(S.mean(2)/PAPER_B.mean(),0.6,2.0)**0.35
    new=(Fw-PAPER_B)*g[...,None]*0.93+S
    new=cv2.GaussianBlur(new,(0,0),0.7)
    resid=(Rf-S)*pap[...,None]; sd=np.sqrt((resid**2).sum()/max(pap.sum()*3,1))
    new+=np.random.normal(0,min(sd,5)*0.7,new.shape).astype(np.float32)
    region=cv2.GaussianBlur(region,(0,0),1.5)[...,None]
    o=Rf*(1-region)+new*region
    cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8)); return o

def front_pts(R,cent,out,region_mm=(4,3,123,174.5),sig=45,smooth=5.0,keep_pad=3,occl=None,sq_from_render=None,gate=0.004):
    S_=np.float32([[GX(c),GY(r)] for (r,c) in cent]); D_=np.float32([cent[k] for k in cent])
    Hb,_=cv2.findHomography(S_,D_,0)
    h,w=R.shape[:2]; Rf=R.astype(np.float32)
    mx,my=dense_map(Hb,S_,D_,(h,w),smooth=smooth)
    Fw=cv2.remap(FRONT,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(v) for v in PAPER_F)).astype(np.float32)
    x0,y0,x1,y1=[v*MM for v in region_mm]
    region=((mx>x0)&(mx<x1)&(my>y0)&(my<y1)).astype(np.float32)
    sq=np.zeros(FRONT.shape[:2],np.uint8)
    for r in range(5):
        for c in range(5):
            x,y=int(GX(c)),int(GY(r)); sq[y-268-keep_pad:y+268+keep_pad,x-268-keep_pad:x+268+keep_pad]=1
    sqw=cv2.remap(sq,mx,my,cv2.INTER_NEAREST).astype(np.float32)
    L=lab(R); lum=Rf.mean(2); chroma=np.linalg.norm(L[...,1:]-128,axis=2)
    lmax=cv2.GaussianBlur(cv2.dilate(lum,np.ones((81,81),np.uint8)),(0,0),20)
    pap=((chroma<9)&(lum>0.88*lmax)&(lum>90)).astype(np.float32)
    pap=cv2.erode(pap,np.ones((9,9),np.uint8))*(1-sqw)
    if occl is not None: pap*=1-occl
    S=normconv(Rf,pap,sig); W2=pap*(lum>0.93*S.mean(2)); S=normconv(Rf,W2,sig)
    den=cv2.GaussianBlur(W2,(0,0),sig*2.5)
    d1=cv2.GaussianBlur(W2,(0,0),sig)[...,None]; sm=lambda x: cv2.resize(x,(w//8,h//8),interpolation=cv2.INTER_AREA); S2=cv2.resize(normconv(sm(Rf),sm(W2),sig/2),(w,h),interpolation=cv2.INTER_LINEAR)
    S=S*np.clip(d1/0.25,0,1)+S2*(1-np.clip(d1/0.25,0,1))
    region=region*np.clip((den-gate)/(gate*3+1e-6),0,1)*(1-sqw)
    if occl is not None: region*=1-occl
    new=Fw/PAPER_F*S; new=cv2.GaussianBlur(new,(0,0),0.6)
    resid=(Rf-S)*W2[...,None]; sd=np.sqrt((resid**2).sum()/max(W2.sum()*3,1))
    new+=np.random.normal(0,min(sd,6)*0.7,new.shape).astype(np.float32)
    region=cv2.GaussianBlur(region,(0,0),1.5)[...,None]
    o=np.clip(Rf*(1-region)+new*region,0,255).astype(np.uint8)
    cv2.imwrite(out,o); return o
