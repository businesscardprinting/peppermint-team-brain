import cv2,numpy as np,json,os
P=json.load(open('/tmp/ppad/pd/pairs.json'))
R=cv2.imread('/tmp/ppad/r/pd/pg0.png'); h,w=R.shape[:2]
s=0.2169
xs=[(38,207),(225,394),(411,580),(598,768)]; ys=[(85,207),(228,349),(370,492),(513,637),(660,784),(806,931)]
CW,CH=88.9,50.8; FW=3000; MM=FW/CW
o=R.astype(np.float32)
def g8(x): return cv2.GaussianBlur(cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255,(0,0),2)
SQ=(CW-6-34,8.4,CW-6,42.4)
for i,p in enumerate(P):
    if i!=13 and os.environ.get('ONLY'): continue
    r,c=divmod(i,4)
    x0,x1=[v/s for v in xs[c]]; y0,y1=[v/s for v in ys[r]]
    F=cv2.imread(f'/tmp/ppad/pd/hi_{p["no"]}.png').astype(np.float32); fh,fw=F.shape[:2]
    q=120; cx0,cy0,cx1,cy1=int(x0-q),int(y0-q),int(x1+q),int(y1+q)
    sub=o[cy0:cy1,cx0:cx1].copy(); sh,sw=sub.shape[:2]
    H=np.array([[(x1-x0)/fw,0,x0-cx0],[0,(y1-y0)/fh,y0-cy0],[0,0,1]],float)
    # card mask alignment via ECC on a binary card-vs-bg proxy
    Fw=cv2.warpPerspective(F,H,(sw,sh),borderValue=(0,0,0))
    A=np.eye(2,3,dtype=np.float32)
    try: _,A=cv2.findTransformECC(g8(Fw),g8(sub),A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),None,5)
    except cv2.error: print(i+1,'ecc fail')
    M2=A[:,:2]; sx=np.linalg.norm(M2[:,0]); sy=np.linalg.norm(M2[:,1]); shear=abs(float(M2[:,0]@M2[:,1])/(sx*sy))
    if shear>0.01:
        print(i+1,'shear',round(shear,3),'-> euclidean'); A=np.eye(2,3,dtype=np.float32)
        try: _,A=cv2.findTransformECC(g8(Fw),g8(sub),A,cv2.MOTION_EUCLIDEAN,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),None,5)
        except cv2.error: A=np.eye(2,3,dtype=np.float32)
    H=np.vstack([A,[0,0,1]]).astype(float)@H
    paper=F[5,5].copy(); sqc=(np.array(SQ)*MM).astype(int)
    col=F[(sqc[1]+sqc[3])//2,(sqc[0]+sqc[2])//2].copy()
    d=col-paper; dd=max(float(d@d),1.0)
    alpha=np.clip(((F-paper)@d)/dd,0,1)
    sqm=np.zeros((fh,fw),np.float32); sqm[sqc[1]:sqc[3],sqc[0]:sqc[2]]=1
    alpha=alpha*(1-cv2.dilate(sqm,np.ones((9,9),np.uint8)))
    Aw=cv2.warpPerspective(alpha,H,(sw,sh),flags=cv2.INTER_AREA)
    card=cv2.warpPerspective(np.ones((fh,fw),np.float32),H,(sw,sh)); card=cv2.erode(card,np.ones((5,5),np.uint8)); card0=card.copy()
    # predicted square in render
    pq=cv2.perspectiveTransform(np.float32([[[sqc[0],sqc[1]]],[[sqc[2],sqc[1]]],[[sqc[2],sqc[3]]],[[sqc[0],sqc[3]]]]),H).reshape(4,2)
    # find render square: Lab distance from card paper median
    L=cv2.cvtColor(np.clip(sub,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
    inner=(card>0.5)
    pmask=np.zeros((sh,sw),np.uint8); cv2.fillConvexPoly(pmask,pq.astype(np.int32),1)
    pl=np.median(L[inner&(pmask==0)&(Aw<0.05)],0)
    dist=np.linalg.norm(L-pl,axis=2)
    big=cv2.dilate(pmask,np.ones((61,61),np.uint8))
    m=((dist>14)&(big>0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lb,st,cc=cv2.connectedComponentsWithStats(m)
    rq=None
    if n>1:
        k=1+np.argmax(st[1:,4]); parea=cv2.contourArea(pq)
        if 0.7*parea<st[k,4]<1.4*parea:
            cs,_=cv2.findContours((lb==k).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
            cnt=cv2.convexHull(max(cs,key=cv2.contourArea)); box=None
            for eps in np.linspace(0.005,0.06,25):
                ap=cv2.approxPolyDP(cnt,eps*cv2.arcLength(cnt,True),True)
                if len(ap)==4: box=ap.reshape(4,2).astype(np.float32); break
            if box is None: box=cv2.boxPoints(cv2.minAreaRect(cnt))
            order=[int(np.argmin(np.linalg.norm(box-pp,axis=1))) for pp in pq]
            if len(set(order))==4:
                cand=box[order].astype(np.float32)
                sides=lambda qq: np.array([np.linalg.norm(qq[1]-qq[0]),np.linalg.norm(qq[3]-qq[0])])
                if np.all(np.abs(sides(cand)/sides(pq)-1)<0.2): rq=cand
    if rq is None: print(i+1,p['paper'],'square not found, using predicted'); rq=pq.astype(np.float32)
    def tr(qq):
        Ht=cv2.getPerspectiveTransform(qq,pq.astype(np.float32)); im=cv2.warpPerspective(sub,Ht,(sw,sh))
        Li=cv2.cvtColor(np.clip(im,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
        pm=np.zeros((sh,sw),np.uint8); cv2.fillConvexPoly(pm,pq.astype(np.int32),1); pm=cv2.erode(pm,np.ones((9,9),np.uint8))>0
        return im,(np.linalg.norm(Li-pl,axis=2)[pm]>14).mean()
    sqimg,fr=tr(rq)
    if fr<0.97:
        # search small shifts/scales of predicted quad for best fill
        best=(fr,rq)
        ctr=pq.mean(0)
        for sc in (0.9,0.95,1.0):
            for dx in range(-30,31,10):
                for dy in range(-30,31,10):
                    qq=((pq-ctr)*sc+ctr+[dx,dy]).astype(np.float32); _,f2=tr(qq)
                    if f2>best[0]+1e-3: best=(f2,qq)
        rq=best[1]; sqimg,fr=tr(rq)
        print(i+1,'square fill',round(fr,3))
    # foil texture for glyphs: render square stretched over the card
    tx0,ty0=rq.min(0).astype(int); tx1,ty1=rq.max(0).astype(int)
    tex=sub[ty0+6:ty1-6,tx0+6:tx1-6]
    texc=cv2.resize(tex,(int(card.sum()**0.5*1.75)+1,int(card.sum()**0.5)+1))
    ys_,xs_=np.where(card>0.5); bx0,by0=xs_.min(),ys_.min()
    T=np.zeros_like(sub); hh=min(texc.shape[0],sh-by0); ww=min(texc.shape[1],sw-bx0)
    T[by0:by0+hh,bx0:bx0+ww]=texc[:hh,:ww]
    T=cv2.GaussianBlur(T,(0,0),3)
    # paper shade: median removes ink
    rsq=np.zeros((sh,sw),np.uint8); cv2.fillConvexPoly(rsq,rq.astype(np.int32),1); rsq=cv2.dilate(rsq,np.ones((25,25),np.uint8))
    pp=(card>0.5)&(rsq==0)&(np.linalg.norm(L-pl,axis=2)<10)
    pp=cv2.erode(pp.astype(np.uint8),np.ones((5,5),np.uint8))>0
    yy,xx=np.mgrid[0:sh,0:sw].astype(np.float32); xn=(xx-sw/2)/sw; yn=(yy-sh/2)/sh
    B=np.stack([np.ones_like(xn),xn,yn,xn*xn,yn*yn,xn*yn],-1)
    Bp=B[pp]; S=np.zeros_like(sub)
    resid=[]
    for ch in range(3):
        coef,*_=np.linalg.lstsq(Bp,sub[...,ch][pp],rcond=None); S[...,ch]=B@coef
        resid.append(np.std(sub[...,ch][pp]-Bp@coef))
    sd=float(np.median(resid))
    grain=cv2.GaussianBlur(np.random.normal(0,sd*1.6,(sh,sw)).astype(np.float32),(0,0),0.8)[...,None]
    lt=np.clip(S.mean(2,keepdims=True)/max(float(np.median(S[card>0.5].mean(1))),1),0.7,1.3)
    T=0.55*T+0.45*col*lt
    Aw3=cv2.GaussianBlur(Aw,(0,0),0.5)[...,None]
    face=S*(1-Aw3)+T*Aw3+grain*(1-Aw3)
    sm=np.zeros((sh,sw),np.float32); cv2.fillConvexPoly(sm,pq.astype(np.int32),1.0); sm=cv2.GaussianBlur(sm,(0,0),1.2)[...,None]
    face=face*(1-sm)+sqimg*sm
    near=(np.linalg.norm(L-pl,axis=2)<22).astype(np.float32)
    card=np.maximum(card,cv2.dilate(card,np.ones((17,17),np.uint8))*near)
    cm=cv2.GaussianBlur(card,(0,0),1.2)[...,None]
    o[cy0:cy1,cx0:cx1]=sub*(1-cm)+face*cm
cv2.imwrite('/tmp/ppad/patch/pg0g.png',np.clip(o,0,255).astype(np.uint8))
