import cv2,numpy as np,json,sys
MM=4000/127.0
GX=lambda c:550+724.5*c; GY=lambda r:1574+838*r
FRONT=cv2.imread('/tmp/ppad/fc/hi_front.png'); BACK=cv2.imread('/tmp/ppad/fc/hi_back.png')
PAPER_F=np.array([240,245,246.]); PAPER_B=np.array([20,20,20.])
def lab(x): return cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
def refine_front(R,init):
    src=np.float32([[GX(c),GY(r)] for (r,c),_ in init]); dst=np.float32([p for _,p in init])
    H0,_=cv2.findHomography(src,dst,0)
    L=lab(R); paper=np.median(L[R.mean(2)>150].reshape(-1,3),0)
    d=np.linalg.norm(L-paper,axis=2)>14
    d=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lb,st,cc=cv2.connectedComponentsWithStats(d)
    S,D=[],[]
    for r in range(5):
        for c in range(5):
            corners=np.float32([[[GX(c)+dx,GY(r)+dy]] for dx,dy in[(-268,-268),(268,-268),(268,268),(-268,268)]])
            pc=cv2.perspectiveTransform(corners,H0)[:,0]; area=cv2.contourArea(pc)
            p=cv2.perspectiveTransform(np.float32([[[GX(c),GY(r)]]]),H0)[0,0]
            x,y=int(p[0]),int(p[1])
            if not(0<=x<R.shape[1] and 0<=y<R.shape[0]): continue
            k=lb[y,x]
            if k==0: continue
            a=st[k,4]
            if 0.7*area<a<1.3*area:
                S.append([GX(c),GY(r)]); D.append(cc[k])
    S=np.float32(S); D=np.float32(D)
    H,inl=cv2.findHomography(S,D,cv2.RANSAC,8.0)
    print('refine',len(S),int(inl.sum()))
    return H
def H_sift(F,R,sc=0.35,ratio=0.75,thr=12):
    a=cv2.cvtColor(cv2.resize(F,None,fx=sc*0.9,fy=sc*0.9),cv2.COLOR_BGR2GRAY)
    b=cv2.cvtColor(cv2.resize(R,None,fx=sc,fy=sc),cv2.COLOR_BGR2GRAY)
    s=cv2.SIFT_create(8000); ka,da=s.detectAndCompute(a,None); kb,db=s.detectAndCompute(b,None)
    m=cv2.BFMatcher().knnMatch(da,db,k=2); good=[x for x,y in m if x.distance<ratio*y.distance]
    sp=np.float32([ka[g.queryIdx].pt for g in good])/(sc*0.9); dp=np.float32([kb[g.trainIdx].pt for g in good])/sc
    H,inl=cv2.findHomography(sp,dp,cv2.RANSAC,thr); print('sift',len(good),int(inl.sum())); return H
def masks(side):
    F=FRONT if side=='front' else BACK; P=PAPER_F if side=='front' else PAPER_B
    nonp=(np.abs(F.astype(float)-P).max(2)>10).astype(np.uint8)
    keep=np.zeros(nonp.shape,np.uint8)
    if side=='front':
        for r in range(5):
            for c in range(5):
                x,y=int(GX(c)),int(GY(r)); keep[y-275:y+275,x-275:x+275]=1
    else:
        M=9
        for y0 in (43,80): keep[int((y0-0.5)*MM):int((y0+24.5)*MM),:]=1
        keep[int(18*MM):int(31*MM),:int(70*MM)]=1
    txt=nonp*(1-keep)
    blk=cv2.dilate(txt,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(51,51)))
    blk=blk*(1-cv2.dilate(keep,np.ones((9,9),np.uint8)))
    clean=(1-cv2.dilate(nonp,np.ones((41,41),np.uint8)))
    return F,P,blk.astype(np.float32),clean.astype(np.float32)
def normconv(R,W,sig):
    num=cv2.GaussianBlur(R*W[...,None],(0,0),sig); den=cv2.GaussianBlur(W,(0,0),sig)[...,None]
    return num/np.maximum(den,1e-4)
def patch(R,side,H,out,sig=40,soft=0.7):
    F,P,blk,clean=masks(side); h,w=R.shape[:2]; Rf=R.astype(np.float32)
    Fw=cv2.warpPerspective(F,H,(w,h),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR).astype(np.float32)
    Mb=cv2.warpPerspective(blk,H,(w,h)); Wc=cv2.warpPerspective(clean,H,(w,h))
    inside=cv2.warpPerspective(np.ones(F.shape[:2],np.float32),H,(w,h))
    Wc=Wc*(Mb<0.01)
    S=normconv(Rf,Wc,sig)
    lum=Rf.mean(2); Sl=S.mean(2)
    if side=='front': W2=Wc*(lum>0.9*Sl)
    else: W2=Wc*(lum<1.5*Sl+4)
    S=normconv(Rf,W2,sig)
    if side=='front':
        new=Fw/P*S
    else:
        g=np.clip(S.mean(2)/P.mean(),0.6,2.0)**0.4
        new=(Fw-P)*g[...,None]*0.95+S
    new=cv2.GaussianBlur(new,(0,0),soft)
    resid=(Rf-S)*W2[...,None]; sd=np.sqrt((resid**2).sum()/max(W2.sum()*3,1))
    new+=np.random.normal(0,sd*0.8,new.shape).astype(np.float32)
    Mb=cv2.GaussianBlur(Mb,(0,0),2.5)[...,None]*inside[...,None]
    o=Rf*(1-Mb)+new*Mb
    cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8)); print('wrote',out,'noise',round(float(sd),2))
    return o
