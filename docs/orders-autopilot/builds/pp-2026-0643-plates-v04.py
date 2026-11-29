# PP-2026-0643 (Julia Melchior @ JM Medical Billing, 48pt red-core + laser, 2 names) plates v04 builder.
# Orders Autopilot runs 213 + 215, 2026-10-12.
# WHY: package v7 (Tom v02 vectors -> CMYK v03 + laser v01) does NOT match approved proof v06 (Julia signed 21 Sep):
#   front art ~7% small; backs set in a Garamond-style face vs approved Bell MT-style. Hank on HOLD (prod msg 9eb19582).
# METHOD: lift each separation panel 1:1 from proof_v6.pdf PAGE 2 (yellow=bleed, green=trim, blue=safe frames),
#   map green trim -> 252x144 pt centred on 270x162 (1/8 in bleed), clip to trim inset 12.5 pt, laser -> K100, fonts outlined (gs).
#   Holdover (4over) = CMYK + laser (Multiply) on 261x153.
# RUN 215 FIX (hidden template): the Julia CMYK and Julia laser panels each sit on a white cover box (content-stream
#   instruction 9794 and 2275) hiding an OLD TEMPLATE (ty@tyminchin.com etc). trunc0643.truncated() drops every instruction
#   before that white cover (keeping the active q/cm/gs state); inside the clip the render is identical to the proof
#   (0 diff px inside clip), and nothing hidden is left. Then the outside-of-panel redaction runs as before.
# INPUTS: proof_v6.pdf (proofs bucket a1c492e9-e999-4093-b041-749894c9b7af/proof_v6.pdf via files.sign), p2-2.png = page 2 @300 dpi,
#   frames.json (pixel frames @300 dpi, page-2 height 5543 px) =
#   {"front_cmyk": {"yellow": [252, 1375, 916, 1591], "green": [289, 1338, 953, 1554], "safe_cols": [326, 1300], "safe_rows": [990, 1516], "yellow_pt": [60.48, 948.48, 330.0, 1110.48], "w_pt": 269.52, "h_pt": 162.0}, "front_laser": {"yellow": [252, 1375, 1814, 2489], "green": [289, 1338, 1851, 2452], "safe_cols": [326, 1300], "safe_rows": [1889, 2414], "yellow_pt": [60.48, 732.96, 330.0, 894.96], "w_pt": 269.52, "h_pt": 162.0}, "julia_cmyk": {"yellow": [1665, 2797, 911, 1590], "green": [1702, 2759, 948, 1553], "safe_cols": [1740, 2722], "safe_rows": [985, 1515], "yellow_pt": [399.6, 948.72, 671.28, 1111.68], "w_pt": 271.68, "h_pt": 162.96}, "julia_laser": {"yellow": [1665, 2797, 1808, 2488], "green": [1702, 2759, 1845, 2450], "safe_cols": [1740, 2722], "safe_rows": [1883, 2413], "yellow_pt": [399.6, 733.2, 671.28, 896.4], "w_pt": 271.68, "h_pt": 163.2}, "maik_cmyk": {"yellow": [1665, 2797, 2821, 3501], "green": [1702, 2759, 2859, 3464], "safe_cols": [1740, 2722], "safe_rows": [2896, 3426], "yellow_pt": [399.6, 490.08, 671.28, 653.28], "w_pt": 271.68, "h_pt": 163.2}, "maik_laser": {"yellow": [1665, 2797, 3759, 4439], "green": [1702, 2759, 3796, 4402], "safe_cols": [1740, 2722], "safe_rows": [3834, 4364], "yellow_pt": [399.6, 264.96, 671.28, 428.16], "w_pt": 271.68, "h_pt": 163.2}}
# USAGE: python3 this.py <dir with proof_v6.pdf, p2-2.png, frames.json> <outdir>   (needs pikepdf, pymupdf, ghostscript)
# STATUS run 215: plates v04 built + Pressman PASS; sent to Hank (prod msg 447773f9). Package v8 publish blocked by the multi-name check.
import pikepdf, json, re, sys, os, numpy as np, pymupdf, subprocess
from PIL import Image
# --- truncated(): drop instructions before a white cover, keep active graphics state ---
import pikepdf, sys
def truncated(src, out, start_idx):
    pdf=pikepdf.open(src); pg=pdf.pages[1]
    ins=pikepdf.parse_content_stream(pg)
    levels=[[]]; bdc=0
    STATE={'cm','gs','cs','CS','w','J','j','M','d','ri','i','k','K','rg','RG','g','G','sc','scn','SC','SCN'}
    for ops,op in ins[:start_idx]:
        o=str(op)
        if o=='q': levels.append([])
        elif o=='Q': levels.pop()
        elif o in STATE: levels[-1].append((ops,op))
        elif o in ('BDC','BMC'): bdc+=1
        elif o=='EMC': bdc-=1
    assert bdc==0, bdc
    new=[]
    for li,lv in enumerate(levels):
        if li>0: new.append(([],pikepdf.Operator('q')))
        new+=lv
    new+=list(ins[start_idx:])
    pg.Contents=pdf.make_stream(pikepdf.unparse_content_stream(new))
    pdf.save(out); return len(levels)-1

D=sys.argv[1].rstrip('/')+'/'; O=sys.argv[2].rstrip('/')+'/'; os.makedirs(O, exist_ok=True)
WHITE_COVER={'julia_cmyk':9794,'julia_laser':2275}
SRC={}
for k,i in WHITE_COVER.items():
    SRC[k]=O+f'trunc_{k}.pdf'; truncated(D+'proof_v6.pdf', SRC[k], i)
fr=json.load(open(D+'frames.json'))
a=np.asarray(Image.open(D+'p2-2.png').convert('RGB')).astype(int); Hpx=a.shape[0]; pt=72/300
def green_center(k):
    x0,x1,y0,y1=fr[k]['green']
    row=a[(y0+y1)//2, x0:x0+12]; sw=sum(1 for p in row if p[1]>150 and p[0]<150 and p[2]<120)
    cx=(x0+x1+1)/2*pt; cy=(Hpx-(y0+y1+1)/2)*pt
    w=(x1-x0+1-sw)*pt; h=(y1-y0+1-sw)*pt
    return cx,cy,w,h,sw
def recolor(data):
    def rep(m):
        vals=[float(v) for v in m.group(1).split()]
        if all(v==0 for v in vals): return m.group(0)
        return b'0 0 0 1 '+m.group(2)
    return re.sub(rb'((?:\d*\.?\d+\s+){4})(k|K)\b', rep, data)
def geom(k,W,H):
    cx,cy,w,h,sw=green_center(k); ref=k.replace('laser','cmyk'); _,_,w0,h0,_=green_center(ref); sx=252/w0; sy=144/h0
    return sx,sy,W/2-sx*cx,H/2-sy*cy
def redacted_src(k, W, H):
    sx,sy,tx,ty=geom(k,W,H)
    X0,Y0,X1,Y1=W/2-113.5,H/2-59.5,W/2+113.5,H/2+59.5
    x0,x1=(X0-tx)/sx,(X1-tx)/sx; y0,y1=(Y0-ty)/sy,(Y1-ty)/sy
    doc=pymupdf.open(SRC.get(k, D+'proof_v6.pdf')); pg=doc[1]; PH=pg.rect.height; PW=pg.rect.width
    r=pymupdf.Rect(x0, PH-y1, x1, PH-y0)
    for rr in [pymupdf.Rect(0,0,PW,r.y0), pymupdf.Rect(0,r.y1,PW,PH), pymupdf.Rect(0,r.y0,r.x0,r.y1), pymupdf.Rect(r.x1,r.y0,PW,r.y1)]:
        pg.add_redact_annot(rr, fill=False)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    fn=O+'src_'+k+'.pdf'; doc.save(fn, garbage=4, deflate=True); return fn
def make(kind, panels, W, H, out, k100=False):
    srcs={k:pikepdf.open(redacted_src(k,W,H)) for k in panels}
    dst=pikepdf.new(); forms={}
    for i,k in enumerate(panels):
        sp=srcs[k]
        if k100:
            p=sp.pages[1]; cs=p.obj.Contents
            data=b''.join(c.read_bytes() for c in (cs if isinstance(cs,pikepdf.Array) else [cs]))
            p.obj.Contents=sp.make_stream(recolor(data))
        forms['/Fm%d'%i]=dst.copy_foreign(sp.pages[1].as_form_xobject())
    dst.add_blank_page(page_size=(W,H)); pg=dst.pages[0]
    pg.obj.Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(forms),ExtGState=pikepdf.Dictionary(GSm=pikepdf.Dictionary(Type=pikepdf.Name.ExtGState,BM=pikepdf.Name.Multiply)))
    s=b''
    for i,k in enumerate(panels):
        sx,sy,tx,ty=geom(k,W,H)
        X0,Y0,X1,Y1=W/2-113.5,H/2-59.5,W/2+113.5,H/2+59.5
        s+=(b'/GSm gs ' if i>0 else b'')+b'q %.4f %.4f %.4f %.4f re W n %.6f 0 0 %.6f %.4f %.4f cm /Fm%d Do Q\n'%(X0,Y0,X1-X0,Y1-Y0,sx,sy,tx,ty,i)
        print(kind,k,'scale',round(sx,4),round(sy,4))
    pg.obj.Contents=dst.make_stream(s)
    pg.obj.TrimBox=pikepdf.Array([(W-252)/2,(H-144)/2,(W+252)/2,(H+144)/2])
    pg.obj.BleedBox=pikepdf.Array([0,0,W,H])
    dst.save(O+'raw_'+out)
    subprocess.run(['gs','-q','-o',O+out,'-sDEVICE=pdfwrite','-dNoOutputFonts','-dColorConversionStrategy=/LeaveColorUnchanged','-dPDFSETTINGS=/prepress',O+'raw_'+out],check=True)
for side,cm,la in [('FRONT','front_cmyk','front_laser'),('BACK-JULIA','julia_cmyk','julia_laser'),('BACK-MAIKYAU','maik_cmyk','maik_laser')]:
    make('cmyk',[cm],270,162,f'PP-2026-0643_{side}_1-CMYK_v04.pdf')
    make('laser',[la],270,162,f'PP-2026-0643_{side}_2-LASER-ENGRAVE_v02.pdf',k100=True)
    make('holdover',[cm,la],261,153,f'PP-2026-0643_{side}_HOLDOVER-4OVER-3.625x2.125_v04.pdf')
