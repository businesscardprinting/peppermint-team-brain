import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
P=np.array([152,1351.]); d=np.array([1387-152,966-1351.])
Q=np.array([1752,1254.]); e=np.array([1591-1752,1067-1254.])
t,s=np.linalg.solve(np.stack([d,-e],1),Q-P); TR=P+t*d
quad=np.load('quad.npy'); c0=quad.mean(0); quad=np.float32(c0+(quad-c0)*1.004)
print('TR',TR)
scene=cv2.imread('s2.png').astype(np.float32)/255
art=cv2.imread('label_art.png').astype(np.float32)/255
ah,aw=art.shape[:2]
# foil mask (same as jar)
A=(art[...,::-1]*255).astype(int); r,g,b=A[...,0],A[...,1],A[...,2]
gold=(r>170)&(g>110)&(b<110)&(r-b>90)
cal=np.zeros_like(gold); cal[int(.05*ah):int(.42*ah), int(.40*aw):int(.62*aw)]=True
yy,xx=np.mgrid[0:ah,0:aw]; dist=np.hypot(xx-0.5284*aw,yy-0.6597*ah); R=0.1732*ah
fm=((gold&cal)|((dist>R*0.965)&(dist<R*1.035))).astype(np.float32)
fm=nd.gaussian_filter(fm,0.7)
src=np.float32([[0,0],[aw,0],[aw,ah],[0,ah]])
Hm=cv2.getPerspectiveTransform(src,quad)
H,W=scene.shape[:2]
warp=cv2.warpPerspective(art,Hm,(W,H),flags=cv2.INTER_LINEAR)
wfm=cv2.warpPerspective(fm,Hm,(W,H),flags=cv2.INTER_LINEAR)
mask=cv2.warpPerspective(np.ones((ah,aw),np.float32),Hm,(W,H),flags=cv2.INTER_LINEAR)
ins=mask>0.5
lum=scene.mean(2); ref=np.percentile(lum[ins],99)
S=np.clip(lum/ref,0,1.05)[...,None]
tex=(lum-nd.gaussian_filter(lum,6))[...,None]
printed=np.clip(warp*(0.25+0.75*S**0.9)+tex*0.6,0,1)
dark=np.array([0.08,0.25,0.36]); bright=np.array([0.58,0.88,1.0])  # BGR
fcol=np.clip(dark+(bright-dark)*np.clip(S,0,1)**2.2+tex*0.3,0,1)
out=printed*(1-wfm[...,None])+fcol*wfm[...,None]
gy,gx=np.gradient(nd.gaussian_filter(wfm,2.0))
out=np.clip(out+((-gx-0.6*gy)*0.9)[...,None],0,1)
m=nd.gaussian_filter(mask,0.8)[...,None]
final=scene*(1-m)+out*m
cv2.imwrite('flat_comp.png',(final*255).astype(np.uint8))
v=cv2.resize((final*255).astype(np.uint8),(928,1152)); cv2.imwrite('flat_comp_view.jpg',v)
