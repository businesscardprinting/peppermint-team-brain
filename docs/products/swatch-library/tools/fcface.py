import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/ppad')
from fcpatch import lab,normconv,FRONT,PAPER_F,MM,GX,GY
HS=268
OPEN=17
def flat_corners(r,c):
    return np.float32([[GX(c)-HS,GY(r)-HS],[GX(c)+HS,GY(r)-HS],[GX(c)+HS,GY(r)+HS],[GX(c)-HS,GY(r)+HS]])
def proj(H,pts): return cv2.perspectiveTransform(np.float32(pts).reshape(-1,1,2),H).reshape(-1,2)
def detect(R,H0,thr=14):
    L=lab(R); paper=np.median(L[R.mean(2)>150].reshape(-1,3),0)
    d=(np.linalg.norm(L-paper,axis=2)>thr).astype(np.uint8)
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((OPEN,OPEN),np.uint8))
    n,lb,st,cc=cv2.connectedComponentsWithStats(d)
    found={}
    for r in range(5):
        for c in range(5):
            pc=proj(H0,flat_corners(r,c)); area=cv2.contourArea(pc); ctr=pc.mean(0)
            x,y=int(ctr[0]),int(ctr[1])
            if not(0<=x<R.shape[1] and 0<=y<R.shape[0]): continue
            k=lb[y,x]
            if k==0 or not(0.75*area<st[k,4]<1.25*area): continue
            m=(lb==k).astype(np.uint8)
            cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
            cnt=max(cs,key=cv2.contourArea); hull=cv2.convexHull(cnt)
            q=None
            for eps in np.linspace(0.005,0.05,20):
                ap=cv2.approxPolyDP(hull,eps*cv2.arcLength(hull,True),True)
                if len(ap)==4: q=ap.reshape(4,2).astype(np.float32); break
            if q is None: continue
            # order corners to match predicted
            order=[int(np.argmin(np.linalg.norm(q-p,axis=1))) for p in pc]
            if len(set(order))<4: continue
            q=q[order]
            if cv2.contourArea(q)/st[k,4]<0.9: continue
            found[(r,c)]=q
    return found
def build(R,init,out,region_mm=(5,4,122,173.8),sig=45,expand=1.0,thr=14,extra_keep=None,tol=20,transplant_missing=False):
    src=np.float32([[GX(c),GY(r)] for (r,c),_ in init]); dst=np.float32([p for _,p in init])
    H0,_=cv2.findHomography(src,dst,0)
    f=detect(R,H0,thr); 
    S_=np.concatenate([flat_corners(*k) for k in f]); D_=np.concatenate([f[k] for k in f])
    H,inl=cv2.findHomography(S_,D_,cv2.RANSAC,15.0)
    for it in range(2):
        bad=[k for k in f if np.linalg.norm(proj(H,flat_corners(*k))-f[k],axis=1).mean()>tol]
        for k in bad: f.pop(k)
        S_=np.concatenate([flat_corners(*k) for k in f]); D_=np.concatenate([f[k] for k in f])
        H,_=cv2.findHomography(S_,D_,0)
    err=np.linalg.norm(proj(H,S_)-D_,axis=1); print('kept',sorted(f),'reproj med/max',np.median(err).round(1),err.max().round(1))
    h,w=R.shape[:2]; Rf=R.astype(np.float32)
    # region
    x0,y0,x1,y1=[v*MM for v in region_mm]
    reg=np.zeros(FRONT.shape[:2],np.float32); reg[int(y0):int(y1),int(x0):int(x1)]=1
    regw=cv2.warpPerspective(reg,H,(w,h))
    cardm=(Rf.mean(2)>120).astype(np.uint8)
    n,lb,st,_=cv2.connectedComponentsWithStats(cardm); 
    k=1+np.argmax(st[1:,4]); card=(lb==k).astype(np.uint8)
    card=cv2.morphologyEx(card,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))
    card=cv2.erode(card,np.ones((45,45),np.uint8)).astype(np.float32)
    region=regw*card
    if extra_keep is not None: region*=1-extra_keep
    # shading from paper pixels outside detected swatches
    L=lab(R); paper=np.median(L[R.mean(2)>150].reshape(-1,3),0)
    pap=(np.linalg.norm(L-paper,axis=2)<10).astype(np.float32)*card
    pap=cv2.erode(pap,np.ones((9,9),np.uint8))
    S=normconv(Rf,pap,sig); W2=pap*(Rf.mean(2)>0.93*S.mean(2)); S=normconv(Rf,W2,sig)
    den=cv2.GaussianBlur(W2,(0,0),sig)
    region=region*np.clip((den-0.08)/0.15,0,1)
    Fw=cv2.warpPerspective(FRONT,H,(w,h)).astype(np.float32)
    new=Fw/PAPER_F*S
    new=cv2.GaussianBlur(new,(0,0),0.6)
    resid=(Rf-S)*W2[...,None]; sd=np.sqrt((resid**2).sum()/max(W2.sum()*3,1))
    new+=np.random.normal(0,sd*0.7,new.shape).astype(np.float32)
    # transplant swatches
    def local_H(r,c):
        ks=sorted(f,key=lambda k:(k[0]-r)**2+(k[1]-c)**2)[:6]
        s=np.concatenate([flat_corners(*k) for k in ks]); d=np.concatenate([f[k] for k in ks])
        Hl,_=cv2.findHomography(s,d,cv2.LMEDS); return Hl
    for r in range(5):
        for c in range(5):
            tgt=proj(H,flat_corners(r,c))
            srcq=f.get((r,c))
            if srcq is None:
                if not transplant_missing: continue
                srcq=proj(local_H(r,c),flat_corners(r,c))
            ce=srcq.mean(0); srce=(srcq-ce)*expand+ce
            te=tgt.mean(0); tge=(tgt-te)*expand+te
            Ht=cv2.getPerspectiveTransform(srce.astype(np.float32),tge.astype(np.float32))
            sw=cv2.warpPerspective(Rf,Ht,(w,h))
            m=np.zeros((h,w),np.float32); cv2.fillConvexPoly(m,tge.astype(np.int32),1.0)
            m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]
            new=new*(1-m)+sw*m
    region=cv2.GaussianBlur(region,(0,0),6)[...,None]
    o=Rf*(1-region)+new*region
    cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8)); return o,H
