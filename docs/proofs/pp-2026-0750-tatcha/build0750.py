import pathops
from fontTools.cffLib import CFFFontSet
from fontTools.pens.basePen import BasePen
SRC='/home/claude/pp0750/src/'
class PP(BasePen):
    def __init__(s,gs,path): super().__init__(gs); s.p=path
    def _moveTo(s,p): s.p.moveTo(*p)
    def _lineTo(s,p): s.p.lineTo(*p)
    def _curveToOne(s,a,b,c): s.p.cubicTo(*a,*b,*c)
    def _qCurveToOne(s,a,b): s.p.quadTo(*a,*b)
    def _closePath(s): s.p.close()
    def _endPath(s): s.p.close()
def load(fn):
    c=CFFFontSet(); c.decompile(open(SRC+fn,'rb'),None); cs=c[c.fontNames[0]].CharStrings
    G={}; W={}
    for g in cs.keys():
        p=pathops.Path(); cs[g].draw(PP(cs,p)); 
        G[g]=p; W[g]=cs[g].width
    return G,W
def xform(path,a,b,c,d,e,f):
    out=pathops.Path()
    pen=out.getPen()
    def T(pt): x,y=pt; return (a*x+c*y+e, b*x+d*y+f)
    for verb,pts in path:
        pts=[T(p) for p in pts]
        if verb==pathops.PathVerb.MOVE: out.moveTo(*pts[0])
        elif verb==pathops.PathVerb.LINE: out.lineTo(*pts[0])
        elif verb==pathops.PathVerb.CUBIC: out.cubicTo(*pts[0],*pts[1],*pts[2])
        elif verb==pathops.PathVerb.QUAD: out.quadTo(*pts[0],*pts[1])
        elif verb==pathops.PathVerb.CLOSE: out.close()
    return out
def rect(x0,y0,x1,y1):
    p=pathops.Path(); p.moveTo(x0,y0); p.lineTo(x1,y0); p.lineTo(x1,y1); p.lineTo(x0,y1); p.close(); return p
def poly(pts):
    p=pathops.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p
def U(*ps):
    return pathops.union(list(ps)) if False else _u(ps)
def _u(ps):
    ps=[pathops.simplify(p,fix_winding=True) for p in ps]
    acc=ps[0]
    for p in ps[1:]: acc=pathops.op(acc,p,pathops.PathOp.UNION,fix_winding=False)
    return pathops.simplify(acc,fix_winding=True)
def I(a,b): return pathops.op(pathops.simplify(a,fix_winding=True),pathops.simplify(b,fix_winding=True),pathops.PathOp.INTERSECTION,fix_winding=True)
def D(a,b): return pathops.op(pathops.simplify(a,fix_winding=True),pathops.simplify(b,fix_winding=True),pathops.PathOp.DIFFERENCE,fix_winding=True)
def svgd(path):
    s=[]
    for verb,pts in path:
        if verb==pathops.PathVerb.MOVE: s.append('M%.2f %.2f'%pts[0])
        elif verb==pathops.PathVerb.LINE: s.append('L%.2f %.2f'%pts[0])
        elif verb==pathops.PathVerb.CUBIC: s.append('C'+' '.join('%.2f %.2f'%p for p in pts))
        elif verb==pathops.PathVerb.QUAD: s.append('Q'+' '.join('%.2f %.2f'%p for p in pts))
        elif verb==pathops.PathVerb.CLOSE: s.append('Z')
    return ''.join(s)

# ===================== build0750.py =====================
# PP-2026-0750 Tatcha · Diane Kim · print-ready files v01 (Cowork, 7 Oct 2026)
# Source: customer's Illustrator PDF (Rob Hawk template, Siaga subset) + approved proof v1 (11 Sep).
# Type = the customer's own Siaga outlines; the 9 glyphs missing from the embedded subset are
# constructed from Siaga's own stems/bars/bowls (no tracing).
import sys, json, pymupdf, pathops
sys.path.insert(0,'.')
from glyphs import *
R,RW=load('font_8_Siaga-Regular.cff'); B,BW=load('font_9_Siaga-Bold.cff')
log=[]
SC=100.0  # geometry kept in 1/100 pt so path booleans stay precise
# ---------------- constructed glyphs (font units, y-up) ----------------
# Regular: E u d v x
F=R['F']; R['E']=U(F, rect(84,0,517,85)); RW['E']=RW['F']+20
R['u']=xform(R['n'],-1,0,0,-1,576,520); RW['u']=RW['n']
R['d']=xform(R['b'],-1,0,0,1,602,0); RW['d']=RW['b']
def vshape(x0,x1,top,tw,bw):
    cx=(x0+x1)/2
    L=poly([(x0,top),(x0+tw,top),(cx+bw/2,0),(cx-bw/2,0)])
    Rr=poly([(x1-tw,top),(x1,top),(cx+bw/2,0),(cx-bw/2,0)])
    return U(L,Rr)
R['v']=vshape(36,476,520,82,84); RW['v']=512
def xshape(x0,x1,top,w):
    a=poly([(x0,top),(x0+w,top),(x1,0),(x1-w,0)]); b=poly([(x1-w,top),(x1,top),(x0+w,0),(x0,0)]); return U(a,b)
R['x']=xshape(30,488,520,92); RW['x']=518
# Bold: I E D N M  (stem 136, bars 130/133, crossbar 300-437 from H/B)
B['I']=rect(71,0,207,725); BW['I']=278
B['E']=U(rect(71,0,207,725),rect(71,595,592,725),rect(71,300,560,437),rect(71,0,600,133)); BW['E']=646
O=xform(B['O'],1,0,0,725/767,0,21*725/767)          # O without overshoot, 0..725
cx=650-331.5; Oc=xform(O,1,0,0,1,cx-374.5,0)
cs=list(Oc.contours)
def cpath(c):
    p=pathops.Path()
    for v,pts in c: 
        if v==pathops.PathVerb.MOVE: p.moveTo(*pts[0])
        elif v==pathops.PathVerb.LINE: p.lineTo(*pts[0])
        elif v==pathops.PathVerb.CUBIC: p.cubicTo(*pts[0],*pts[1],*pts[2])
        elif v==pathops.PathVerb.CLOSE: p.close()
    return pathops.simplify(p,fix_winding=True)
outerO=cpath(max(cs,key=lambda c:c.bounds[2]-c.bounds[0])); innerO=cpath(min(cs,key=lambda c:c.bounds[2]-c.bounds[0]))
Dout=U(rect(71,0,cx,725),I(outerO,rect(cx-1,-50,900,800)))
Din=U(rect(207,125,cx,600),I(innerO,rect(cx-1,-50,900,800)))
B['D']=D(Dout,Din); BW['D']=699
B['N']=U(rect(71,0,191,725),rect(508,0,628,725),poly([(71,725),(246,725),(628,0),(453,0)])); BW['N']=699
mcx=403
B['M']=U(rect(71,0,191,725),rect(615,0,735,725),poly([(71,725),(241,725),(mcx+85,0),(mcx-85,0)]),poly([(735,725),(565,725),(mcx-85,0),(mcx+85,0)])); BW['M']=806
log.append('Constructed from Siaga parts: Regular E (F + bottom bar), u (n turned 180°), d (b mirrored), v, x (Siaga stroke widths); Bold I (H stem), E (B bars + H crossbar), D (stem + O bowl), N, M (H stems + diagonals).')
CMAP={' ':'space','.':'period','@':'at','(':'parenleft',')':'parenright','+':'plus','-':'hyphen','0':'zero','1':'one','2':'two','3':'three','4':'four','7':'seven','8':'eight','9':'nine'}
def gname(ch): return CMAP.get(ch,ch)
def shape(G,Wd,text,size,track=0.0):
    k=size/1000; x=0; out=[]
    i=0
    while i<len(text):
        if text[i:i+2]=='fi' and 'f_i' in G: g='f_i'; i+=2
        else: g=gname(text[i]); i+=1
        out.append((g,x)); x+=Wd[g]*k+track
    return out,x-track
def set_line(G,Wd,text,size,cx,baseline,track=0.0):
    gl,w=shape(G,Wd,text,size,track); k=size/1000
    # centre on ink bounds
    parts=[xform(G[g],k*SC,0,0,-k*SC,x*SC,baseline*SC) for g,x in gl if g!='space']
    p=U(*parts); b=p.bounds; dx=cx*SC-(b[0]+b[2])/2
    return xform(p,1,0,0,1,dx,0)
# ---------------- source vectors (pymupdf coords, y-down, trim 144x252) ----------------
doc=pymupdf.open('/home/claude/pp0750/src/source.pdf')
def drawing_path(dr):
    p=pathops.Path(); cur=None
    for it in dr['items']:
        op=it[0]
        if op=='re':
            r=it[1]; p.moveTo(r.x0,r.y0); p.lineTo(r.x1,r.y0); p.lineTo(r.x1,r.y1); p.lineTo(r.x0,r.y1); p.close(); cur=None; continue
        a=it[1]
        if cur is None or abs(a.x-cur.x)>1e-3 or abs(a.y-cur.y)>1e-3:
            if cur is not None: p.close()
            p.moveTo(a.x,a.y)
        if op=='l': p.lineTo(it[2].x,it[2].y); cur=it[2]
        elif op=='c': p.cubicTo(it[2].x,it[2].y,it[3].x,it[3].y,it[4].x,it[4].y); cur=it[4]
    p.close()
    return p
logo=pathops.simplify(xform(drawing_path(doc[0].get_drawings()[1]),SC,0,0,SC,0,0),fix_winding=True)
mark=pathops.simplify(xform(drawing_path(doc[1].get_drawings()[1]),SC,0,0,SC,0,0),fix_winding=True)
log.append(f'TATCHA wordmark and seal mark copied 1:1 from the customer\'s Illustrator vectors (wordmark bbox {[round(v/SC,2) for v in logo.bounds]}, mark bbox {[round(v/SC,2) for v in mark.bounds]}).')
# ---------------- type (positions = customer template; phone removed, email moved up to phone slot) ----------------
name =set_line(B,BW,'DIANE KIM',7.0,72.0,123.509)
title=set_line(R,RW,'Chief Executive Officer',6.0,72.0,133.179)
email=set_line(R,RW,'diane.kim@tatcha.com',6.0,72.0,228.111)
addr =set_line(R,RW,'201 Post St 2F San Francisco CA 94108',6.0,72.0,237.743)
log.append('Type: Siaga Bold 7pt name, Siaga Regular 6pt title/email/address, same baselines and centring as the customer template; phone line removed and email set on its baseline, as in approved proof v1.')
front=U(logo,name,title,email,addr)
BL=4.5
flood_back=D(rect(-BL*SC,-BL*SC,(144+BL)*SC,(252+BL)*SC),mark)
exec(open('writepdf.py').read())
json.dump(log,open('build_log.json','w'),indent=1)
print('\n'.join(log))

# ===================== writepdf.py (exec'd at the end) =====================
import zlib, os
OUT='/home/claude/pp0750/out/'; os.makedirs(OUT,exist_ok=True)
PW,PH=144+2*BL,252+2*BL
def path_ops(p):
    s=[]
    def T(pt): return (pt[0]/SC+BL, PH-(pt[1]/SC+BL))
    for verb,pts in p:
        pts=[T(q) for q in pts]
        if verb==pathops.PathVerb.MOVE: s.append('%.4f %.4f m'%pts[0])
        elif verb==pathops.PathVerb.LINE: s.append('%.4f %.4f l'%pts[0])
        elif verb==pathops.PathVerb.CUBIC: s.append('%.4f %.4f %.4f %.4f %.4f %.4f c'%(*pts[0],*pts[1],*pts[2]))
        elif verb==pathops.PathVerb.QUAD:
            raise ValueError('quad')
        elif verb==pathops.PathVerb.CLOSE: s.append('h')
    return '\n'.join(s)
def write_pdf(fn,pages,title):
    objs=[]
    def add(b): objs.append(b); return len(objs)
    cat=add(None); pagesid=add(None); kids=[]
    for layers in pages:
        cs='\n'.join('%s %s %s %s k\n%s\nf'%(*[('%.3f'%v) for v in cmyk],path_ops(p)) for p,cmyk in layers).encode()
        z=zlib.compress(cs)
        sid=add(b'<< /Length %d /Filter /FlateDecode >>\nstream\n'%len(z)+z+b'\nendstream')
        pid=add(('<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %.2f %.2f] /BleedBox [0 0 %.2f %.2f] /TrimBox [%.2f %.2f %.2f %.2f] /Contents %d 0 R /Resources << >> >>'%(pagesid,PW,PH,PW,PH,BL,BL,PW-BL,PH-BL,sid)).encode())
        kids.append(pid)
    objs[cat-1]=('<< /Type /Catalog /Pages %d 0 R >>'%pagesid).encode()
    objs[pagesid-1]=('<< /Type /Pages /Kids [%s] /Count %d >>'%(' '.join('%d 0 R'%k for k in kids),len(kids))).encode()
    info=add(('<< /Title (%s) /Producer (Print Peppermint prepress) /Creator (Cowork plate build) >>'%title).encode())
    out=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); offs=[]
    for i,o in enumerate(objs):
        offs.append(len(out)); out+=b'%d 0 obj\n'%(i+1)+o+b'\nendobj\n'
    x=len(out); out+=b'xref\n0 %d\n0000000000 65535 f \n'%(len(objs)+1)
    for o in offs: out+=b'%010d 00000 n \n'%o
    out+=b'trailer\n<< /Size %d /Root %d 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n'%(len(objs)+1,cat,info,x)
    open(OUT+fn,'wb').write(out); print('wrote',fn,len(out))
K=(0,0,0,1); TXT=(0.79,0.90,0.33,0.22); LAV=(0.368,0.384,0.032,0)
write_pdf('PP-2026-0750_FRONT_1-LP-PANTONE-2695U_v01.pdf',[[(front,K)]],'PP-2026-0750 FRONT_1 letterpress PMS 2695 U (contact side, deboss) v01')
write_pdf('PP-2026-0750_BACK_1-OFFSET-PANTONE-7676U-FLOOD_v01.pdf',[[(flood_back,K)]],'PP-2026-0750 BACK_1 offset flood PMS 7676 U, seal knocked out v01')
write_pdf('PP-2026-0750_DIGITAL-250_CMYK-4-4_v01.pdf',[[(front,TXT)],[(flood_back,LAV)]],'PP-2026-0750 Digital Edition 250 CMYK 4/4 v01 (purple painted edges)')
