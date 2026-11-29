# Vector engine true-up kit v1 (Cowork, 2026-10-07, built on PP-2026-0765)

Reusable code for the AI vector engine: geometric true-up of an engine raster (Nano Banana Pro flat redraw) into press-clean vector, real-type re-setting with font fitting, K100 plate export and Pressman checks. Recreate each file below in a work folder (pip: opencv-python-headless scikit-image scipy cairosvg fonttools uharfbuzz svgpathtools shapely reportlab pikepdf; apt: potrace; fonts via npm @fontsource/<name> → woff2 → ttf with fontTools). Job-specific example: `claude/proofs/pp-2026-0765-between-tracks/build0765_v03.py`.

## trueup.py
```python
import numpy as np, cv2
from scipy.interpolate import splprep, splev
from scipy.ndimage import gaussian_filter1d
import bezfit
def cross2(a,b):
    a=np.asarray(a);b=np.asarray(b)
    return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def clean_mask(m, r=5, hole_min=4000, speck_min=4000):
    m=m.astype(np.uint8)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,k)
    # remove small specks and small holes
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    for i in range(1,n):
        if st[i,4]<speck_min: m[lab==i]=0
    inv=1-m; n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)
    for i in range(1,n):
        if st[i,4]<hole_min: m[lab==i]=1
    return m.astype(bool)
def _line_fit(pts):
    c=pts.mean(0); u,s,vt=np.linalg.svd(pts-c); d=vt[0]; return c,d
def _snap(d,deg=3.0):
    ang=np.degrees(np.arctan2(d[1],d[0]))%180
    for t in (0,90,180):
        if abs(ang-t)<deg:
            a=np.radians(t); return np.array([np.cos(a),np.sin(a)])
    return d
def _isect(c1,d1,c2,d2):
    A=np.array([d1,-d2]).T
    if abs(np.linalg.det(A))<1e-6: return None
    t=np.linalg.solve(A,c2-c1); return c1+t[0]*d1
def contour_segments(C, eps=5.0, lmin=50, tol=3.5, snapdeg=3.0):
    """C: Nx2 closed contour (px). returns list of runs: ('L',c,d,i0,i1) or ('C',i0,i1) in index space"""
    N=len(C)
    approx=cv2.approxPolyDP(C.reshape(-1,1,2).astype(np.int32),eps,True).reshape(-1,2)
    # map approx vertices to contour indices
    idx=[]
    for p in approx:
        i=int(np.argmin(((C-p)**2).sum(1))); idx.append(i)
    order=np.argsort(idx); idx=[idx[i] for i in order]
    segs=[]
    for k in range(len(idx)):
        i0=idx[k]; i1=idx[(k+1)%len(idx)]
        span=(i1-i0)%N
        if span<2: continue
        ii=(i0+np.arange(span+1))%N; pts=C[ii].astype(float)
        L=np.linalg.norm(pts[-1]-pts[0])
        if L<lmin:
            v=(pts[-1]-pts[0])/max(L,1e-9); ang=np.degrees(np.arctan2(v[1],v[0]))%90
            hv=min(ang,90-ang)<4.0
            if not (hv and L>=18): segs.append(['C',i0,i1]); continue
        # trim 12% ends for fit
        a=int(len(pts)*0.12); b=len(pts)-a
        c,d=_line_fit(pts[a:b] if b-a>3 else pts)
        dev=np.abs(cross2(d,pts-c)).max()
        if dev<tol*1.6:
            d=_snap(d,snapdeg)
            # re-centre after snapping: median offset
            nrm=np.array([-d[1],d[0]]); off=np.median((pts[a:b]-c)@nrm); c=c+nrm*off
            segs.append(['L',i0,i1,c,d])
        else: segs.append(['C',i0,i1])
    # merge consecutive C runs, merge collinear L runs
    out=[]
    for s in segs:
        if out and s[0]=='C' and out[-1][0]=='C': out[-1][2]=s[2]
        elif out and s[0]=='L' and out[-1][0]=='L' and abs(abs(out[-1][4]@s[4])-1)<1e-4 and abs(cross2(out[-1][4],s[3]-out[-1][3]))<tol:
            out[-1][2]=s[2]
        else: out.append(s)
    if len(out)>1 and out[0][0]=='C' and out[-1][0]=='C':
        out[0][1]=out[-1][1]; out.pop()
    out=_refine(C,out,tol,lmin)
    return out
def _odir(C,s):
    N=len(C); d=s[4]; v=C[s[2]]-C[s[1]]
    return d if v@d>=0 else -d
def _cdir(C,i0,i1,at_start,n=18):
    N=len(C); span=(i1-i0)%N
    k=min(n,max(2,span))
    if at_start: a=C[i0]; b=C[(i0+k)%N]
    else: a=C[(i1-k)%N]; b=C[i1]
    v=(b-a).astype(float); nv=np.linalg.norm(v); return v/nv if nv>0 else v
def _ang(u,v):
    return np.degrees(np.arccos(np.clip(u@v,-1,1)))
def _is_hv(d): return abs(d[0])<1e-9 or abs(d[1])<1e-9
def _refine(C,segs,tol,lmin):
    N=len(C)
    changed=True
    while changed and len(segs)>1:
        changed=False
        n=len(segs)
        # merge adjacent parallel lines with small offset
        for k in range(n):
            a=segs[k]; b=segs[(k+1)%n]
            if a[0]=='L' and b[0]=='L' and (k+1)%n!=k and abs(abs(a[4]@b[4])-1)<1e-6 and abs(cross2(a[4],b[3]-a[3]))<4*tol:
                span=(b[2]-a[1])%N; ii=(a[1]+np.arange(span+1))%N; pts=C[ii].astype(float)
                c,d=_line_fit(pts); d=_snap(d,3.0) if _is_hv(a[4]) else d
                nrm=np.array([-d[1],d[0]]); c=c+nrm*np.median((pts-c)@nrm)
                segs[k]=['L',a[1],b[2],c,d]; segs.pop((k+1)%n); changed=True; break
        if changed: continue
        # demote non-HV lines without sharp corners at both ends
        for k in range(n):
            s=segs[k]
            if s[0]!='L': continue
            hv=_is_hv(s[4]); Ls=np.linalg.norm(C[s[2]]-C[s[1]])
            if hv and Ls>=3*lmin: continue
            d=_odir(C,s); p=segs[(k-1)%n]; q=segs[(k+1)%n]
            dp=_odir(C,p) if p[0]=='L' else _cdir(C,p[1],p[2],False)
            dq=_odir(C,q) if q[0]=='L' else _cdir(C,q[1],q[2],True)
            if p[0]=='C' and len(p)>3: dp=None
            a1=_ang(dp,d) if dp is not None else 90; a2=_ang(d,dq)
            if (hv and max(a1,a2)<15) or ((not hv) and min(a1,a2)<22) or (hv and Ls<lmin and min(a1,a2)<22):
                segs[k]=['C',s[1],s[2]]; changed=True
        if changed:
            out=[]
            for s in segs:
                if out and s[0]=='C' and out[-1][0]=='C': out[-1][2]=s[2]
                else: out.append(s)
            if len(out)>1 and out[0][0]=='C' and out[-1][0]=='C':
                out[0][1]=out[-1][1]; out.pop()
            segs=out
    # sharpen short curve runs between H/V lines (raster-rounded corners and short end caps)
    n=len(segs); out=[]
    for k,sg in enumerate(segs):
        p=segs[(k-1)%n]; q=segs[(k+1)%n]
        span=(sg[2]-sg[1])%N if sg[0]=='C' else 0
        if sg[0]=='C' and len(sg)==3 and p[0]=='L' and q[0]=='L' and span<3*lmin and _is_hv(p[4]) and _is_hv(q[4]) and n>2:
            ii=(sg[1]+np.arange(span+1))%N; pts=C[ii].astype(float)
            if abs(p[4]@q[4])<1e-6:   # perpendicular -> one sharp corner
                pc=_isect(p[3],p[4],q[3],q[4])
                if pc is not None and np.min(np.linalg.norm(pts-pc,axis=1))<0.25*lmin:
                    out.append(sg+['corner']); continue
            elif abs(abs(p[4]@q[4])-1)<1e-6:   # parallel -> straight end cap between them (only if the run is straight)
                d=np.array([-p[4][1],p[4][0]]); d=_snap(d,3.0)
                mid=pts[len(pts)//5: max(len(pts)//5+1, 4*len(pts)//5)]
                c=np.median(mid,axis=0)
                if np.abs(cross2(d,mid-c)).max()<2.5*tol:
                    out.append(['L',sg[1],sg[2],c,d]); continue
        if sg[0]=='C' and len(sg)==3 and p[0]=='L' and q[0]=='L' and span<2*lmin and n>2 and not (_is_hv(p[4]) and _is_hv(q[4])):
            ii=(sg[1]+np.arange(span+1))%N; pts=C[ii].astype(float)
            pc=_isect(p[3],p[4],q[3],q[4])
            turn=_ang(_odir(C,p),_odir(C,q))
            if pc is not None and turn>30 and np.min(np.linalg.norm(pts-pc,axis=1))<0.25*lmin:
                out.append(sg+['corner']); continue
        out.append(sg)
    return out
def true_contour(C, eps=5.0, lmin=50, tol=3.5, smooth=6.0, corner_run=30, err=0.8, snapdeg=3.0):
    """returns list of path cmds in px: [('M',p),('L',p),('C',c1,c2,p),...]"""
    C=C.reshape(-1,2).astype(float); N=len(C)
    segs=contour_segments(C,eps,lmin,tol,snapdeg)
    Ls=[s for s in segs if s[0]=='L']
    if len(Ls)==0:
        # pure curve: periodic smoothing
        Cs=np.c_[gaussian_filter1d(C[:,0],smooth,mode='wrap'),gaussian_filter1d(C[:,1],smooth,mode='wrap')]
        P=Cs[::3]; P=np.vstack([P,P[:1]])
        bz=bezfit.fit(P,err)
        cmds=[('M',bz[0][0])]+[('C',b[1],b[2],b[3]) for b in bz]
        return cmds
    # rotate so first seg is L
    st=next(i for i,s in enumerate(segs) if s[0]=='L'); segs=segs[st:]+segs[:st]
    n=len(segs)
    # compute endpoints for each L: start/end points
    ends={}
    for k,s in enumerate(segs):
        if s[0]!='L': continue
        c,d=s[3],s[4]
        def proj(p): return c+((p-c)@d)*d
        ends[k]=[proj(C[s[1]]),proj(C[s[2]])]
    # handle L-L adjacency and L-shortC-L as corners
    for k,s in enumerate(segs):
        if s[0]!='L': continue
        k2=(k+1)%n; s2=segs[k2]
        if s2[0]=='L':
            p=_isect(s[3],s[4],s2[3],s2[4])
            if p is not None and np.linalg.norm(p-C[s[2]])<max(4*eps,30): ends[k][1]=p; ends[k2][0]=p
        elif s2[0]=='C':
            k3=(k+2)%n; s3=segs[k3]
            span=(s2[2]-s2[1])%N
            flagged=len(s2)>3 and s2[3]=='corner'
            if s3[0]=='L' and (span<corner_run or flagged) and k3!=k:
                p=_isect(s[3],s[4],s3[3],s3[4])
                if p is not None and (flagged or (np.linalg.norm(p-C[s2[1]])<corner_run and np.linalg.norm(p-C[s2[2]])<corner_run)):
                    ends[k][1]=p; ends[k3][0]=p
                    if not flagged: s2.append('corner')
    # pull line ends back from the curve junction so the curve can ease in tangentially (no nicks)
    for k,s_ in enumerate(segs):
        if s_[0]!='L': continue
        span=(s_[2]-s_[1])%N; m=int(min(14,max(2,span//5)))
        nx=segs[(k+1)%n]; pv=segs[(k-1)%n]
        c,d=s_[3],s_[4]
        proj=lambda p: c+((p-c)@d)*d
        od=_odir(C,s_)
        if nx[0]=='C' and not (len(nx)>3 and nx[3]=='corner') and _ang(od,_cdir(C,nx[1],nx[2],True,30))<35:
            ends[k][1]=proj(C[(s_[2]-m)%N]); nx[1]=(nx[1]-m)%N
        if pv[0]=='C' and not (len(pv)>3 and pv[3]=='corner') and _ang(_cdir(C,pv[1],pv[2],False,30),od)<35:
            ends[k][0]=proj(C[(s_[1]+m)%N]); pv[2]=(pv[2]+m)%N
    cmds=[('M',ends[0][0]),('L',ends[0][1])]
    for k in range(1,n+1):
        kk=k%n; s=segs[kk]
        if s[0]=='L':
            if kk==0: break
            if np.linalg.norm(ends[kk][0]-cmds[-1][-1])>0.5: cmds.append(('L',ends[kk][0]))
            cmds.append(('L',ends[kk][1]))
        else:
            if len(s)>3 and s[3]=='corner': continue
            # curve between prev end and next start
            prev=segs[(kk-1)%n]; nxt=segs[(kk+1)%n]
            a=cmds[-1][-1]
            b=ends[(kk+1)%n][0] if nxt[0]=='L' else C[s[2]]
            span=(s[2]-s[1])%N
            ii=(s[1]+np.arange(span+1))%N; pts=C[ii].astype(float)
            if len(pts)>9:
                pts=np.c_[gaussian_filter1d(pts[:,0],smooth,mode='nearest'),gaussian_filter1d(pts[:,1],smooth,mode='nearest')]
            pts[0]=a; pts[-1]=b
            # tangents: continue line directions if smooth join (<25deg)
            t1=None;t2=None
            if prev[0]=='L':
                d=prev[4]*np.sign((ends[(kk-1)%n][1]-ends[(kk-1)%n][0])@prev[4] or 1)
                v=pts[min(15,len(pts)-1)]-a
                if np.linalg.norm(v)>0 and (d@v)/np.linalg.norm(v)>np.cos(np.radians(35)): t1=d
            if nxt[0]=='L':
                d=nxt[4]*np.sign((ends[(kk+1)%n][1]-ends[(kk+1)%n][0])@nxt[4] or 1)
                v=pts[max(-16,-len(pts))]-b
                if np.linalg.norm(v)>0 and (-d@v)/np.linalg.norm(v)>np.cos(np.radians(35)): t2=-d
            if t1 is None and prev[0]=='L' and len(pts)>12:
                dd=np.linalg.norm(pts-a,axis=1); kk=int(np.argmax(dd>12)) if (dd>12).any() else 0
                if 0<kk<len(pts)-4: pts=np.vstack([pts[:1],pts[kk:]])
            if t2 is None and nxt[0]=='L' and len(pts)>12:
                dd=np.linalg.norm(pts-b,axis=1)[::-1]; kk=int(np.argmax(dd>12)) if (dd>12).any() else 0
                if 0<kk<len(pts)-4: pts=np.vstack([pts[:len(pts)-kk],pts[-1:]])
            P=pts[::2] if len(pts)>6 else pts
            P=np.vstack([pts[:1],P[1:-1],pts[-1:]]) if len(P)>2 else P
            P[0]=a;P[-1]=b
            if len(P)<3: cmds.append(('L',b)); continue
            for bz in bezfit.fit(P,err,t1,t2): cmds.append(('C',bz[1],bz[2],bz[3]))
    return cmds
def trace_mask(m, **kw):
    cs,hier=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    paths=[]
    for C in cs:
        if cv2.contourArea(C)<200: continue
        paths.append(true_contour(C,**kw))
    return paths
def cmds_to_d(paths, k=1.0, ox=0.0, oy=0.0):
    out=[]
    f=lambda p:'%.3f,%.3f'%(p[0]*k+ox,p[1]*k+oy)
    for cm in paths:
        s=[]
        for c in cm:
            if c[0]=='M': s.append('M'+f(c[1]))
            elif c[0]=='L': s.append('L'+f(c[1]))
            else: s.append('C'+f(c[1])+' '+f(c[2])+' '+f(c[3]))
        out.append(' '.join(s)+'Z')
    return ' '.join(out)
```

## bezfit.py
```python
# Schneider cubic bezier fitting (compact)
import numpy as np
def _bez(ctrl,t):
    t=t[:,None]; mt=1-t
    return mt**3*ctrl[0]+3*mt**2*t*ctrl[1]+3*mt*t**2*ctrl[2]+t**3*ctrl[3]
def _q1(c,t):
    t=t[:,None];mt=1-t
    return 3*mt**2*(c[1]-c[0])+6*mt*t*(c[2]-c[1])+3*t**2*(c[3]-c[2])
def _q2(c,t):
    t=t[:,None]
    return 6*(1-t)*(c[2]-2*c[1]+c[0])+6*t*(c[3]-2*c[2]+c[1])
def _chord(P):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return d/d[-1] if d[-1]>0 else d
def _gen(P,u,t1,t2):
    A1=t1[None,:]*(3*(1-u)**2*u)[:,None]; A2=t2[None,:]*(3*(1-u)*u**2)[:,None]
    C=np.array([[ (A1*A1).sum(), (A1*A2).sum()],[ (A1*A2).sum(), (A2*A2).sum()]])
    tmp=P-_bez(np.array([P[0],P[0],P[-1],P[-1]]),u)
    X=np.array([(A1*tmp).sum(),(A2*tmp).sum()])
    det=C[0,0]*C[1,1]-C[0,1]**2
    seg=np.linalg.norm(P[-1]-P[0])
    if abs(det)>1e-12:
        a1=(X[0]*C[1,1]-X[1]*C[0,1])/det; a2=(C[0,0]*X[1]-C[0,1]*X[0])/det
    else: a1=a2=seg/3
    if a1<seg*1e-6 or a2<seg*1e-6: a1=a2=seg/3
    return np.array([P[0],P[0]+t1*a1,P[-1]+t2*a2,P[-1]])
def _repar(c,P,u):
    d=_bez(c,u)-P; q1=_q1(c,u); q2=_q2(c,u)
    num=(d*q1).sum(1); den=(q1*q1).sum(1)+(d*q2).sum(1)
    den[den==0]=1e-12
    return np.clip(u-num/den,0,1)
def fit(P,err,t1=None,t2=None):
    P=np.asarray(P,float)
    if len(P)<2: return []
    if t1 is None: t1=P[1]-P[0]; t1/=np.linalg.norm(t1)+1e-12
    if t2 is None: t2=P[-2]-P[-1]; t2/=np.linalg.norm(t2)+1e-12
    if len(P)==2:
        d=np.linalg.norm(P[1]-P[0])/3; return [np.array([P[0],P[0]+t1*d,P[1]+t2*d,P[1]])]
    u=_chord(P); c=_gen(P,u,t1,t2)
    for it in range(20):
        e=np.linalg.norm(_bez(c,u)-P,axis=1); mi=int(e.argmax())
        if e.max()<err: return [c]
        u=_repar(c,P,u); c=_gen(P,u,t1,t2)
    e=np.linalg.norm(_bez(c,u)-P,axis=1)
    if e.max()<err: return [c]
    mi=int(np.clip(e.argmax(),1,len(P)-2))
    tc=P[mi-1]-P[mi+1]; tc/=np.linalg.norm(tc)+1e-12
    return fit(P[:mi+1],err,t1,tc)+fit(P[mi:],err,-tc,t2)
```

## geom.py
```python
# shared geometry: subpaths as lists of ('M',p)/('L',p)/('C',c1,c2,p) in pt, y-down; closed implicitly
import numpy as np
from fontTools.pens.basePen import BasePen
K=0.5522847498
def circle(cx,cy,r,ccw=False):
    pts=[(cx+r,cy),(cx,cy+r),(cx-r,cy),(cx,cy-r)]
    if ccw: pts=pts[::-1]
    sp=[('M',np.array(pts[0]))]
    for i in range(4):
        a=np.array(pts[i]); b=np.array(pts[(i+1)%4]); c=np.array([cx,cy])
        ta=np.array([-(a-c)[1],(a-c)[0]]); tb=np.array([-(b-c)[1],(b-c)[0]])
        if ccw: ta=-ta; tb=-tb
        sp.append(('C',a+ta*K,b-tb*K,b))
    return sp
def stadium_v(cx,top,bot,w):
    r=w/2; y0=top+r; y1=bot-r
    sp=[('M',np.array([cx+r,y0])),('L',np.array([cx+r,y1]))]
    # bottom semicircle: (cx+r,y1)->(cx,y1+r)->(cx-r,y1)
    sp.append(('C',np.array([cx+r,y1+r*K]),np.array([cx+r*K,y1+r]),np.array([cx,y1+r])))
    sp.append(('C',np.array([cx-r*K,y1+r]),np.array([cx-r,y1+r*K]),np.array([cx-r,y1])))
    sp.append(('L',np.array([cx-r,y0])))
    sp.append(('C',np.array([cx-r,y0-r*K]),np.array([cx-r*K,y0-r]),np.array([cx,y0-r])))
    sp.append(('C',np.array([cx+r*K,y0-r]),np.array([cx+r,y0-r*K]),np.array([cx+r,y0])))
    return sp
def rect(x0,y0,x1,y1):
    return [('M',np.array([x0,y0])),('L',np.array([x1,y0])),('L',np.array([x1,y1])),('L',np.array([x0,y1]))]
class RecPen(BasePen):
    """records glyph outlines into subpaths in pt with transform (k,0,0,-k,x,y)"""
    def __init__(self,gs,k,x,y):
        super().__init__(gs); self.k=k;self.x=x;self.y=y;self.subs=[];self.cur=None;self.last=None
    def T(self,p): return np.array([self.x+p[0]*self.k,self.y-p[1]*self.k])
    def _moveTo(self,p): self.cur=[('M',self.T(p))]; self.subs.append(self.cur); self.last=np.array(p,float)
    def _lineTo(self,p): self.cur.append(('L',self.T(p))); self.last=np.array(p,float)
    def _curveToOne(self,a,b,c): self.cur.append(('C',self.T(a),self.T(b),self.T(c))); self.last=np.array(c,float)
    def _qCurveToOne(self,a,b):
        p0=self.last; a=np.array(a,float); b=np.array(b,float)
        c1=p0+2/3*(a-p0); c2=b+2/3*(a-b); self._curveToOne(c1,c2,b)
    def _closePath(self): pass
    def _endPath(self): pass
def svgpath_to_subs(d, k, ox, oy):
    """parse an SVG path (M,L,H,V,C,A(only small),Z absolute) like mdi icons via svgpathtools"""
    from svgpathtools import parse_path, Line, CubicBezier, Arc, QuadraticBezier
    P=parse_path(d); subs=[]; cur=None; prev_end=None
    f=lambda z: np.array([ox+z.real*k, oy+z.imag*k])
    for seg in P:
        if prev_end is None or abs(seg.start-prev_end)>1e-6:
            cur=[('M',f(seg.start))]; subs.append(cur)
        if isinstance(seg,Line): cur.append(('L',f(seg.end)))
        elif isinstance(seg,CubicBezier): cur.append(('C',f(seg.control1),f(seg.control2),f(seg.end)))
        elif isinstance(seg,QuadraticBezier):
            p0,a,b=seg.start,seg.control,seg.end; cur.append(('C',f(p0+2/3*(a-p0)),f(b+2/3*(a-b)),f(b)))
        elif isinstance(seg,Arc):
            # approximate arc by cubic pieces
            n=max(1,int(np.ceil(abs(seg.delta)/90)))
            for i in range(n):
                t0=i/n; t1=(i+1)/n
                p0=seg.point(t0); p1=seg.point(t1); d0=seg.derivative(t0); d1=seg.derivative(t1)
                h=(t1-t0)/3
                cur.append(('C',f(p0+d0*h),f(p1-d1*h),f(p1)))
        prev_end=seg.end
    return subs
def subs_to_svg_d(subs):
    out=[]
    for sp in subs:
        s=[]
        for c in sp:
            if c[0]=='M': s.append('M%.4f,%.4f'%tuple(c[1]))
            elif c[0]=='L': s.append('L%.4f,%.4f'%tuple(c[1]))
            else: s.append('C%.4f,%.4f %.4f,%.4f %.4f,%.4f'%(*c[1],*c[2],*c[3]))
        out.append(' '.join(s)+'Z')
    return ' '.join(out)
def node_count(subs): return sum(len(sp) for sp in subs)
```

## typeset.py
```python
import uharfbuzz as hb, numpy as np, io, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
FD='/tmp/claude-0/-home-claude/c752f773-76a9-5c9e-90ed-14f6b491d16a/scratchpad/fonts/ttf/'
_cache={}
def font(name):
    if name not in _cache:
        p=FD+name+'.ttf'
        blob=hb.Blob.from_file_path(p); face=hb.Face(blob); f=hb.Font(face)
        tt=TTFont(p); _cache[name]=(f,tt,tt.getGlyphSet(),tt['head'].unitsPerEm)
    return _cache[name]
def shape(name,text):
    f,tt,gs,upm=font(name)
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f,buf,{"kern":True,"liga":False})
    order=tt.getGlyphOrder()
    out=[];x=0
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        out.append((order[info.codepoint],x+pos.x_offset,pos.y_offset,info.cluster)); x+=pos.x_advance
    return out,x
PAIR_EXTRA={('t','w'):0.35}
def layout(name,text,size,track=0.0,x0=0.0,baseline=0.0,word_extra=0.0):
    """returns list of (glyphname, x_pt, y_pt baseline) ; size in pt; track in pt added after each glyph"""
    f,tt,gs,upm=font(name)
    gl,_=shape(name,text); k=size/upm; res=[]; extra=0.0
    for i,(g,x,y,cl) in enumerate(gl):
        ch=text[cl]
        res.append((g,x0+x*k+extra,baseline-y*k))
        nxt=text[gl[i+1][3]] if i+1<len(gl) else ''
        extra+=track + (word_extra if ch==' ' else 0) + PAIR_EXTRA.get((ch,nxt),0.0)
    return res
def path_d(name,placed,size):
    f,tt,gs,upm=font(name); k=size/upm; ds=[]
    for g,x,y in placed:
        pen=SVGPathPen(gs); tp=TransformPen(pen,(k,0,0,-k,x,y)); gs[g].draw(tp); ds.append(pen.getCommands())
    return ' '.join(d for d in ds if d)
def ink_bounds(name,placed,size):
    f,tt,gs,upm=font(name); k=size/upm; B=None
    for g,x,y in placed:
        bp=BoundsPen(gs); tp=TransformPen(bp,(k,0,0,-k,x,y)); gs[g].draw(tp)
        if bp.bounds:
            b=bp.bounds
            B=b if B is None else (min(B[0],b[0]),min(B[1],b[1]),max(B[2],b[2]),max(B[3],b[3]))
    return B
def raster(d,box,ppt):
    x0,y0,x1,y1=box; W=int(round((x1-x0)*ppt)); H=int(round((y1-y0)*ppt))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{x0} {y0} {x1-x0} {y1-y0}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff"/><path d="{d}" fill="#000" fill-rule="nonzero"/></svg>'
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('L')
    return np.array(im)<128
def fit(name,text,tb):
    """fit text ink box to target box tb=(x0,y0,x1,y1) pt. returns size,track,placed"""
    # size from height
    pl=layout(name,text,10); b=ink_bounds(name,pl,10)
    size=10*(tb[3]-tb[1])/(b[3]-b[1])
    pl=layout(name,text,size); b=ink_bounds(name,pl,size)
    n=len(pl)-1
    track=((tb[2]-tb[0])-(b[2]-b[0]))/max(n,1)
    pl=layout(name,text,size,track); b=ink_bounds(name,pl,size)
    dx=tb[0]-b[0]; dy=tb[3]-b[3]
    pl=[(g,x+dx,y+dy) for g,x,y in pl]
    return size,track,pl
```

## seg.py
```python
import numpy as np, cv2, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
S=1200/72
def load(name):
    a=np.array(Image.open(f'../src/m_{name}-1.png').convert('L'))<128
    return a
def lines(a, xr=None, gap=8):
    # row-projection segmentation within x-range
    sub=a if xr is None else a[:,xr[0]:xr[1]]
    rows=sub.any(1); out=[]; y=0; H=len(rows)
    while y<H:
        if rows[y]:
            y0=y
            while y<H and rows[y]: y+=1
            out.append((y0,y))
        y+=1
    # merge close
    m=[]
    for r in out:
        if m and r[0]-m[-1][1]<gap: m[-1]=(m[-1][0],r[1])
        else: m.append(r)
    res=[]
    for y0,y1 in m:
        cols=np.where(sub[y0:y1].any(0))[0]
        x0=cols[0]+(xr[0] if xr else 0); x1=cols[-1]+1+(xr[0] if xr else 0)
        res.append((x0,y0,x1,y1))
    return res
if __name__=='__main__':
    for n in ['FRONT_1','FRONT_2','BACK_1','BACK_2']:
        a=load(n); print(n,a.shape)
        for b in lines(a): print('   ',b,' pt:',[round(v/S,2) for v in b], 'h_pt=%.2f'%((b[3]-b[1])/S))
```

## export.py
```python
import pickle, numpy as np, io, cairosvg
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor
from geom import subs_to_svg_d, node_count
OUT='/tmp/claude-0/-home-claude/c752f773-76a9-5c9e-90ed-14f6b491d16a/scratchpad/out/'
PW,PH=261.0,153.0; TRIM=(4.5,4.5,256.5,148.5)
plates=pickle.load(open('plates_v03.pkl','rb'))
NAMES={'FRONT_1':'PP-2026-0765_FRONT_1-HF-CH-P81_v03','FRONT_2':'PP-2026-0765_FRONT_2-HF-CH-PEARL-WHITE_v03',
       'BACK_1':'PP-2026-0765_BACK_1-HF-CH-P81_v03','BACK_2':'PP-2026-0765_BACK_2-HF-CH-PEARL-WHITE_v03'}
FOIL={'FRONT_1':'Champagne Gold hot foil (HF-CH-P81)','FRONT_2':'Pearl White hot foil (HF-CH-PEARL-WHITE)','BACK_1':'Champagne Gold hot foil (HF-CH-P81)','BACK_2':'Pearl White hot foil (HF-CH-PEARL-WHITE)'}
def svg_plate(k,fill='#000000',bg=None,trimline=False):
    els=[]
    for name,subs,rule in plates[k]:
        els.append(f'<path id="{name.replace(" ","_").replace("@","at").replace(",","").replace("/","-")}" d="{subs_to_svg_d(subs)}" fill="{fill}" fill-rule="{rule}"/>')
    bgr=f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="{bg}"/>' if bg else ''
    tl=f'<rect x="{TRIM[0]}" y="{TRIM[1]}" width="{TRIM[2]-TRIM[0]}" height="{TRIM[3]-TRIM[1]}" fill="none" stroke="#ff00ff" stroke-width="0.25"/>' if trimline else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}pt" height="{PH}pt" viewBox="0 0 {PW} {PH}">'
            f'<!-- {NAMES[k]} · {FOIL[k]} · K100 die art · trim 3.5x2 in at (4.5,4.5) · 1/16 in bleed · v03 rebuild (AI vector engine + geometric true-up + real type, all outlines) -->'
            f'{bgr}<g id="{k}">{"".join(els)}</g>{tl}</svg>')
def pdf_plate(k):
    c=canvas.Canvas(OUT+NAMES[k]+'.pdf',pagesize=(PW,PH))
    c.setTitle(NAMES[k]); c.setAuthor('Print Peppermint'); c.setSubject(FOIL[k]+' · K100 die art · v03')
    c.setTrimBox((TRIM[0],TRIM[1],TRIM[2],TRIM[3])); c.setBleedBox((0,0,PW,PH))
    c.setFillColor(CMYKColor(0,0,0,1))
    for name,subs,rule in plates[k]:
        p=c.beginPath()
        for sp in subs:
            for cmd in sp:
                if cmd[0]=='M': p.moveTo(cmd[1][0],PH-cmd[1][1])
                elif cmd[0]=='L': p.lineTo(cmd[1][0],PH-cmd[1][1])
                else: p.curveTo(cmd[1][0],PH-cmd[1][1],cmd[2][0],PH-cmd[2][1],cmd[3][0],PH-cmd[3][1])
            p.close()
        c.drawPath(p,stroke=0,fill=1,fillMode=(0 if rule=='evenodd' else 1))
    c.showPage(); c.save()
    import pikepdf
    pdf=pikepdf.open(OUT+NAMES[k]+'.pdf',allow_overwriting_input=True)
    for pg in pdf.pages:
        if '/Resources' in pg and '/Font' in pg.Resources: del pg.Resources['/Font']
        ops=pikepdf.parse_content_stream(pg); keep=[]; intext=False
        for operands,op in ops:
            o=str(op)
            if o=='BT': intext=True; continue
            if o=='ET': intext=False; continue
            if intext or o in ('Tf','Tr','Tz','TL','Tc','Tw','Ts'): continue
            keep.append((operands,op))
        pg.Contents=pdf.make_stream(pikepdf.unparse_content_stream(keep))
    pdf.save(OUT+NAMES[k]+'.pdf')
def raster(k,dpi=1200):
    png=cairosvg.svg2png(bytestring=svg_plate(k,bg='#ffffff').encode(),output_width=int(PW/72*dpi),output_height=int(PH/72*dpi))
    return np.array(Image.open(io.BytesIO(png)).convert('L'))<128
if __name__=='__main__':
    for k in plates:
        open(OUT+NAMES[k]+'.svg','w').write(svg_plate(k))
        pdf_plate(k)
        print(k,'nodes',sum(node_count(s) for _,s,_ in plates[k]))
```

## pressman.py
```python
import pickle, numpy as np, cv2, io, cairosvg, json, subprocess, re
from PIL import Image
from geom import subs_to_svg_d
from export import plates, svg_plate, NAMES, OUT
from seg import load
DPI=1600; PX=DPI/72; MM=DPI/25.4
def rast(els,W=261,H=153):
    body=''.join(f'<path d="{subs_to_svg_d(s)}" fill="#000" fill-rule="{r}"/>' for _,s,r in els)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(W*PX)}" height="{int(H*PX)}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{body}</svg>'
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('L'))<128
R={}; flags=[]
M={k:rast(plates[k]) for k in plates}
def mindist(a,b):
    dt=cv2.distanceTransform((~b).astype(np.uint8),cv2.DIST_L2,5)
    return float(dt[a].min())/MM if a.any() else None
def stroke_gap(m):
    # local stroke width = 2*DT on the medial axis; report 1st percentile and min (mm)
    from skimage.morphology import skeletonize
    dt=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
    sk=skeletonize(m)
    w=2*dt[sk]/MM
    dg=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5)
    skg=skeletonize(~m)
    # gaps only between foil areas (exclude far background)
    g=2*dg[skg]/MM; g=g[g<3]
    return (float(np.percentile(w,1)) if len(w) else None, float(w.min()) if len(w) else None, float(g.min()) if len(g) else None)
# 1 overlap + gap between foils
for a,b in [('FRONT_1','FRONT_2'),('BACK_1','BACK_2')]:
    ov=int((M[a]&M[b]).sum()); gap=mindist(M[a],M[b])
    R[f'{a}/{b}']=dict(overlap_px=ov,min_gap_mm=round(gap,3))
    if ov: flags.append(f'FAIL {a}/{b} overlap')
    if gap<1.0: flags.append(f'FLAG {a}/{b} foils {gap:.2f} mm apart (house 1 mm)')
# 2 safety
for k,m in M.items():
    ys,xs=np.where(m); bb=[xs.min()/PX,ys.min()/PX,(xs.max()+1)/PX,(ys.max()+1)/PX]
    inside=[(bb[0]-4.5)*0.3528,(bb[1]-4.5)*0.3528,(256.5-bb[2])*0.3528,(148.5-bb[3])*0.3528]
    R[k]=dict(ink_bbox_pt=[round(v,2) for v in bb],trim_clearance_mm=[round(v,2) for v in inside])
    if min(inside)<3.0: flags.append(f'FLAG {k} art {min(inside):.2f} mm from trim (house 3 mm)')
# 3 strokes/gaps on non-type elements
for k in plates:
    els=[e for e in plates[k] if not (e[0].startswith(('left-','name','title','contact','tagline')))]
    if not els: continue
    m=rast(els); ys,xs=np.where(m); m=m[ys.min()-30:ys.max()+30, xs.min()-30:xs.max()+30]; p1,mn,g=stroke_gap(m)
    R[k].update(nontype_stroke_p1_mm=round(p1,3),nontype_stroke_min_mm=round(mn,3),nontype_gap_min_mm=round(g,3) if g else None)
# 4 glyph collisions per type line + sizes
log=json.load(open('build_v03_log.json'))
from typeset import layout, font
from geom import RecPen
coll=[]
for t in log['type']:
    if t['size']<7.0: flags.append(f"FLAG type '{t['text']}' {t['size']}pt < 7pt")
for k in plates:
    for name,subs,rule in plates[k]:
        if not name.startswith(('left-','name','title','contact','tagline')): continue
        # glyph-level: rasterize each subpath group by x-cluster is hard; use component count heuristic + min gap between components
        m=rast([(name,subs,rule)])
        ys,xs=np.where(m); m=m[ys.min()-20:ys.max()+20, xs.min()-20:xs.max()+20]
        n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),8)
        comps=sorted([(st[i,0],i) for i in range(1,n) if st[i,4]>20])
        mg=9e9
        for (x1,i1),(x2,i2) in zip(comps,comps[1:]):
            x0=max(0,min(st[i1,0],st[i2,0])-5); x1=max(st[i1,0]+st[i1,2],st[i2,0]+st[i2,2])+5
            sub=lab[:,x0:x1]; a=sub==i1; b=sub==i2
            d=mindist(a,b); mg=min(mg,d)
        coll.append((k,name,len(comps),round(mg,3)))
R['type_lines']=[dict(plate=a,line=b,components=c,min_glyph_gap_mm=d) for a,b,c,d in coll]
for a,b,c,d in coll:
    if d<0.12: flags.append(f'FLAG {a} {b}: glyphs {d:.2f} mm apart')
# 5 pdf hygiene
for k in plates:
    f=OUT+NAMES[k]+'.pdf'
    fonts=subprocess.run(['pdffonts',f],capture_output=True,text=True).stdout.strip().splitlines()[2:]
    imgs=subprocess.run(['pdfimages','-list',f],capture_output=True,text=True).stdout.strip().splitlines()[2:]
    q=subprocess.run(['qpdf','--qdf','--object-streams=disable',f,'/tmp/claude-0/-home-claude/c752f773-76a9-5c9e-90ed-14f6b491d16a/scratchpad/q.pdf'],capture_output=True)
    raw=open('/tmp/claude-0/-home-claude/c752f773-76a9-5c9e-90ed-14f6b491d16a/scratchpad/q.pdf','rb').read().decode('latin1')
    ops=sorted(set(re.findall(r'\n([\d. ]+ (?:k|K|rg|RG|g|G))\n',raw)))
    R[k].update(fonts=len(fonts),images=len(imgs),colour_ops=ops)
    if fonts or imgs: flags.append(f'FAIL {k} has fonts/images')
# 6 drift vs approved v02 (registration sanity)
for k in plates:
    v=load(k); m=rast(plates[k]); m=cv2.resize(m.astype(np.uint8),(v.shape[1],v.shape[0]),interpolation=cv2.INTER_AREA)>0
    iou=(m&v).sum()/(m|v).sum(); R[k]['iou_vs_v02']=round(float(iou),3)
R['flags']=flags
json.dump(R,open('pressman_v03.json','w'),indent=1)
print(json.dumps(R,indent=1))
```

