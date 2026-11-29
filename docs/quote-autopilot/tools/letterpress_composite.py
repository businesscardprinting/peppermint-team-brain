# Letterpress composite: their exact flats warped onto a Higgsfield blank-card scene with impression shading, built for QR-2026-1322, 2026-10-07.
# 1) Higgsfield nano_banana_pro text-only prompt: blank clean-cut thick cotton cards on black stone (reject deckled edges). 2) Find face corners:
#    threshold gray>200, findContours, approxPolyDP; order TL,TR,BR,BL so the art top faces away from the viewer. 3) Set INK_U (BGR) to the U look of their PMS.
import cv2, numpy as np
from PIL import Image, ImageFilter
D='/tmp/claude-0/-home-claude/682c86b0-df3a-599e-9163-58323ffb7413/scratchpad/'
scene=cv2.imread(D+'r/blank3.png').astype(np.float32)/255
def art(path):
    im=Image.open(D+path).convert('RGB'); w,h=im.size; b=int(0.125*600)
    im=im.crop((b,b,w-b,h-b))  # 2100x1200
    a=np.asarray(im).astype(np.float32)/255
    cov=np.clip((1-a.mean(2))*1.55,0,1)
    return cov
INK=np.array([33,26,100],np.float32)/255  # BGR of PMS 4975-ish (R100,G26,B33)
INK_U=np.array([40,30,98],np.float32)/255
def place(scene,cov,quad):
    H,W=cov.shape
    src=np.float32([[0,0],[W,0],[W,H],[0,H]])
    dst=np.float32(quad)
    M=cv2.getPerspectiveTransform(src,dst)
    sh=scene.shape[1],scene.shape[0]
    c=cv2.warpPerspective(cov,M,sh,flags=cv2.INTER_AREA)
    # impression shading in art space (light from upper-left in art space)
    bl=cv2.GaussianBlur(cov,(0,0),3.5)
    gy,gx=np.gradient(bl)
    shade=np.clip(-(gx+gy)*9,-0.4,0.4)*(0.35+0.65*np.clip(bl*2,0,1))
    s=cv2.warpPerspective(shade,M,sh,flags=cv2.INTER_LINEAR)
    c=cv2.GaussianBlur(c,(0,0),0.7)
    # ink mottle
    rng=np.random.default_rng(5); n=cv2.GaussianBlur(rng.normal(0,1,c.shape).astype(np.float32),(0,0),1.2)*0.05
    ink=INK_U[None,None,:]*(1+n[...,None])
    tex=(scene/np.clip(scene.mean(),0.1,1))**0.35
    out=scene*(1-c[...,None]) + (ink*np.clip(tex,0.85,1.15))*c[...,None]
    out=out*(1+s[...,None]*0.55)
    return np.clip(out,0,1)
q_left=[[812,608],[1552,1109],[1109,1416],[402,859]]   # TL,TR,BR,BL
q_right=[[1316,296],[2049,752],[1655,1037],[907,546]]
out=place(scene,art('cor/f-1.png'),q_left)
out=place(out,art('cor/b-1.png'),q_right)
cv2.imwrite(D+'cor/Altard_letterpress_render.jpg',(out*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
# zoom crop for QA
z=(out*255).astype(np.uint8)[650:1200,1000:1900]; cv2.imwrite(D+'cor/render_zoom.jpg',z)
z2=(out*255).astype(np.uint8)[500:1100,450:1350]; cv2.imwrite(D+'cor/render_zoom2.jpg',z2)
print('ok')
