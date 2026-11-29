# PP-2026-0765 Between Tracks · plates v03 (AI vector engine rebuild + geometric true-up + real type)
# Replaces v02 (auto-traced from 288 ppi chrome art: wobbly edges, slivers, octagonal rings, collided contact type).
import numpy as np, cv2, json, io
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from seg import load, S
from trueup import clean_mask, trace_mask
from geom import *
from typeset import layout, ink_bounds, font, fit
import bezfit
SCR='/tmp/claude-0/-home-claude/c752f773-76a9-5c9e-90ed-14f6b491d16a/scratchpad/'
PW,PH=261.0,153.0
plates={k:[] for k in ['FRONT_1','FRONT_2','BACK_1','BACK_2']}   # list of (name, subs, fillrule)
notes=[]
# ------------------------------------------------------------------ engine wordmark
eng=np.array(Image.open(SCR+'eng1.png').convert('L'))
emask=eng<128
n,lab,st,_=cv2.connectedComponentsWithStats(emask.astype(np.uint8),8)
def lab_for(box):
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if abs(x-box[0])<3 and abs(y-box[1])<3 and abs(x+w-box[2])<3 and abs(y+h-box[3])<3: return i
    raise ValueError(box)
ROWS={
 'BETWEEN':dict(plate='FRONT_2',letters='BETWEEN',
   e=[(113,494,431,739),(510,498,771,734),(847,498,1119,734),(1174,498,1645,734),(1713,498,1965,734),(2034,498,2290,734),(2359,498,2638,734)],
   v=[(455,585,880,911),(999,582,1351,902),(1458,584,1829,902),(1909,585,2541,902),(2643,588,2983,903),(3081,589,3426,903),(3521,589,3902,904)],
   flat=[0,1,2,3,4,5,6]),
 'TRACKS':dict(plate='FRONT_1',letters='TRACKS',
   e=[(103,780,449,1065),(515,780,900,1065),(937,780,1414,1065),(1443,772,1812,1073),(1877,780,2262,1065),(2302,772,2642,1073)],
   v=[(441,959,916,1353),(1005,970,1524,1356),(1586,962,2229,1363),(2271,960,2775,1367),(2864,964,3382,1357),(3446,960,3907,1367)],
   flat=[0,1,4]),
}
row_xf={}
for rn,R in ROWS.items():
    e=np.array(R['e'],float); v=np.array(R['v'],float); fl=R['flat']
    s=float(np.median((v[fl,3]-v[fl,1])/(e[fl,3]-e[fl,1])))
    ty=float(np.median(v[fl,3]-s*e[fl,3]))
    U=2*s
    allsubs=[]
    for i,(eb,vb) in enumerate(zip(R['e'],R['v'])):
        li=lab_for(eb); pad=8
        x0,y0=eb[0]-pad,eb[1]-pad; x1,y1=eb[2]+pad,eb[3]+pad
        crop=eng[y0:y1,x0:x1].astype(np.float32).copy()
        other=(lab[y0:y1,x0:x1]!=li)&(lab[y0:y1,x0:x1]!=0)
        crop[other]=255
        big=cv2.resize(crop,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
        m=clean_mask(big<128,r=3,hole_min=2500,speck_min=2500)
        paths=trace_mask(m,eps=4,lmin=100,tol=2.0,smooth=8,corner_run=40,err=0.8)
        tx=(vb[0]+vb[2])/2 - s*(eb[0]+eb[2])/2
        def T(p): return np.array([(s*(x0+p[0]/U)+tx)/S,(s*(y0+p[1]/U)+ty)/S])
        subs=[]
        for cm in paths:
            sp=[]
            for c in cm:
                if c[0] in('M','L'): sp.append((c[0],T(c[1])))
                else: sp.append(('C',T(c[1]),T(c[2]),T(c[3])))
            subs.append(sp)
        plates[R['plate']].append((f'{rn}-{R["letters"][i]}{i}',subs,'evenodd'))
        if rn=='TRACKS' and R['letters'][i]=='A': row_xf['A']=(s,tx,ty)
    row_xf[rn]=(s,ty)
    notes.append(f'{rn}: engine take 1 (Nano Banana Pro flat redraw), row scale {s:.4f}, each letter centred on its approved v02 position, geometric true-up')
# A dot: perfect circle at the engine dot position transformed with the A
s,tx,ty=row_xf['A']; db=(1135,959,1222,1043)
dcx=(s*(db[0]+db[2])/2+tx)/S; dcy=(s*(db[1]+db[3])/2+ty)/S; dr=(s*((db[2]-db[0])+(db[3]-db[1]))/4)/S
plates['FRONT_1'].append(('A-dot',[circle(dcx,dcy,dr)],'nonzero'))
notes.append(f'A dot: true circle d={2*dr:.2f}pt at ({dcx:.2f},{dcy:.2f})')
# ------------------------------------------------------------------ waveform (parametric)
OX,OY=600,1540; CY=(OY+204.5)/S
meas=[(1873.0,173,239),(1920.5,154,266),(1971.0,131,293),(2022.5,95,334),(2073.5,125,295),(2124.5,67,365),(2176.5,9,425),(2228.5,66,365),(2279.0,125,296),(2331.0,106,319),(2382.0,143,276),(2434.5,168,245)]
pitch=(meas[-1][0]-meas[0][0])/(len(meas)-1); BW=29.0/S
bars=[]
for i,(cx,t,b) in enumerate(meas):
    x=(meas[0][0]+i*pitch)/S; top=(OY+t)/S; bot=(OY+b)/S
    bars.append((x,top,bot)); 
wsubs=[stadium_v(x,t,b,BW) for x,t,b in bars]
d=np.load('wave_lt.npy'); X=d[:,0]; tm=d[:,2].astype(float)
X0,X1=668,3652
valid=(X>=X0)&(X<=X1)
tt=tm.copy()
for x,_,_ in bars:
    xp=x*S; tt[np.abs(X-xp)<BW*S/2+3]=np.nan
tt[~valid]=np.nan
def half(xa,xb):
    sel=(X>=xa)&(X<=xb); xs=X[sel]; ts=tt[sel]
    ok=~np.isnan(ts); ts=np.interp(xs,xs[ok],ts[ok])
    ts=gaussian_filter1d(ts,25,mode='nearest'); ts=np.maximum(ts,0.5*S)  # 0.5 pt tip floor
    return xs,ts
def line_poly(xs,ts):
    cyp=CY*S
    up=np.c_[xs,cyp-ts/2][::4]; lo=np.c_[xs,cyp+ts/2][::4]
    upb=bezfit.fit(up,0.35); lob=bezfit.fit(lo[::-1],0.35)
    sp=[('M',up[0]/S)]+[('C',b[1]/S,b[2]/S,b[3]/S) for b in upb]+[('L',lo[-1]/S)]+[('C',b[1]/S,b[2]/S,b[3]/S) for b in lob]
    return sp
xs,ts=half(X0,bars[2][0]*S); wsubs.append(line_poly(xs,ts))
xs2,ts2=half(bars[9][0]*S,X1); wsubs.append(line_poly(xs2,ts2))
plates['FRONT_1'].append(('waveform',wsubs,'nonzero'))
notes.append(f'waveform: {len(bars)} bars kept at his heights, even pitch {pitch/S:.3f}pt, width {BW:.2f}pt, round caps; line rebuilt as smooth taper, 0.5pt tips')
# ------------------------------------------------------------------ type helpers
def glyph_subs(fn,placed,size):
    f,tt_,gs,upm=font(fn); k=size/upm; subs=[]
    for g,x,y in placed:
        pen=RecPen(gs,k,x,y); gs[g].draw(pen); subs+=pen.subs
    return subs
def set_line(fn,text,size,track,x,baseline,align='left'):
    pl=layout(fn,text,size,track,0,baseline); b=ink_bounds(fn,pl,size)
    dx={'left':x-b[0],'right':x-b[2],'center':x-(b[0]+b[2])/2}[align]
    pl=[(g,px+dx,py) for g,px,py in pl]
    return pl,ink_bounds(fn,pl,size)
F='onest-500-normal'
typelog=[]
def add_type(plate,label,fn,text,size,track,x,baseline,align='left'):
    pl,b=set_line(fn,text,size,track,x,baseline,align)
    plates[plate].append((label,glyph_subs(fn,pl,size),'nonzero'))
    typelog.append(dict(plate=plate,text=text,font=fn,size=round(size,2),track=round(track,3),bbox=[round(v,2) for v in b]))
    return b
def track_for_width(fn,text,size,width):
    pl=layout(fn,text,size,0); b=ink_bounds(fn,pl,size); n=len(pl)-1
    return (width-(b[2]-b[0]))/n
# ------------------------------------------------------------------ front tagline (pearl) + bullets (gold)
TS=7.2; TT=3.2
wA=ink_bounds(F,layout(F,'MOBILE DJ',TS,TT),TS); wB=ink_bounds(F,layout(F,'SOUND',TS,TT),TS); wC=ink_bounds(F,layout(F,'LIGHTING',TS,TT),TS)
wa,wb,wc=wA[2]-wA[0],wB[2]-wB[0],wC[2]-wC[0]
L0,R0=29.28,231.72; BD=3.2
g=((R0-L0)-(wa+wb+wc)-2*BD)/4
base=91.56
xA=L0; xB1=xA+wa+g; xB=xB1+BD+g; xC1=xB+wb+g; xC=xC1+BD+g
add_type('FRONT_2','tagline-1',F,'MOBILE DJ',TS,TT,xA,base)
add_type('FRONT_2','tagline-2',F,'SOUND',TS,TT,xB,base)
add_type('FRONT_2','tagline-3',F,'LIGHTING',TS,TT,R0,base,'right')
capb=ink_bounds(F,layout(F,'SOUND',TS,TT,0,base),TS); bcy=(capb[1]+capb[3])/2
plates['FRONT_1'].append(('bullets',[circle(xB1+BD/2,bcy,BD/2),circle(xC1+BD/2,bcy,BD/2)],'nonzero'))
notes.append(f'tagline: Onest Medium {TS}pt, tracking {TT}pt, centred on the card, bullets centred in equal {g:.2f}pt gaps')
# ------------------------------------------------------------------ back left column
LS=9.15
lt=np.mean([track_for_width(F,'MUSIC',LS,30.36),track_for_width(F,'PEOPLE',LS,37.02),track_for_width(F,'MOMENTS',LS,49.5)])
for i,(w,pl) in enumerate([('MUSIC','BACK_2'),('PEOPLE','BACK_2'),('MOMENTS','BACK_2'),('BETWEEN TRACKS','BACK_1')]):
    add_type(pl,'left-'+w,F,w,LS,lt,30.0,52.56+17.26*i)
notes.append(f'back left column: Onest Medium {LS}pt, one tracking {lt:.2f}pt, baselines every 17.26pt')
# divider
plates['BACK_1'].append(('divider',[rect(126.36,27.78,127.26,125.22)],'nonzero'))
# name + title
NS=9.76; nt=track_for_width(F,'WILLIAM HEILMAN',NS,96.84)
add_type('BACK_2','name',F,'WILLIAM HEILMAN',NS,nt,139.02,33.3)
CAPR=font(F)[1]['OS/2'].sCapHeight/font(F)[3]
DS=round(5.52/CAPR,2); dt=track_for_width(F,'DJ / OWNER',DS,53.52)
# baseline: D bottom of his = 47.58 approx (slash may dip); use cap bottom alignment
add_type('BACK_2','title',F,'DJ / OWNER',DS,dt,138.96,46.78)
# icons
ICX=2398.0/S; R_IN=4.40; R_OUT=5.50
mdi={'phone':("M6.62,10.79C8.06,13.62 10.38,15.94 13.21,17.38L15.41,15.18C15.69,14.9 16.08,14.82 16.43,14.93C17.55,15.3 18.75,15.5 20,15.5A1,1 0 0,1 21,16.5V20A1,1 0 0,1 20,21A17,17 0 0,1 3,4A1,1 0 0,1 4,3H7.5A1,1 0 0,1 8.5,4C8.5,5.25 8.7,6.45 9.07,7.57C9.18,7.92 9.1,8.31 8.82,8.59L6.62,10.79Z",0.277),
     'email':("M20,8L12,13L4,8V6L12,11L20,6M20,4H4C2.89,4 2,4.89 2,6V18A2,2 0 0,0 4,20H20A2,2 0 0,0 22,18V6C22,4.89 21.1,4 20,4Z",0.26),
     'globe':("M17.9,17.39C17.64,16.59 16.89,16 16,16H15V13A1,1 0 0,0 14,12H8V10H10A1,1 0 0,0 11,9V7H13A2,2 0 0,0 15,5V4.59C17.93,5.77 20,8.64 20,12C20,14.08 19.2,15.97 17.9,17.39M11,19.93C7.05,19.44 4,16.08 4,12C4,11.38 4.08,10.78 4.21,10.21L9,15V16A2,2 0 0,0 11,18M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2Z",0.27),
     'pin':("M12,11.5A2.5,2.5 0 0,1 9.5,9A2.5,2.5 0 0,1 12,6.5A2.5,2.5 0 0,1 14.5,9A2.5,2.5 0 0,1 12,11.5M12,2A7,7 0 0,0 5,9C5,14.25 12,22 12,22C12,22 19,14.25 19,9A7,7 0 0,0 12,2Z",0.275)}
ICY=[1080.5/S+18*i for i in range(4)]
for (nm,(d_,k)),cy in zip(mdi.items(),ICY):
    ring=[circle(ICX,cy,R_OUT),circle(ICX,cy,R_IN,ccw=True)]
    gl=svgpath_to_subs(d_,k,ICX-12*k,cy-12*k)
    plates['BACK_1'].append(('icon-'+nm+'-ring',ring,'nonzero'))
    plates['BACK_1'].append(('icon-'+nm,gl,'nonzero'))
notes.append(f'icons: true circles, ring {R_OUT-R_IN:.2f}pt ({(R_OUT-R_IN)*0.3528:.2f} mm) grown outward from his inner edge; clean Material Design glyphs (Apache-2.0) matched to his phone / envelope / globe / pin, centred')
# contact lines
CS=7.0; CT=0.0; CX=157.0
xh=font(F)[1]['OS/2'].sxHeight*CS/font(F)[3]
for txt,cy in zip(['[phone removed]','info@betweentracksdj.com','betweentracksdj.com','Howell, MI'],ICY):
    add_type('BACK_2','contact-'+txt,F,txt,CS,CT,CX,cy+xh/2)
notes.append(f'contact lines: real type, Onest Medium {CS}pt (house foil minimum 7pt), natural kerning, x-height centred on each icon, start x {CX}pt')
json.dump(dict(notes=notes,type=typelog),open('build_v03_log.json','w'),indent=1)
# ------------------------------------------------------------------ output
import pickle; pickle.dump(plates,open('plates_v03.pkl','wb'))
print('\n'.join(notes))
for t in typelog: print(t)
