# Overhead local composite (quote-autopilot 2026-10-14): customer flats cut from their mockups (cut() in run log) placed on an EMPTY overhead stone plate
# generated text-only on Higgsfield (e.g. job c598c23e). No customer data leaves us. Usage: python3 overhead_comp.py <cy|ss> plate.png (edit the job blocks).
import numpy as np, cv2, sys
from PIL import Image
W,H=1600,2000
def load_plate(p):
    a=np.array(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)/255
    return a
def card(path,w,h,soft=True):
    im=Image.open(path).convert('RGBA').resize((w,h),Image.LANCZOS)
    a=np.array(im).astype(np.float32)/255
    rgb,al=a[...,:3],a[...,3]
    # flatten the mockup's own baked lighting slightly toward even + subtle paper grain
    r=np.random.default_rng(3); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.0)
    rgb=np.clip(rgb*(1+0.018*n[...,None]),0,1)
    return rgb,al
def place(scene,rgb,al,cx,cy,ang,edge=(0.16,0.16,0.16),thick=6,sheen=0.06):
    h,w=al.shape
    M=cv2.getRotationMatrix2D((w/2,h/2),ang,1.0); M[0,2]+=cx-w/2; M[1,2]+=cy-h/2
    warp=lambda x,interp=cv2.INTER_LINEAR: cv2.warpAffine(x,M,(W,H),flags=interp,borderValue=0)
    A=warp(al)
    # soft shadow (light from upper left -> shadow lower right)
    for off,blur,dark in [((34,40),38,0.70),((8,10),8,0.55)]:
        Ms=M.copy(); Ms[0,2]+=off[0]; Ms[1,2]+=off[1]
        s=cv2.warpAffine(al,Ms,(W,H)); s=cv2.GaussianBlur(s,(0,0),blur)
        scene=scene*(1-dark*s[...,None])
    # card thickness: stacked offset edge layers
    for t in range(thick,0,-1):
        Me=M.copy(); Me[0,2]+=t*0.7; Me[1,2]+=t
        e=cv2.warpAffine(al,Me,(W,H))
        col=np.array(edge,np.float32)*(0.75+0.25*(1-t/thick))
        scene=scene*(1-e[...,None])+e[...,None]*col
    face=warp(rgb)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    fall=1.04-0.16*((xx/W)*0.5+(yy/H)*0.7)
    streak=np.clip(1-np.abs((xx/W-yy/H*0.8)-0.05)/0.25,0,1)**2
    out=np.clip(face*fall[...,None]+sheen*streak[...,None],0,1)
    scene=scene*(1-A[...,None])+out*A[...,None]
    return scene
def save(scene,out):
    Image.fromarray((np.clip(scene,0,1)*255).astype(np.uint8)).save(out,quality=88,optimize=True)
job=sys.argv[1]; plate=load_plate(sys.argv[2])
if job=='cy':
    f=card('cy_f.png',1060,606); b=card('cy_b.png',1060,606)
    s=place(plate,*b,860,1380,5,edge=(0.10,0.10,0.10),thick=7)
    s=place(s,*f,740,700,-7,edge=(0.12,0.12,0.13),thick=7)
    save(s,'render_cloudyachts.jpg')
else:
    f=card('ss_f.png',600,1050); b=card('ss_b.png',600,1050)
    s=place(plate,*b,1175,1080,4,edge=(0.93,0.91,0.85),thick=7,sheen=0.05)
    s=place(s,*f,440,960,-5,edge=(0.93,0.91,0.85),thick=7,sheen=0.05)
    save(s,'render_saltandsage.jpg')
