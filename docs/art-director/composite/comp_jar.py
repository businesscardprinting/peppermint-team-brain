from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as nd
scene=np.asarray(Image.open('s0.png').convert('RGB')).astype(np.float32)/255
art=np.asarray(Image.open('label_art.png').convert('RGB')).astype(np.float32)/255
H,W,_=scene.shape; ah,aw,_=art.shape
cx,hw=927.5,578.0
x0,x1=350,1505
ys,xs=np.mgrid[0:H,0:W].astype(np.float32)
xn=(xs-cx)/hw
T=797.5+13*xn**2; B=1680-25*xn**2
inside=(xs>=x0)&(xs<=x1)&(ys>=T+1.5)&(ys<=B-1.5)&(np.abs(xn)<0.999)
# cylindrical mapping
k=(np.pi*2*hw)/(aw*( (1680-797.5)/ah ))  # circumference px / art width px (both in screen scale)
u0=0.431
theta=np.arcsin(np.clip(xn,-0.999,0.999))
u=(u0+theta/(2*np.pi)*k)*aw
v=(ys-T)/(B-T)*ah
# foil mask on art: calligraphy gold + badge ring
A=(art*255).astype(int); r,g,b=A[...,0],A[...,1],A[...,2]
gold=(r>170)&(g>110)&(b<110)&(r-b>90)
cal=np.zeros_like(gold); cal[int(.05*ah):int(.42*ah), int(.40*aw):int(.62*aw)]=True
foil=gold&cal
# badge ring: circle center approx
bcx,bcy,R=0.5284*aw,0.6597*ah,0.1732*ah
yy,xx=np.mgrid[0:ah,0:aw]; dist=np.hypot(xx-bcx,yy-bcy)
ring=(dist>R*0.965)&(dist<R*1.035)
foilmask=(foil|ring).astype(np.float32)
foilmask=nd.gaussian_filter(foilmask,0.7)
def samp(img,u,v,order=1):
    if img.ndim==3:
        return np.stack([nd.map_coordinates(img[...,c],[v,u],order=order,mode='nearest') for c in range(3)],-1)
    return nd.map_coordinates(img,[v,u],order=order,mode='nearest')
uu=u[inside]; vv=v[inside]
col=samp(art,uu,vv); fm=samp(foilmask,uu,vv)
# shading from blank label
lum=scene.mean(2)
ref=np.percentile(lum[inside],99)
S=np.clip(lum/ref,0,1.05)
s=S[inside][:,None]
# paper texture: high-pass of lum
tex=lum-nd.gaussian_filter(lum,6)
t=tex[inside][:,None]
printed=np.clip(col*(0.25+0.75*s**0.9)+t*0.6,0,1)
# foil: metallic gold with sharper response
dark=np.array([0.36,0.25,0.08]); bright=np.array([1.0,0.88,0.58])
spec=np.clip(s,0,1)**2.2
fcol=dark+(bright-dark)*spec + t*0.3
out=printed*(1-fm[:,None])+np.clip(fcol,0,1)*fm[:,None]
res=scene.copy(); res[inside]=out
# emboss: shading from foil mask gradient in screen space
F=np.zeros((H,W),np.float32); F[inside]=fm
gy,gx=np.gradient(nd.gaussian_filter(F,2.0))
emb=(gx*-1.0+gy*-0.6)  # light from upper right -> highlight on right/top edges
res=np.clip(res+ (emb[...,None]*0.9)*inside[...,None],0,1)
# soft edge anti-alias with original
edge=inside.astype(np.float32); edge=nd.gaussian_filter(edge,0.8)
final=scene*(1-edge[...,None])+res*edge[...,None]
Image.fromarray((final*255).astype(np.uint8)).save('jar_comp.png')
Image.fromarray((final*255).astype(np.uint8)).resize((928,1152)).save('jar_comp_view.jpg',quality=88)
print('k',k)
