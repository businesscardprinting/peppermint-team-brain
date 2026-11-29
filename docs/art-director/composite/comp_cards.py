# QR-2026-1286 v2 cotton-card composite (Cowork 2026-10-03). Scenes: Higgsfield text-only blank cotton cards.
# Usage: build flats as *_layers.npz (dark, gold, foil masks at 600 dpi trim), then place(scene, quad[TL,TR,BR,BL], name, vis=mask).
# Corner detection: threshold face >170 on blurred gray, morph open, contours >50k px, approxPolyDP(0.02*perimeter).
import numpy as np, cv2
from scipy import ndimage as nd
FL='/home/claude/qr1286/flats/'
CHAR=np.array([52,53,57])/255.; GOLDINK=np.array([186,152,98])/255.; PAPER=np.array([246,243,236])/255.

def side_maps(name, light=(-1,-1), deboss=1.0):
    L=np.load(FL+name+'_layers.npz'); dk,gd,fo=L['dark'],L['gold'],L['foil']
    H,W=dk.shape
    # ink colour multiplier (RGB) relative to paper
    mult=np.ones((H,W,3))
    for cov,col in [(dk,CHAR),(gd,GOLDINK)]:
        mult=mult*(1-cov[...,None])+(col/PAPER)*cov[...,None]
    # deboss height field (negative inside foil), soft walls
    h=-nd.gaussian_filter(fo,3.0)*deboss
    gy,gx=np.gradient(nd.gaussian_filter(h,1.5))
    lx,ly=light; shade=(gx*(-lx)+gy*(-ly))*-1.0   # >0 lit, <0 shadowed
    shade=shade/ (np.abs(shade).max()+1e-6)
    # foil base: metallic gold, varies with a broad sweep + fine grain
    yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None] if False else np.mgrid[0:H,0:W]
    sweep=0.5+0.5*np.cos((xx/W*2.2 - yy/H*1.3)*np.pi + 0.6)
    grain=nd.gaussian_filter(np.random.default_rng(1).normal(size=(H,W)),1.2)*0.04
    t=np.clip(0.25+0.7*sweep**1.6+grain,0,1)[...,None]
    dark=np.array([0.42,0.30,0.11]); bright=np.array([1.0,0.90,0.60])
    foilcol=dark+(bright-dark)*t
    return mult, fo, shade, foilcol

def place(scene, quad, name, vis=None, deboss=1.0, light=(-1,-1)):
    mult,fo,shade,foilcol=side_maps(name,light,deboss)
    H,W=fo.shape; Hs,Ws=scene.shape[:2]
    src=np.float32([[0,0],[W,0],[W,H],[0,H]]); M=cv2.getPerspectiveTransform(src,np.float32(quad))
    wp=lambda a: cv2.warpPerspective(a.astype(np.float32),M,(Ws,Hs),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    wm=np.dstack([wp(mult[...,i]) for i in range(3)])
    wf=wp(fo); ws=wp(shade); wfc=np.dstack([wp(foilcol[...,i]) for i in range(3)])
    mask=wp(np.ones((H,W)))
    if vis is not None: mask=mask*vis
    m=nd.gaussian_filter(mask,0.7)
    lum=scene.mean(2); ref=np.percentile(lum[mask>0.5],98)
    S=np.clip(lum/ref,0,1.1)[...,None]
    inked=scene*np.where(mask[...,None]>0,wm,1)
    # foil: metallic, picks up scene lighting softly, keeps a touch of paper texture
    tex=(lum-nd.gaussian_filter(lum,4))[...,None]
    fol=np.clip(wfc*(0.08+0.95*S**1.2)+tex*0.35,0,1)
    out=inked*(1-wf[...,None])+fol*wf[...,None]
    # deboss bevel on paper + foil edges
    out=np.clip(out*(1+0.55*ws[...,None]),0,1)
    return scene*(1-m[...,None])+out*m[...,None]
